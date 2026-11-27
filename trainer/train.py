"""Tiny char-level GPT trainer that survives being killed at any moment.

Each Outbid seat runs this on its own interruptible instance. Vast stops the
process when the seat is outbid and keeps the disk, so the trainer:
- resumes from <dir>/ckpt.pt on every start,
- checkpoints atomically (write tmp, fsync, rename) every --ckpt-every steps,
- appends progress to <dir>/progress.jsonl (step, val_loss, wall time).

Deterministic data: batch k is a pure function of (seed, k), so a resumed run
replays nothing and skips nothing.

  python trainer/train.py --dir /workspace/run --data input.txt
"""

import argparse
import json
import math
import os
import time

import torch
import torch.nn as nn
import torch.nn.functional as F


class Block(nn.Module):
    def __init__(self, d, h, dropout=0.1):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(d, h, dropout=dropout, batch_first=True)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d), nn.Dropout(dropout))

    def forward(self, x, mask):
        a = self.ln1(x)
        x = x + self.attn(a, a, a, attn_mask=mask, need_weights=False)[0]
        return x + self.mlp(self.ln2(x))


class TinyGPT(nn.Module):
    def __init__(self, vocab, d=256, h=4, layers=4, ctx=128, dropout=0.1):
        super().__init__()
        self.ctx = ctx
        self.tok = nn.Embedding(vocab, d)
        self.pos = nn.Embedding(ctx, d)
        self.blocks = nn.ModuleList([Block(d, h, dropout) for _ in range(layers)])
        self.ln = nn.LayerNorm(d)
        self.head = nn.Linear(d, vocab)
        self.register_buffer("mask", torch.triu(torch.ones(ctx, ctx, dtype=torch.bool), 1), persistent=False)

    def forward(self, idx):
        T = idx.shape[1]
        x = self.tok(idx) + self.pos(torch.arange(T, device=idx.device))
        for b in self.blocks:
            x = b(x, self.mask[:T, :T])
        return self.head(self.ln(x))


def batch(data, k, bs, ctx, seed, device):
    g = torch.Generator().manual_seed(seed * 1_000_003 + k)
    ix = torch.randint(len(data) - ctx - 1, (bs,), generator=g)
    x = torch.stack([data[i:i + ctx] for i in ix])
    y = torch.stack([data[i + 1:i + ctx + 1] for i in ix])
    return x.to(device), y.to(device)


def save_atomic(obj, path):
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        torch.save(obj, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


@torch.no_grad()
def evaluate(model, val, bs, ctx, device, n=8):
    model.eval()
    losses = []
    for k in range(n):
        x, y = batch(val, k, bs, ctx, 999, device)
        losses.append(F.cross_entropy(model(x).flatten(0, 1), y.flatten()).item())
    model.train()
    return sum(losses) / len(losses)


@torch.no_grad()
def sample(model, stoi, itos, device, n=200, prompt="ROMEO:", seed=0):
    g = torch.Generator(device=device).manual_seed(seed)
    idx = torch.tensor([[stoi.get(c, 0) for c in prompt]], device=device)
    model.eval()
    for _ in range(n):
        logits = model(idx[:, -model.ctx:])[:, -1] / 0.8
        nxt = torch.multinomial(F.softmax(logits, -1), 1, generator=g)
        idx = torch.cat([idx, nxt], 1)
    model.train()
    return "".join(itos[i] for i in idx[0].tolist())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--bs", type=int, default=64)
    ap.add_argument("--ctx", type=int, default=128)
    ap.add_argument("--d", type=int, default=256)
    ap.add_argument("--layers", type=int, default=4)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--max-steps", type=int, default=100000)
    ap.add_argument("--ckpt-every", type=int, default=100)
    ap.add_argument("--eval-every", type=int, default=100)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--dropout", type=float, default=0.1)
    ap.add_argument("--deadline", type=float, default=0, help="unix time: checkpoint and exit at this time")
    ap.add_argument("--sample-only", action="store_true", help="write final.json (step, val loss, text sample) from ckpt and exit")
    a = ap.parse_args()

    os.makedirs(a.dir, exist_ok=True)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    text = open(a.data, encoding="utf-8").read()
    chars = sorted(set(text))
    stoi = {c: i for i, c in enumerate(chars)}
    itos = {i: c for c, i in stoi.items()}
    data = torch.tensor([stoi[c] for c in text], dtype=torch.long)
    # Every 10th 100k-char block is held out, so validation covers every book.
    blk = 100_000
    chunks = [data[i:i + blk] for i in range(0, len(data), blk)]
    train = torch.cat([c for k, c in enumerate(chunks) if k % 10 != 9])
    val = torch.cat([c for k, c in enumerate(chunks) if k % 10 == 9])

    torch.manual_seed(a.seed)
    model = TinyGPT(len(chars), a.d, 4, a.layers, a.ctx, a.dropout).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=0.01)
    step = 0
    ck = os.path.join(a.dir, "ckpt.pt")
    if os.path.exists(ck):
        s = torch.load(ck, map_location=device)
        model.load_state_dict(s["model"])
        opt.load_state_dict(s["opt"])
        step = s["step"]
    if a.sample_only:
        vl = evaluate(model, val, a.bs, a.ctx, device, n=32)
        txt = sample(model, stoi, itos, device, n=300, prompt="The ")
        json.dump({"step": step, "val_loss": round(vl, 4), "sample": txt},
                  open(os.path.join(a.dir, "final.json"), "w"))
        print(json.dumps({"step": step, "val_loss": round(vl, 4)}))
        return
    prog = open(os.path.join(a.dir, "progress.jsonl"), "a")
    prog.write(json.dumps({"event": "start", "step": step, "t": time.time(), "device": device}) + "\n")
    prog.flush()

    def lr_at(k):
        return a.lr * min(1.0, (k + 1) / 200)

    t_last = time.time()
    while step < a.max_steps and not (a.deadline and time.time() >= a.deadline):
        for gparam in opt.param_groups:
            gparam["lr"] = lr_at(step)
        x, y = batch(train, step, a.bs, a.ctx, a.seed, device)
        loss = F.cross_entropy(model(x).flatten(0, 1), y.flatten())
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        step += 1
        if step % a.ckpt_every == 0:
            save_atomic({"model": model.state_dict(), "opt": opt.state_dict(), "step": step}, ck)
        if step % a.eval_every == 0:
            vl = evaluate(model, val, a.bs, a.ctx, device)
            now = time.time()
            prog.write(json.dumps({"step": step, "train_loss": round(loss.item(), 4), "val_loss": round(vl, 4),
                                   "t": now, "steps_per_s": round(a.eval_every / (now - t_last), 2)}) + "\n")
            prog.flush()
            t_last = now
    save_atomic({"model": model.state_dict(), "opt": opt.state_dict(), "step": step}, ck)
    prog.write(json.dumps({"event": "stop", "step": step, "t": time.time()}) + "\n")
    prog.flush()


if __name__ == "__main__":
    main()

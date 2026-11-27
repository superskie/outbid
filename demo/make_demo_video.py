"""Render the live demo game (g121) into a sped-up, unedited video.

Every frame is drawn from raw recordings, never retouched:
  - broker terminal: term.log + term.timing from `script --log-timing` (byte-exact replay)
  - Vast status: vast_snapshots.jsonl, `vastai show instances` polled every 5 s
  - replay panel: screenshots of replay/index.html at each tick of this game
Time only runs faster; each segment shows its speed factor on screen.

Usage: python3 demo/make_demo_video.py <demo_dir> <shots_dir> <out.mp4> [ffmpeg]
"""
import json, subprocess, sys, time
from datetime import datetime, timezone
from PIL import Image, ImageDraw, ImageFont

DEMO, SHOTS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FFMPEG = sys.argv[4] if len(sys.argv) > 4 else "ffmpeg"
W, H, FPS = 1920, 1080, 30
BG, PANEL, LINE, TEXT, DIM = (11, 13, 18), (18, 22, 32), (35, 42, 56), (230, 233, 240), (138, 147, 166)
COLORS = {"GPT": (16, 163, 127), "Gemini": (79, 140, 255), "Claude": (232, 135, 91),
          "DeepSeek": (142, 108, 255), "Kimi": (242, 193, 78), "Pacer": (154, 164, 178)}
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
f = lambda s, b=False: ImageFont.truetype(MONOB if b else MONO, s)
F13, F15, F18, F22, F22B, F30B, F44B = f(13), f(15), f(18), f(22), f(22, True), f(30, True), f(44, True)

# ---- raw data ----
summary = json.load(open(f"{DEMO}/game/summary.json"))
events = [json.loads(l) for l in open(f"{DEMO}/game/events.jsonl")]
snaps = [json.loads(l) for l in open(f"{DEMO}/vast_snapshots.jsonl")]
runlog = open(f"{DEMO}/run.log").read().splitlines()
started, bell = summary["started"], summary["bell"]

def iso(line):
    return datetime.strptime(line.split()[0], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp()
t_setup = iso(runlog[1])          # "setup on machine ..."
t_play = iso(runlog[2])           # "play on machine ..." = script start
t_end = iso(runlog[-1])           # "end, orbio=..."

# terminal: byte stream with timestamps from script's timing file
raw = open(f"{DEMO}/term.log", "rb").read()
body_start = raw.index(b"\n") + 1  # skip "Script started ..." header line
chunks, pos, clock = [], body_start, t_play
for ln in open(f"{DEMO}/term.timing"):
    d, n = ln.split(); clock += float(d); n = int(n)
    chunks.append((clock, pos + n)); pos += n

def term_text(w):
    end = body_start
    for c, p in chunks:
        if c <= w: end = p
        else: break
    return raw[body_start:end].decode("utf-8", "replace").replace("\r", "")

# ---- timeline: (wall_start, wall_end, speed) ----
TITLE_S, HOLD_S = 3.0, 6.0
SEGS = [(t_setup, started, 80), (started, bell, 16), (bell, t_end, 80)]
plan = []  # list of (wall, speed, phase)
for _ in range(int(TITLE_S * FPS)): plan.append((t_setup, None, "title"))
for a, b, sp in SEGS:
    n = int((b - a) / sp * FPS)
    for k in range(n): plan.append((a + k * sp / FPS, sp, "run"))
for _ in range(int(HOLD_S * FPS)): plan.append((t_end, None, "end"))

# ---- assets ----
RW = 1100
def scaled(p):
    im = Image.open(p).convert("RGB"); return im.resize((RW, round(im.height * RW / im.width)), Image.LANCZOS)
replays = [scaled(f"{SHOTS}/replay_{i}.png") for i in range(len(events))]
_fw = Image.open(f"{SHOTS}/replay_final_wide.png").convert("RGB")
_k = min(RW / _fw.width, (H - 92) / _fw.height)
final_shot = _fw.resize((round(_fw.width * _k), round(_fw.height * _k)), Image.LANCZOS)

def panel(d, box, title):
    d.rounded_rectangle(box, 10, fill=PANEL, outline=LINE)
    d.text((box[0] + 14, box[1] + 10), title.upper(), font=F13, fill=DIM)

def wrap(line, width):
    return [line[i:i + width] for i in range(0, max(len(line), 1), width)]

def utc(w): return datetime.fromtimestamp(w, timezone.utc).strftime("%H:%M:%S UTC")

def snap_at(w):
    best = None
    for s in snaps:
        if s["t"] <= w: best = s
        else: break
    return best

def draw_frame(w, speed, phase):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    # header
    d.text((24, 18), "OUTBID", font=F30B, fill=TEXT)
    d.text((170, 26), f"live demo game, unedited  |  Vast machine {summary['machine']} ({summary['gpu']}), "
                      f"6 interruptible instances  |  27 Nov 2026", font=F18, fill=DIM)
    d.text((1560, 22), utc(w), font=F22B, fill=TEXT)
    if speed:
        d.rounded_rectangle((1820, 16, 1900, 52), 8, fill=(92, 16, 32))
        d.text((1832, 21), f"x{speed}", font=F22B, fill=TEXT)
    # left: Vast status
    LX, LW = 20, 770
    panel(d, (LX, 72, LX + LW, 372), "Vast API: vastai show instances (polled every 5 s)")
    d.text((LX + 14, 100), f"{'seat':<10}{'instance':<11}{'actual':<10}{'intended':<10}{'gpu%':>5}", font=F15, fill=DIM)
    s = snap_at(w)
    if s:
        for i, ins in enumerate(s["instances"]):
            y = 126 + i * 28; seat = ins["label"].replace("outbid-", "")
            act = ins["actual_status"] or "-"; run = act == "running" and phase != "end"
            if run: d.rounded_rectangle((LX + 8, y - 4, LX + LW - 8, y + 22), 5, fill=(22, 48, 38))
            d.text((LX + 14, y), f"{seat:<10}", font=F15, fill=COLORS.get(seat, TEXT))
            d.text((LX + 104, y), f"{ins['id']:<11}{act:<10}{ins['intended_status'] or '-':<10}{(ins['gpu_util'] or 0):>5.0f}",
                   font=F15, fill=(120, 230, 170) if run else (DIM if phase == "end" else TEXT))
        d.text((LX + 14, 296), f"{'last snapshot before teardown' if phase == 'end' else 'snapshot'} {utc(s['t'])}, {len(s['instances'])} instances, "
                               f"${s['instances'][0]['dph_total']:.3f}/h market rate", font=F13, fill=DIM)
    else:
        d.text((LX + 14, 130), "creating instances...", font=F15, fill=DIM)
    # left: broker terminal
    panel(d, (LX, 386, LX + LW, H - 20), "Broker terminal (script --log-timing recording)")
    cols, maxl = 82, 34
    lines = []
    for ln in term_text(w).split("\n"): lines += wrap(ln, cols)
    lines = lines[-maxl:]
    for i, ln in enumerate(lines):
        d.text((LX + 14, 416 + i * 18.6), ln, font=F13, fill=(200, 210, 222))
    # right: replay / setup / final
    RX = 800
    if phase == "title":
        panel(d, (RX, 72, RX + RW, H - 20), "")
        y = 300
        for t, fnt, c in [("Five AIs, one GPU.", F44B, TEXT),
                          ("GPT, Gemini, Claude, DeepSeek and Kimi each get a $0.05 wallet", F22, DIM),
                          ("and their own interruptible instance on the same Vast machine.", F22, DIM),
                          ("Highest bid gets the GPU and trains its own tiny GPT.", F22, DIM),
                          ("10 minutes to the bell. Recorded live, only sped up.", F22, (232, 135, 91))]:
            d.text((RX + 60, y), t, font=fnt, fill=c); y += 70 if fnt is F44B else 40
    elif w < started + events[0]["t"]:
        panel(d, (RX, 72, RX + RW, H - 20), "Setup" if w < started else "Round 1: bids are in")
        y = 120
        for ln in open(f"{DEMO}/setup.log").read().splitlines()[:7]:
            d.text((RX + 20, y), ln, font=F18, fill=TEXT); y += 30
        y += 10
        prepped = [e for e in (json.loads(x) for x in term_text(w).split("\n") if x.startswith('{"ev": "prepared"'))]
        for e in prepped:
            d.text((RX + 20, y), f"seat {e['seat']:<9} reset + verified, boot {e['boot_s']:>5.1f} s",
                   font=F18, fill=COLORS.get(e["seat"], TEXT)); y += 30
        if w >= started:
            d.text((RX + 20, y + 30), "bell rings at " + utc(bell), font=F22B, fill=TEXT)
    elif phase == "end" or w >= bell + 60:
        im.paste(final_shot, (RX + (RW - final_shot.width) // 2, 72))
    else:
        i = max(k for k, e in enumerate(events) if started + e["t"] <= w)
        rp = replays[i]; im.paste(rp.crop((0, 0, RW, min(rp.height, H - 92))), (RX, 72))
    if phase == "end":
        orbio = [l for l in runlog if "orbio=" in l]
        a, b = orbio[0].split("orbio=")[1].split(",")[0].strip(), orbio[-1].split("orbio=")[1].strip()
        d.rectangle((LX + 8, 318, LX + LW - 8, 368), fill=(40, 20, 28))
        d.text((LX + 14, 322), "teardown: all 6 instances destroyed, 0 left on the account", font=F15, fill=TEXT)
        d.text((LX + 14, 346), f"LLM API balance ${float(a):.3f} -> ${float(b):.3f}  |  github.com/superskie/outbid",
               font=F15, fill=DIM)
    return im

def main():
    cmd = [FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0, last = time.time(), None
    for k, (w, sp, ph) in enumerate(plan):
        key = (round(w, 1) if sp is None else round(w), sp, ph)  # identical walls render identical frames
        if key != last[0] if last else True:
            last = (key, draw_frame(w, sp, ph).tobytes())
        p.stdin.write(last[1])
    p.stdin.close(); p.wait()
    print(f"{len(plan)} frames, {len(plan) / FPS:.1f} s, rendered in {time.time() - t0:.0f} s, ffmpeg exit {p.returncode}")

if __name__ == "__main__":
    main()

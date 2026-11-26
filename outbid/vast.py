"""Thin wrapper over the vastai CLI (reads the key from ~/.config/vastai/vast_api_key)."""

import json
import os
import subprocess
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAST = os.path.join(ROOT, ".venv", "bin", "vastai")
SSH_KEY = os.path.expanduser("~/.ssh/vast_ed25519")
IMAGE = "pytorch/pytorch:2.5.1-cuda12.4-cudnn9-runtime"
ONSTART = "bash /workspace/start.sh >> /workspace/onstart.log 2>&1 &"


def cli(*args, raw=True, check=True):
    cmd = [VAST, *args] + (["--raw"] if raw else [])
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        if check:
            raise RuntimeError(f"vastai {' '.join(args)} timed out")
        return {} if raw else ""
    if check and p.returncode != 0:
        raise RuntimeError(f"vastai {' '.join(args)} failed: {p.stderr[-400:] or p.stdout[-400:]}")
    if raw:
        try:
            return json.loads(p.stdout)
        except json.JSONDecodeError:
            return {"text": p.stdout}
    return p.stdout


def create(offer_id, bid, label, disk=16):
    r = cli("create", "instance", str(offer_id), "--image", IMAGE, "--disk", str(disk),
            "--bid_price", f"{bid:.4f}", "--ssh", "--direct", "--label", label,
            "--onstart-cmd", ONSTART)
    return r.get("new_contract") or r


def instances():
    try:
        r = cli("show", "instances")
    except RuntimeError:
        return []
    return r if isinstance(r, list) else []


def instance(iid):
    for i in instances():
        if i["id"] == iid:
            return i
    return None


def change_bid(iid, bid):
    return cli("change", "bid", str(iid), "--price", f"{bid:.4f}", raw=False, check=False)


def destroy(iid):
    return cli("destroy", "instance", str(iid), "-y", raw=False, check=False)


def ssh_target(i):
    """Direct connection if the port is mapped, else Vast's ssh proxy."""
    ports = (i.get("ports") or {}).get("22/tcp")
    if ports and i.get("public_ipaddr"):
        return i["public_ipaddr"].strip(), int(ports[0]["HostPort"])
    return i["ssh_host"], int(i["ssh_port"])


def ssh(i, command, timeout=60):
    host, port = ssh_target(i)
    cmd = ["ssh", "-i", SSH_KEY, "-p", str(port), "-o", "StrictHostKeyChecking=no",
           "-o", "UserKnownHostsFile=/dev/null", "-o", "ConnectTimeout=10", "-o", "LogLevel=ERROR",
           f"root@{host}", command]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"
    return p.returncode, p.stdout, p.stderr


def scp(i, local, remote, timeout=180):
    host, port = ssh_target(i)
    cmd = ["scp", "-i", SSH_KEY, "-P", str(port), "-o", "StrictHostKeyChecking=no",
           "-o", "UserKnownHostsFile=/dev/null", "-o", "LogLevel=ERROR", local, f"root@{host}:{remote}"]
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout).returncode
    except subprocess.TimeoutExpired:
        return 124


def log(path, **kw):
    kw["t"] = round(time.time(), 2)
    with open(path, "a") as f:
        f.write(json.dumps(kw) + "\n")
    print(json.dumps(kw), flush=True)

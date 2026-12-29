"""Saves the pilot's work in progress to its branch on GitHub, so that a lost machine loses minutes, not the run.

Usage: python3 -I studies/class-model/pilot/DR-INV-1/work/checkpoint.py [--no-push]     from the pilot's worktree

What is saved, beside the pilot's own tables, which are committed as they stand:
- work/notes.tar.gz: each agent's notes and scripts, the sheets, what the independent readers measured; the files of
  migration/frame's worktree not committed yet (tests wait there for the code, since the push suite would fail);
  and starts/: every message that started or continued an agent, with its id, taken from the session's transcript.
It is one archive because these are notes as their writers left them, and so that no agent meets another's by chance:
B must not see A's. It changes only when its content does. The commit passes the gate like any other.
"""
import glob, gzip, io, json, os, re, subprocess, sys, tarfile

P = "/home/user/sharrwah-pilot"
FRAME = "/home/user/sharrwah-frame"
SCRATCH = "/tmp/claude-0/s/417815624029/scratchpad"
SESSION = "70d13a1a-4eba-554a-a120-a9cf991f3b39"
SINCE = "2026-12-28T22:55"
OUT = "studies/class-model/pilot/DR-INV-1/work/notes.tar.gz"
# A role's folder is its letter, with a number where the role was given out again.
AGENTS = sorted(d for d in os.listdir(SCRATCH) if re.fullmatch(r"[TKABMRQ]\d?", d)) + ["audit", "audit4"]
SKIP = ("/clone/", "/repo/", "/__pycache__/", "/node_modules/", "/.git/")


def git(*a, cwd=P):
    return subprocess.run(["git", "-C", cwd, *a], capture_output=True, text=True)


def starts():
    """{name: text}: what each agent was told, in order."""
    out, n = {}, 0
    for path in glob.glob(f"/root/.claude/projects/*/{SESSION}.jsonl"):
        for line in open(path, encoding="utf-8"):
            if '"Agent"' not in line and '"SendMessage"' not in line and "agentId" not in line:
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if (d.get("timestamp") or "") < SINCE:
                continue
            for b in (d.get("message") or {}).get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("Agent", "SendMessage"):
                    n += 1
                    i = b["input"]
                    out[f"starts/{n:03d}-{b['name']}.txt"] = f"{d['timestamp']} {b['id']}\nto: {i.get('to', '')}\n" \
                        f"{i.get('description') or i.get('summary') or ''}\n\n{i.get('prompt') or i.get('message') or ''}\n"
                elif isinstance(b, dict) and b.get("type") == "tool_result" and "agentId" in json.dumps(b.get("content")):
                    m = re.search(r"agentId: (\w+)", json.dumps(b["content"]))
                    if m:
                        out["starts/ids.txt"] = out.get("starts/ids.txt", "") + f"{b['tool_use_id']} {m[1]}\n"
    return out


def files():
    found = {}
    copies = tuple(os.path.dirname(f) + "/" for f in glob.glob(f"{SCRATCH}/*/*/PLAN.md"))   # whole copies of the repository
    for a in AGENTS:
        for f in glob.glob(f"{SCRATCH}/{a}/**/*", recursive=True):
            if a.startswith("audit") and not os.path.basename(f).startswith("report"):
                continue   # slices of the transcript: large, and no one's notes
            if os.path.isfile(f) and not os.path.islink(f) and not f.startswith(copies or "\0") and not any(s in f for s in SKIP) and os.path.getsize(f) < 2_000_000:
                found[os.path.relpath(f, SCRATCH)] = open(f, "rb").read()
    for f in glob.glob(f"{SCRATCH}/links-*.tsv") + [f"{SCRATCH}/sheet-A.tsv", f"{SCRATCH}/pr.md"]:
        if os.path.exists(f):
            found[os.path.relpath(f, SCRATCH)] = open(f, "rb").read()
    for f in git("status", "--porcelain", "-uall", cwd=FRAME).stdout.split("\n"):
        f = f[3:]
        if f and os.path.isfile(f"{FRAME}/{f}"):
            found["frame-uncommitted/" + f] = open(f"{FRAME}/{f}", "rb").read()
    found.update({k: v.encode() for k, v in starts().items()})
    return found


def main():
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as z, tarfile.open(fileobj=z, mode="w") as t:
        for name, data in sorted(files().items()):
            i = tarfile.TarInfo(name)
            i.size, i.mode = len(data), 0o644
            t.addfile(i, io.BytesIO(data))
    if len(buf.getvalue()) > 20_000_000:      # GitHub refuses 100 MB, and notes are a few
        print("checkpoint: REFUSED, the archive is", len(buf.getvalue()) // 1_000_000, "MB: a role's folder holds more than notes")
        return 1
    open(f"{P}/{OUT}", "wb").write(buf.getvalue())
    git("add", "-A", "studies/class-model/pilot")
    # A file that now exists makes its name, in the documents that mention it, a link the gate asks for.
    out = subprocess.run([sys.executable, "-I", "method/link_paths.py"], cwd=P, capture_output=True, text=True).stdout
    ask = sorted(set(re.findall(r"^(\S+\.md):\d+: a file, commit", out, re.M)))
    if ask:
        subprocess.run([sys.executable, "-I", "method/link_paths.py", "--write", *ask], cwd=P, capture_output=True)
        git("add", *ask)
    if git("diff", "--cached", "--quiet").returncode == 0:
        return print("checkpoint: nothing new")
    r = git("commit", "-q", "-m", "Work in progress of the pilot, saved")
    if r.returncode:
        print("checkpoint: COMMIT REFUSED\n" + r.stdout[-1500:] + r.stderr[-1500:])
        return 1
    head = git("rev-parse", "--short", "HEAD").stdout.strip()
    if "--no-push" in sys.argv:
        return print("checkpoint:", head, "not pushed")
    r = git("push", "-u", "origin", "pilot/DR-INV-1")
    print("checkpoint:", head, "pushed" if r.returncode == 0 else "PUSH FAILED " + r.stderr[-800:])
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())

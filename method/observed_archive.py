"""Fetches the archive files this repository cites that observed-sh no longer holds in git.

observed-sh took its fetch archives (WARCs) out of its history on 2026-11-09 and holds each run's in its GitHub
release raw-1, as the asset `<run>.tracked.tar`, with every file's sha256 in its `index/SHA256SUMS`. A citation pinned
to a commit of observed-sh still names the WARC by its path and a record's offset; `quote_check.py` reads it from the
folder this script fills when `git show` can't, and only if its sha256 is the one observed-sh's SHA256SUMS states.

Usage: python3 -I method/observed_archive.py [RUN ...]
  With no run: every run whose WARC a pinned observed-sh citation in this repository names.
The folder is $OBSERVED_SH_ARCHIVE, else /home/user/observed-sh-archive. Needs `gh`, signed in, with read access to
Hamza-ye/observed-sh.
"""
import hashlib, io, json, os, re, subprocess, sys, tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBS = os.environ.get("OBSERVED_SH", "/home/user/observed-sh")
ARCHIVE = os.environ.get("OBSERVED_SH_ARCHIVE", "/home/user/observed-sh-archive")
REPO, RELEASE = "Hamza-ye/observed-sh", "raw-1"


def sums():
    """observed-sh's own sha256 of each file it holds or held, from index/SHA256SUMS at its checked-out HEAD."""
    out = subprocess.run(["git", "-C", OBS, "show", "HEAD:index/SHA256SUMS"], capture_output=True, check=True).stdout
    d = {}
    for line in out.decode("utf-8", "replace").splitlines():
        p = line.split(None, 1)
        if len(p) == 2:
            d[p[1].lstrip("*").strip()] = p[0]
    return d


def cited():
    """Each WARC a pinned observed-sh citation names: {run: {file name}}."""
    out = subprocess.run(["git", "-C", ROOT, "grep", "-h", "-o", "-E",
                          r"observed-sh@[0-9a-f]{7,40}:raw/runs/[^/[:space:]]+/[^/[:space:]@]+\.warc\.gz"],
                         capture_output=True, text=True).stdout
    runs = {}
    for line in out.splitlines():
        m = re.search(r":raw/runs/([^/]+)/(.+)$", line)
        runs.setdefault(m.group(1), set()).add(m.group(2))
    return runs


def asset_id(run, assets=[]):
    if not assets:
        out = subprocess.run(["gh", "api", "--paginate", f"repos/{REPO}/releases/tags/{RELEASE}",
                              "--jq", ".assets[] | {name, id}"], capture_output=True, text=True, check=True).stdout
        assets.extend(json.loads(l) for l in out.splitlines() if l.strip())
    return next((a["id"] for a in assets if a["name"] == f"{run}.tracked.tar"), None)


def main(runs):
    want = sums()
    todo = cited()
    if runs:
        todo = {r: todo.get(r) or {"fetch.warc.gz"} for r in runs}
    bad = 0
    for run, names in sorted(todo.items()):
        need = []
        for name in sorted(names):
            rel = f"raw/runs/{run}/{name}"
            path = os.path.join(ARCHIVE, rel)
            sha = want.get(rel)
            if not sha:
                print(f"skip  {rel}: not in observed-sh's index/SHA256SUMS"); continue
            if os.path.isfile(path) and hashlib.sha256(open(path, "rb").read()).hexdigest() == sha:
                print(f"held  {rel}"); continue
            need.append((name, rel, path, sha))
        if not need:
            continue
        aid = asset_id(run)
        if not aid:
            print(f"FAIL  {run}: no asset {run}.tracked.tar in release {RELEASE}"); bad += len(need); continue
        data = subprocess.run(["gh", "api", "-H", "Accept: application/octet-stream", f"repos/{REPO}/releases/assets/{aid}"],
                              capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(data)) as tar:
            members = {m.name: m for m in tar.getmembers() if m.isfile()}
            for name, rel, path, sha in need:
                m = members.get(name)
                if not m:
                    print(f"FAIL  {rel}: not in {run}.tracked.tar"); bad += 1; continue
                blob = tar.extractfile(m).read()
                if hashlib.sha256(blob).hexdigest() != sha:
                    print(f"FAIL  {rel}: its sha256 is not observed-sh's"); bad += 1; continue
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "wb") as f:
                    f.write(blob)
                print(f"fetched {rel} ({len(blob)} bytes)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

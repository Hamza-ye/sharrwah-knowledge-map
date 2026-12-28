"""The domain migration's step 4 (studies/class-model/briefs/DR-domain-design.md, section 15): cite a file of this
repository's own captures (evidence/product-class/runs/) at its home repository where one holds the same bytes.

Usage: python3 -I method/migrate_own_captures.py [--apply]

A cited file is matched by its git blob id (the same bytes) against every file of observed-sh, observed-sa and
other-product-class at their HEAD. Exactly one home file with the same bytes, at a path the key form can write (no
whitespace: method/domain_keys.py, KEY), is re-cited there, its locator and sha256 unchanged. Every other file stays
cited here. studies/class-model/domain/review/own-captures.tsv lists each cited file with its outcome.

Measured on 27 December: of 352 cited files (1,255 keys), 11 have exactly one home file with the same bytes; 341 stay.
--apply re-cites those 11, but don't use it alone: their keys are also the class model's statements' cite keys, which
a `declared meaning` basis rests on, so re-citing the domain's rows without the statements breaks 6 rows (the merge
refuses them). The rest stay cited here, as evidence like any other (CLAUDE.md). STATE.md, queue item 1, step 4.
"""
import collections, glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "studies/class-model/domain/parts")
OUT = os.path.join(ROOT, "studies/class-model/domain/review/own-captures.tsv")
HOMES = [("observed-sh", "/home/user/observed-sh"), ("observed-sa", "/home/user/observed-sa"),
         ("other-product-class", "/home/user/other-product-class")]
CITE = re.compile(r"sharrwah-knowledge-map@([0-9a-f]{7,40}):(evidence/product-class/runs/\S+) ")


def git(*args, cwd=ROOT):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True).stdout


def main(argv):
    dry = "--apply" not in argv
    files = sorted(glob.glob(os.path.join(PARTS, "*", "*.tsv")))
    cited = collections.Counter()
    for f in files:
        for m in CITE.finditer(open(f, encoding="utf-8").read()):
            cited[(m.group(1), m.group(2))] += 1
    home, heads = collections.defaultdict(list), {}
    for name, repo in HOMES:
        heads[name] = git("rev-parse", "HEAD", cwd=repo).strip()
        for line in git("ls-tree", "-r", "HEAD", cwd=repo).splitlines():
            meta, path = line.split("\t", 1)
            home[meta.split()[2]].append((name, path))
    plan, rows = {}, []
    for (commit, path), n in sorted(cited.items()):
        blob = git("rev-parse", f"{commit}:{path}").strip()
        hits = sorted(set(home.get(blob, []))) if blob else []
        if len(hits) == 1 and not re.search(r"\s", hits[0][1]):
            name, hp = hits[0]
            plan[(commit, path)] = f"{name}@{heads[name]}:{hp} "
            outcome, where = "same bytes at one home file: kept here, as its key is also a statement's cite key", f"{name}:{hp}"
        elif len(hits) == 1:
            outcome, where = "stays: its home path holds whitespace, which the key form can't write", f"{hits[0][0]}:{hits[0][1]}"
        elif hits:
            outcome, where = f"stays: {len(hits)} home files hold the same bytes", " ; ".join(f"{a}:{b}" for a, b in hits[:3])
        else:
            outcome, where = "stays: no home file holds the same bytes", ""
        rows.append((commit, path, str(n), outcome, where))
    done = 0
    with open(OUT, "w", encoding="utf-8") as o:
        o.write("commit\tpath\tkeys\toutcome\thome\n")
        for r in rows:
            o.write("\t".join(r) + "\n")
    if not dry:
        for f in files:
            text = open(f, encoding="utf-8").read()
            new = CITE.sub(lambda m: plan.get((m.group(1), m.group(2)), m.group(0)), text)
            if new != text:
                done += sum(1 for m in CITE.finditer(text) if (m.group(1), m.group(2)) in plan)
                open(f, "w", encoding="utf-8").write(new)
    c = collections.Counter(r[3].split(":")[0] for r in rows)
    print(f"{len(rows)} cited files, {sum(cited.values())} keys: " + ", ".join(f"{v} {k}" for k, v in sorted(c.items()))
          + f"; {done} keys re-cited" + ("" if not dry else " (measure only; --apply re-cites)"))


if __name__ == "__main__":
    main(sys.argv[1:])

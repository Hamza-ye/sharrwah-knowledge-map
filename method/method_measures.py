"""The measures `reports/method-assessment.md` quotes, each computed from the working files.

The first use of the assessment's mechanism 4 (numbers come from scripts), run on its own report first.
Usage: python3 -I method/method_measures.py [--tsv]
Each line: name, value, how it was measured. The report quotes a measure by its name.
"""
import csv
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN_TABLES = ["actors", "events", "extensions", "fields", "records", "rules", "settings", "states"]
NOT_CURRENT = ("mark as a record, off the agents' path", "re-derive in item 1b; mark the old frame superseded now")
FIRST_READ = ["CLAUDE.md", "decisions-in-force.tsv", "PLAN.md"]


def text(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def rows(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def words(s):
    return len(s.split())


def resume_here():
    """`STATE.md` from its "Resume here" line up to "Where the work is"."""
    s = text("STATE.md")
    start = s.index("**Resume here")
    return s[start:s.index("**Where the work is:**", start)]


def section(path, number):
    s = text(path)
    start = s.index(f"\n## {number}.")
    return s[start:s.index(f"\n## {number + 1}.", start)]


def plan_weight(pin):
    """The architecture plan's trace to the domain, by hub, read at the commit that last holds it, against the domain's rows."""
    import collections
    show = subprocess.run(["git", "-C", ROOT, "show", f"{pin}:architecture/depends.tsv"], capture_output=True, text=True)
    if show.returncode:
        return []
    lines = show.stdout.strip("\n").split("\n")
    head = lines[0].split("\t")
    trace = collections.Counter()
    for line in lines[1:]:
        m = re.match(r"DR[A-Z]?-([A-Z]+)-", dict(zip(head, line.split("\t")))["domain_id"])
        if m:
            trace[m.group(1)] += 1
    domain = collections.Counter()
    for t in DOMAIN_TABLES:
        for r in rows(f"studies/class-model/domain/{t}.tsv"):
            domain[r["id"].split("-")[1]] += 1
    out = []
    for name, hubs in (("money_country", ("PAY", "MKS")), ("orders", ("ORD",)), ("catalog_marketing", ("CAT", "MKT"))):
        out.append((f"trace_{name}", sum(trace[h] for h in hubs), f"rows of architecture/depends.tsv at {pin[:8]} on hubs " + ", ".join(hubs)))
        out.append((f"domain_{name}", sum(domain[h] for h in hubs), "rows of the domain's eight tables on the same hubs"))
    out.append(("trace_rows_on_items", sum(trace.values()), f"rows of architecture/depends.tsv at {pin[:8]} naming a domain item"))
    return out


def measures():
    out = []
    n = sum(len(rows(f"studies/class-model/domain/{t}.tsv")) for t in DOMAIN_TABLES)
    out.append(("domain_rows", n, "rows with a status in the domain's eight tables: " + ", ".join(DOMAIN_TABLES)))

    inv = rows("reports/agent-path-inventory.tsv")
    out.append(("path_documents", len(inv), "rows of reports/agent-path-inventory.tsv"))
    stale = [r for r in inv if r["action"] in NOT_CURRENT]
    out.append(("not_current_documents", len(stale), "inventory rows whose action is: " + " / ".join(NOT_CURRENT)))
    out.append(("not_current_words", sum(int(r["words"]) for r in stale), "their words, as the inventory counts them"))
    out.append(("not_current_present", sum(os.path.exists(os.path.join(ROOT, r["path"])) for r in stale),
                "of those, still in the working tree"))

    r = resume_here()
    out.append(("resume_here_words", words(r), "STATE.md, from \"Resume here\" to \"Where the work is\""))
    first = words(r) + sum(words(text(p)) for p in FIRST_READ)
    out.append(("first_read_words", first, "what CLAUDE.md has the coordinating session read first: "
                "\"Resume here\", " + ", ".join(FIRST_READ)))
    out.append(("plan_words", words(text("PLAN.md")), "words in PLAN.md"))
    out.append(("plan_s9_words", words(section("PLAN.md", 9)), "words in PLAN.md section 9"))
    for action, name in (("rewrite under the new frame", "to_rewrite"), ("check under the new frame", "to_check")):
        out.append((name, sum(r["action"].startswith(action) for r in inv), f"inventory rows whose action starts \"{action}\""))
    hits = ["vote", "app_not_enough", "one_item_one_part", "class_first", "country_money"]
    for r in inv:
        if r["path"] in ("CLAUDE.md", "PLAN.md"):
            out.append((f"old_frame_hits_{r['path'].split('.')[0]}", sum(int(r[h]) for h in hits),
                        f"the inventory's counts of the old frame's terms in {r['path']}: " + ", ".join(hits)))
    plan = text("architecture/plan.md") if os.path.exists(os.path.join(ROOT, "architecture/plan.md")) else ""
    for name, pat in (("country", r"countr(?:y|ies)"), ("money", r"money|payments?"), ("extension", r"extensions?|apps?|channels?")):
        out.append((f"arch_plan_{name}_words", len(re.findall(rf"(?i)\b(?:{pat})\b", plan)),
                    f"whole-word matches of /{pat}/ in architecture/plan.md, case ignored"))
    out += plan_weight("3c157cb664e51c053ad9c4a31f30f0e22cc93cc2")
    out.append(("plan_s9_lines", len(re.findall(r"(?m)^ *- ", section("PLAN.md", 9))),
                "bulleted lines in PLAN.md section 9"))
    taken = glob.glob(os.path.join(ROOT, "studies/class-model/**/*-taken.*"), recursive=True)
    out.append(("taken_files", len(taken), "studies/class-model/**/*-taken.* (findings' dispositions, one file each)"))

    dec = rows("decisions-in-force.tsv")
    held = {d["row"] for d in dec if d["standing"] in ("in force", "in part")}
    out.append(("rows_in_force", len(held), "decisions-in-force.tsv rows whose standing is \"in force\" or \"in part\""))
    founder = rows("founder-decisions.tsv")
    on_message = 0
    for i, f in enumerate(founder, start=1):
        if str(i) in held and "founder-messages/" in "\t".join(v or "" for v in f.values()):
            on_message += 1
    out.append(("rows_in_force_on_a_message", on_message,
                "of those, rows of founder-decisions.tsv that cite a file in founder-messages/"))
    return out


def main():
    for name, value, how in measures():
        print(f"{name}\t{value}\t{how}" if "--tsv" in sys.argv else f"{name}: {value} ({how})")


if __name__ == "__main__":
    main()

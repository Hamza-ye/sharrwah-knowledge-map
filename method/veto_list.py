"""The veto list at GM, written from the decision links (the founder, 12 December; DR-domain-design.md, section 7).

Usage: python3 -I method/veto_list.py [--out PATH]      (default: print)

It takes every ruling whose `rests_as` is `binds` on a domain item in `architecture/depends.tsv`, and nothing else.
For each: what it decides, what it binds (each item with its record, its words and the status the merge computed),
what it rests on otherwise (`reads`, `assumes`) and leaves open, and why, its risk and its alternative, in the plan's own
words. Those come from `architecture/plan.md` (section 7's "Decides", "Why", "Risks" and "Instead" for its rulings),
or from a subject's register row (its own columns, as they are). A founder row is never listed: the founder's decisions
aren't the founder's to veto. Every other ruling stays in the files, open to veto.

Exits 1 if a binding row names a key or an id it can't read.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_impact as I  # noqa: E402
import domain_merge as M  # noqa: E402

PARTS = ("Decides", "Why", "Risks", "Instead")
WORDS = {"records": "record", "fields": "field", "states": "state", "events": "transition", "extensions": "point",
         "settings": "setting", "rules": "rule", "actors": "action", "qualities": "quality"}


def plan_rulings(root=M.ROOT):
    """{heading: {part: text}} from architecture/plan.md, section 7."""
    text = open(os.path.join(root, "architecture/plan.md"), encoding="utf-8").read()
    sec = re.search(r"^## 7\..*?(?=^## )", text, re.M | re.S)
    out = {}
    for m in re.finditer(r"^### (.+?)\n(.*?)(?=^### |\Z)", sec.group(0) if sec else "", re.M | re.S):
        parts = {}
        for p in PARTS:
            b = re.search(r"^- \*\*" + p + r":\*\* (.+)$", m.group(2), re.M)
            parts[p] = b.group(1).strip() if b else "(not stated)"
        out[m.group(1).strip()] = parts
    return out


def register_rows(root=M.ROOT):
    """{id: (register path, row)} from every subject's register."""
    out = {}
    import glob
    for reg in sorted(glob.glob(os.path.join(root, "studies/subjects/*/register.tsv"))):
        head, rows = M.read_tsv(reg)
        for r in rows:
            d = dict(zip(head, r))
            out[d.get("id", "")] = (os.path.relpath(reg, root), d)
    return out


def register_words(k, row):
    """(heading, {part: text}) for a register row, from its own columns as they are, in the plan's four parts.

    Decides: its answer, else its recommendation, with its status. Why: its trade-off and what it closes. Risks: its
    cost later and when it reopens. Its alternative: its alternatives. The evidence and the keys it answers stay in
    the register, which the source line names."""
    def cols(*names):
        parts = [f"{label}{row[c].strip()}" for c, label in names if row.get(c, "").strip()]
        return " ".join(p if p[-1] in ".!?)" else p + "." for p in parts)
    head = f"{k}: {row['question']}" if row.get("question") else k
    words = {
        "Decides": cols(("answer", ""), ("recommendation", "")) + (f" (Status: {row['status']}.)" if row.get("status") else ""),
        "Why": cols(("trade_off", ""), ("closes", "It closes: ")),
        "Risks": cols(("cost_later", "Cost to change later: "), ("reopens_when", "Reopens when: ")),
        "Instead": row.get("alternatives", ""),
    }
    return head, words


def describe(i, every):
    r = every[i]
    what = r.get(WORDS.get(r["_file"], ""), "")
    rec = I.record_of(i, r)
    status = r.get("status", "(no status: a quality)")
    return f"`{i}` ({rec}): {what}; {status}"


def build(root=M.ROOT, domain=M.DOMAIN, depends=None):
    every = I.items(domain)
    links = I.read_links(depends or os.path.join(root, M.DEPENDS))
    rulings, registers = plan_rulings(root), register_rows(root)
    problems, out = [], []
    keys = []
    for L in links:
        if L["rests_as"] == "binds" and L["decision_key"] not in keys:
            keys.append(L["decision_key"])
    for k in keys:
        if k.startswith("founder:"):
            continue
        mine = [L for L in links if L["decision_key"] == k]
        for L in mine:
            if L["domain_id"] != "none" and L["domain_id"] not in every:
                problems.append(f"{k}: {L['domain_id']} is no domain id")
        if k.startswith("arch:ruling:"):
            head = k[len("arch:ruling:"):]
            if head not in rulings:
                problems.append(f"{k}: no section 7 heading has those words")
                continue
            words, source = rulings[head], "`architecture/plan.md`, section 7"
        elif k in registers:
            reg, row = registers[k]
            head, words = register_words(k, row)
            source = f"`{reg}`, row {k}" + (f"; its rationale: {row['rationale_at']}" if row.get("rationale_at") else "")
        else:
            problems.append(f"{k}: only section 7's rulings and the registers' rows are read for the list")
            continue
        out.append(f"## {head}\n")
        out.append(f"*From {source}.*\n")
        out.append(f"- **Decides:** {words['Decides']}")
        for how, label in (("binds", "Binds"), ("reads", "Rests on"), ("assumes", "Assumes"),
                           ("leaves open", "Leaves open")):
            ids = [L["domain_id"] for L in mine if L["rests_as"] == how and L["domain_id"] in every]
            if ids:
                out.append(f"- **{label}:**")
                out += [f"  - {describe(i, every)}" for i in ids]
        for p in PARTS[1:]:
            if words.get(p):
                out.append(f"- **{p if p != 'Instead' else 'Its alternative'}:** {words[p]}")
        out.append("")
    page = ["# The veto list", "",
            "Generated by `method/veto_list.py` from `architecture/depends.tsv`: every ruling that binds a domain item, "
            "and nothing else. Each status is the one the merge computed. Every other ruling stays in the files, open "
            "to veto.", ""] + (out or ["No ruling binds a domain item.", ""])
    return "\n".join(page), problems


def main(argv):
    page, problems = build()
    for p in problems:
        print("PROBLEM\t" + p, file=sys.stderr)
    if "--out" in argv:
        with open(argv[argv.index("--out") + 1], "w", encoding="utf-8") as f:
            f.write(page)
    else:
        print(page)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

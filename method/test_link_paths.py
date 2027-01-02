"""Tests of the link writer and its check (method/link_paths.py). Usage: python3 -I method/test_link_paths.py

Each rule has a case that must become a link and one that must stay as it is; the fixtures name files of this
repository, and an evidence repository's where its clone is there. Exits 1 on any failure.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import link_paths as L

fails = 0


def check(got, want, what):
    global fails
    ok = got == want
    fails += not ok
    print(("ok   " if ok else "FAIL ") + what + ("" if ok else f"\n     got  {got!r}\n     want {want!r}"))


repos = L.Repos()
HEAD = repos.head[L.OWN]
DOC = "studies/class-model/briefs/PL-pilot.md"


def link(text, doc=DOC, **k):
    return L.link_all(L.Linker(repos, **k), {doc: text})[doc][0]


here = f"{L.OWNER}{L.OWN}"
check(link("See `STATE.md`."), "See [`STATE.md`](../../../STATE.md).", "a file of the root, from a document's folder")
check(link("See STATE.md now"), "See [STATE.md](../../../STATE.md) now", "a name outside code")
check(link("in `studies/concern-map/`:"), "in [`studies/concern-map/`](../../concern-map):", "a folder")
check(link("`DR-domain-design.md`"), "[`DR-domain-design.md`](DR-domain-design.md)", "a file beside the document")
check(link("(`PLAN.md`, section 9)"), "([`PLAN.md`](../../../PLAN.md#9-keeping-it-coherent-across-sessions), section 9)", "a section named after a file")
check(link("`PLAN.md` L23"), f"[`PLAN.md`]({here}/blob/{HEAD}/PLAN.md?plain=1#L23) L23", "a line named after a file")
check(link("`method/check_domain.py:9-12`"), f"[`method/check_domain.py:9-12`]({here}/blob/{HEAD}/method/check_domain.py#L9-L12)", "lines inside the name")
check(link("`python3 -I method/check_domain.py --x`"), "[`python3 -I method/check_domain.py --x`](../../../method/check_domain.py)", "a command: its script")
check(link("merged as PR #10."), f"merged as [PR #10]({here}/pull/10).", "a pull request")
check(link(f"at `{HEAD[:9]}`"), f"at [`{HEAD[:9]}`]({here}/commit/{HEAD})", "a commit")
check(link("`help.shopify.com/en/manual/markets`"), "[`help.shopify.com/en/manual/markets`](https://help.shopify.com/en/manual/markets)", "an address without https://")

for text, what in [
    ("[`STATE.md`](../../../STATE.md)", "text already in a link"), ("[the state][s] of `x`\n\n[s]: ../../../STATE.md", "a link by reference, and its definition"),
    ("```\ncat STATE.md\n```", "a code block"), ("https://example.com/STATE.md", "an address"), ("`needs.tsv` and `no/such/file.md`", "a file nothing holds"),
    ("`items.jsonl`", "a bare name of many files, with no folder before it"), ("`<record>/model.tsv`", "a pattern"), ("1234567 rows", "a number is no commit"),
]:
    check(link(text), text, "stays: " + what)

# A short name several files have: only the one in the document's own study (28 December: elsewhere 128 of 233 were wrong).
check(link("each platform's `citations.tsv`"), "each platform's `citations.tsv`", "a name many folders hold is left as it is")
check(link("`concerns.tsv`", doc="studies/subjects/S-02/briefs/A-one-platform.md"), "[`concerns.tsv`](../concerns.tsv)", "but the document's own study's is linked")
check(link("`rows.tsv`", doc="studies/class-model/briefs/PL-pilot-tasks.md"), "`rows.tsv`", "a name listed as no file here")
check(link("See `README.md`."), "See `README.md`.", "a README nobody names: every folder has one (28 December: 63 of 64 were wrong)")
check(link("each repository's `CLAUDE.md`"), "each repository's `CLAUDE.md`", "a kind of file")
check(link("this repository's `README.md`"), "this repository's [`README.md`](../../../README.md)", "but this repository's, where the sentence says so")
if L.SH in repos.head:
    check(link("observed-sh's guides (`README.md`)"), f"observed-sh's guides ([`README.md`]({L.OWNER}{L.SH}/blob/{repos.head[L.SH]}/README.md))", "and another's, where it names it")
if any(c == L.RESET for c in repos.gone.values()):
    name = next(p.rsplit("/", 1)[-1] for p, c in sorted(repos.gone.items()) if c == L.RESET and p.count("/") > 2
                and len(repos.gone_ends[p.rsplit("/", 1)[-1]]) == 1 and p.rsplit("/", 1)[-1] not in repos.ends and L.re.fullmatch(r"[\w-]+\.tsv", p.rsplit("/", 1)[-1]))
    check(link(f"`{name}`"), f"`{name}`", "a short name never opens what the reset removed")
if repos.gone:
    old = L.git(L.OWN, "rev-parse", "6d9f54b0").strip()
    check(link("`STATE.md` at `6d9f54b0`").split(" at ")[0], f"[`STATE.md`]({here}/blob/{old}/STATE.md)", "a commit named after a file: that version")

twice = "`STATE.md`, `PLAN.md` L23; `method/check_domain.py:9`, PR #10 and `studies/class-model/`"
check(link(link(twice)), link(twice), "a second run changes nothing")
check(link("See `STATE.md`.", full=HEAD), f"See [`STATE.md`]({here}/blob/{HEAD}/STATE.md).", "a pull request's text: the full address")
check(link("- `STATE.md`\n  - `PLAN.md`\n\n| `STATE.md` | x |").count("]("), 3, "lists and tables")

if repos.gone:
    gone = "architecture/plan.md"
    check(link(f"`{gone}`"), f"[`{gone}`]({here}/blob/{repos.gone[gone]}/{gone})", "a file that left the tree: its last version")
else:
    print("skip a file that left the tree: this clone has no history")

if L.SH in repos.head:
    sh = repos.head[L.SH]
    base = f"{L.OWNER}{L.SH}"
    check(link("observed-sh's `README.md`"), f"observed-sh's [`README.md`]({base}/blob/{sh}/README.md)", "another repository's file, by its owner")
    check(link("other-product-class's `zid/`"), f"other-product-class's [`zid/`]({L.OWNER}{L.OPC}/tree/{repos.head[L.OPC]}/zid)", "a folder, by its owner") if L.OPC in repos.head else None
    check(link("observed-sh or observed-sa could hold it (`PLAN.md`)"), "observed-sh or observed-sa could hold it ([`PLAN.md`](../../../PLAN.md))", "a repository named without owning the file leaves it this one's")
    check(link(f"`observed-sh@{sh[:9]}:README.md L3`"), f"[`observed-sh@{sh[:9]}:README.md L3`]({base}/blob/{sh}/README.md?plain=1#L3)", "a key, with its line")
    a = "`structures/shopify/admin-graphql-schema/2026-10`"
    got = link(f"{a} and its `meta.json`\n\nLater, `meta.json`")
    check(got.count("/admin-graphql-schema/2026-10/meta.json)"), 1, "a bare name after a folder is that folder's, in its paragraph only")
else:
    print("skip the evidence repositories: not cloned here")

broken = L.Linker(repos).broken(DOC, "[a](no-such.md) [b](../../../PLAN.md#no-such-heading) [c](../../../PLAN.md#6-the-rules-this-plan-adopts) [d](https://x.org/y) [e](IN-pilot.md)")
check([b[1] for b in broken], ["no-such.md", "../../../PLAN.md#no-such-heading"], "links that lead nowhere are found, and only those")

print(f"{fails} failure(s)" if fails else "all link_paths tests pass")
sys.exit(1 if fails else 0)

"""Tests of the access layer to observed-sh (method/sh_access.py; studies/class-model/briefs/DR-access.md, section 2.6).

Usage: python3 -I method/test_sh_access.py      (also: python3 -I method/sh_access.py --self-test)

Each test holds the case that must fail beside the one that must pass:
1. coverage: the exclusions as built pass; a shadow copy with one folder's entry dropped, and one with one file's
   entry dropped, must each fail on exactly that entry.
2. newer captures: a shadow registry that marks a folder the domain's rows cite superseded must list exactly the keys
   citing it; a shadow registry that marks none superseded must list none.
3. fidelity: an extracted item's key passes; the same key with one character altered (in its sha256, its locator, its
   path, its --in) must fail, for a view row, a schema member, a Markdown section and a JSON document's member.
4. the build gives the same bytes twice: a build of seven structures (views, a schema, Markdown, a JSON document, a
   PDF left out, a folder with no label, an older capture) in two scratch folders, each part's sha256 equal, and
   equal to the part's sha256 in extract-parts.tsv (the build from the pinned commit).
5. the lookup's output is bounded, and every pointer it gives resolves (its key read back as in test 3).
6. every node of the Help Center's manual trees resolves at its key, with its title and url.
The tests read the built extract (`sh_access.py build`); a test whose input is not built says so and fails.
Exits 1 on any failure.
"""
import csv
import json
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sh_access as S  # noqa: E402
import domain_keys as K  # noqa: E402

FAILS = []


def check(cond, what):
    print(("ok   " if cond else "FAIL ") + what)
    if not cond:
        FAILS.append(what)


def shadow_excluded(drop_scope):
    p = S.paths()
    rows = S.read_tsv(p["excluded"])
    victim = next(r for r in rows if r["scope"] == drop_scope and r["default"] == "yes")
    tmp = tempfile.mkdtemp(prefix="sh-access-")
    fp = os.path.join(tmp, "excluded.tsv")
    S.write_tsv(fp, ["entry", "scope", "structure", "default", "reason"],
                [[r[c] for c in ("entry", "scope", "structure", "default", "reason")] for r in rows if r is not victim])
    return fp, victim["entry"], tmp


def test_coverage():
    problems, counts = S.coverage(quiet=True)
    check(not problems, f"coverage passes on the exclusions as built ({counts.get('extracted', 0)} folders extracted)")
    for scope in ("folder", "file"):
        fp, entry, tmp = shadow_excluded(scope)
        problems, _ = S.coverage(excluded=fp, quiet=True)
        check(len(problems) >= 1 and all(entry in x for x in problems if "neither" in x) and
              any(x.startswith(entry + ":") for x in problems),
              f"coverage fails when the {scope} entry {entry} is dropped from a shadow copy ({len(problems)} problem(s))")
        shutil.rmtree(tmp)


def shadow_registry(mark):
    """The registry's bytes at the commit, with each folder in `mark` marked superseded, or every row default yes
    where mark is None."""
    data = S.show(S.COMMIT, S.REGISTRY).decode("utf-8")
    lines = data.split("\n")
    head = lines[0].split("\t")
    d = head.index("default")
    out = [lines[0]]
    for l in lines[1:]:
        if not l:
            out.append(l)
            continue
        c = l.split("\t")
        if mark is None:
            c[d] = "yes"
        elif c[0] in mark:
            c[d] = f"no: {c[0]}@shadow"
        out.append("\t".join(c))
    return "\n".join(out).encode("utf-8")


def test_newer():
    folder = "structures/shopify/help-center/help.shopify.com@en-ar"
    today = S.newer(quiet=True)
    got = S.newer(reg_data=shadow_registry({folder}), quiet=True)
    mine = [x for x in got if x[4] == folder]
    expect = 0
    import domain_merge as M
    for f in M.ITEM_FILES:
        fp = os.path.join(M.DOMAIN, f + ".tsv")
        if not os.path.isfile(fp):
            continue
        head, rows = M.read_tsv(fp)
        for r in rows:
            for _, _, key in M.evidence_entries(dict(zip(head, r)).get("evidence")):
                k = K.parse_key(key)
                if k and k["repo"] == "observed-sh" and k["path"].startswith(folder + "/"):
                    expect += 1
    check(expect > 0 and len(mine) == expect and len(got) == len(today) + expect,
          f"a shadow registry marking {folder} superseded lists its {expect} citing key(s) ({len(mine)} listed), "
          f"beside today's {len(today)}")
    none = S.newer(reg_data=shadow_registry(None), quiet=True)
    check(none == [], f"a shadow registry marking no folder superseded lists none ({len(none)} listed)")


def first_item(part, pred):
    fp = os.path.join(S.paths()["extract"], part)
    with open(fp, "rb") as f:
        for line in f:
            it = json.loads(line)
            if pred(it):
                return it
    return None


def alter(key, where):
    k = K.parse_key(key)
    if where == "sha":
        c = "0" if k["sha"][5] != "0" else "1"
        return key.replace(k["sha"], k["sha"][:5] + c + k["sha"][6:])
    if where == "loc":
        loc = K.enc(k["loc"])
        i = max(j for j, ch in enumerate(loc) if ch.isdigit())
        new = loc[:i] + str((int(loc[i]) + 1) % 10) + loc[i + 1:]
        return key.replace(" " + loc + " ", " " + new + " ", 1)
    if where == "path":
        return key.replace(k["path"], k["path"][:-1] + ("x" if k["path"][-1] != "x" else "y"), 1)
    if where == "inside":
        ins = K.enc(k["inside"])
        i = max(j for j, ch in enumerate(ins) if ch.isdigit())
        new = ins[:i] + str((int(ins[i]) + 1) % 10) + ins[i + 1:]
        return key.replace("--in " + ins, "--in " + new, 1)


def test_fidelity():
    cases = [
        ("a view row", "shopify/admin-roles.jsonl", lambda it: it["unit"] == "row" and it["form"] == "view"),
        ("a schema member", "shopify/admin-graphql-schema.jsonl",
         lambda it: it["unit"] == "member" and "/fields/" in it["key"] and it["default"] == "yes"),
        ("a Markdown section", "shopify/help-center.jsonl", lambda it: it["unit"] == "lines"),
        ("a JSON document's member", "shopify/admin-api-state.jsonl", lambda it: it["file"].endswith(".json")),
    ]
    for name, part, pred in cases:
        it = first_item(part, pred)
        if it is None:
            check(False, f"fidelity: no {name} in {part} (build the extract first)")
            continue
        ok, why, _ = S.check_item(it)
        check(ok, f"fidelity: {name}'s key resolves and holds its quote ({why})")
        k = K.parse_key(it["key"])
        for where in ("sha", "loc", "path") + (("inside",) if k["inside"] else ()):
            if where == "loc" and not any(ch.isdigit() for ch in k["loc"]):
                continue
            bad = dict(it, key=alter(it["key"], where))
            if bad["key"] == it["key"]:
                check(False, f"fidelity: could not alter {name}'s {where}")
                continue
            try:
                ok2, why2, _ = S.check_item(bad)
            except Exception as e:       # a key that resolves to nothing at all fails too
                ok2, why2 = False, f"{type(e).__name__}"
            check(not ok2, f"fidelity: {name}'s key with one character of its {where} altered fails ({why2[:70]})")


ONLY = ["shopify/admin-roles", "shopify/billing-plans", "shopify/open-source/money", "shopify/shipping-label-documents",
        "shopify/admin-router", "shopify/admin-api-store-setup", "shopify/admin-route-titles-en"]


def test_build_twice():
    a, b = tempfile.mkdtemp(prefix="sh-access-a-"), tempfile.mkdtemp(prefix="sh-access-b-")
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        pa = S.build(access=a, only=ONLY, index=False)
        pb = S.build(access=b, only=ONLY, index=False)
    check(pa == pb and len(pa) >= 5, f"the build gives the same bytes twice ({len(pa)} parts: "
                                     + ", ".join(f"{x[0]} {x[3][:12]}" for x in pa) + ")")
    built = {r["part"]: r["sha256"] for r in S.read_tsv(S.paths()["parts"])}
    same = all(built.get(x[0]) == x[3] for x in pa)
    check(same, "each part equals its sha256 in extract-parts.tsv (the full build from the pinned commit)")
    shutil.rmtree(a)
    shutil.rmtree(b)


def test_lookup():
    if not os.path.exists(S.paths()["db"]):
        check(False, "lookup: no lookup.sqlite (run sh_access.py build)")
        return
    S.load_older()
    res = S.lookup("refund pending negative balance", top=5)
    check(len(res["results"]) <= 5 and all(len(r["pointers"]) <= 3 for r in res["results"]) and
          all(len(q) <= 3 for r in res["results"] for p in r["pointers"] for q in [p["quotes"]]),
          f"lookup output is bounded ({len(res['results'])} groups)")
    bad = 0
    for r in res["results"]:
        for p in r["pointers"]:
            k = K.parse_key(p["key"])
            try:
                v, _ = K.located(k)
                got = K.lines_sha(v) if isinstance(v, str) and K.text_value(k) else K.json_sha(v)
                text = v if isinstance(v, str) else "\n".join(x for _, x in S.leaves(v, "", False))
                ok = got == k["sha"] and all(q[:-1] in text if q.endswith("…") else q in text
                                             for _, q in p["quotes"])
            except Exception:
                ok = False
            bad += not ok
    check(bad == 0, f"every pointer the lookup gives resolves at its key, its quotes in its value ({bad} failed)")


def test_tree():
    """Every node of the manual trees resolves at its key (the menu entry it was read from), its title Shopify's."""
    bad, n = 0, 0
    for loc in ("en", "ar"):
        for r in S.read_tsv(S.paths()["tree"](loc)):
            k = K.parse_key(r["key"])
            try:
                v, _ = K.located(k)
                ok = K.json_sha(v) == k["sha"] and v.get("title") == K.unesc(r["title"]) and \
                    v.get("url") == K.unesc(r["url"])
            except Exception:
                ok = False
            bad += not ok
            n += 1
    check(n > 5000 and bad == 0, f"each of the {n} manual tree nodes resolves at its key, with its title and url "
                                 f"({bad} failed)")
    r = S.read_tsv(S.paths()["tree"]("en"))[0]
    wrong = dict(r, title=r["title"] + "x")
    v, _ = K.located(K.parse_key(wrong["key"]))
    check(v.get("title") != K.unesc(wrong["title"]), "a node whose title is altered does not match its key's entry")


def main():
    for t in (test_coverage, test_newer, test_fidelity, test_build_twice, test_lookup, test_tree):
        print(f"-- {t.__name__}")
        t()
    print(f"{len(FAILS)} failure(s)" if FAILS else "all sh_access tests pass")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())

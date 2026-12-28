"""Tests of the access layer to observed-sh (method/sh_access.py; studies/class-model/briefs/DR-access.md, section 2.6,
and the corrections of DR-access-fix.md after the inspection, studies/class-model/inspection-access.md).

Usage: python3 -I method/test_sh_access.py      (also: python3 -I method/sh_access.py --self-test)

Each test holds the case that must fail beside the one that must pass, and runs the code (on small fixtures, shadow
copies, or the built extract):
1. coverage: the exclusions as built pass; a shadow copy with one folder's entry dropped, and one with one file's
   entry dropped, must each fail on exactly that entry.
2. newer captures: a shadow registry that marks a folder the domain's rows cite superseded must list exactly the keys
   citing it; a shadow registry that marks none superseded must list none.
3. newer captures by identity (IA-1, IA-2): on fixtures, a member found by its name where it moved, one removed not
   there, a name stated twice or an element with no name unjudged; on today's rows, the router keys cited at older
   commits are found by their route id in the newer build, read at the registry's commit (none "not there"), and a
   member one index on is moved, not changed.
4. fidelity: an extracted item's key passes; the same key with one character altered (in its sha256, its locator, its
   path, its --in) must fail, for a view row, a schema member, a Markdown section and a JSON document's member.
5. the build gives the same bytes twice: a build of seven structures (views, a schema, Markdown, a JSON document, a
   PDF left out, a folder with no label, an older capture) in two scratch folders, each part's sha256 equal, and
   equal to the part's sha256 in extract-parts.tsv (the build from the pinned commit).
6. origin (IA-4): compose() and Origins on fixtures; on the extract, an index table's lines, a capture's records and a
   view's rows carry the origin their sidecar, READING or contract states; meta.json's title is extracted, and no
   exclusion calls meta.json "not Shopify's words" (IA-6).
7. the index and the lookup, on a fixture index built by build_index (IA-3, IA-5, IA-7, IA-8, IA-11): values whose
   strings match but whose numbers differ are not folded; identical values fold, a default folder's item shown,
   every other place (more than ten) listed in same-value-places.tsv at the lines the pointer names; an older
   capture's own words are found as its own pointer, marked with its default; no item is listed with another by
   position; every pointer is printed with its origin; the dropped words are printed; the files holding matching
   items no pointer names are named; --all writes every match; nothing widens the question.
8. on the built index: every item of the superseded folders (the older router builds among them) is an item of the
   index or a listed place; the lookup's output is bounded, and every pointer it gives resolves.
9. the manual trees (IA-12): every node resolves at its key, with its title and url; on a fixture, each menu is held
   apart, in its own order; on the built trees, each menu's rows are together, its top in its pages' order, and no
   page's menu lists two children in the order opposite to the tree's.
10. the reading guide (IA-9): the statements the inspection found contradicted are gone, its corrections are in, and
   each part's word count is its own.
The tests read the built extract (`sh_access.py build`); a test whose input is not built says so and fails.
Exits 1 on any failure.
"""
import contextlib
import io
import json
import os
import re
import shutil
import sqlite3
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


def guarded(fn):
    """A test that raises fails (an old shape of the code raises where the fix changed a signature)."""
    def run():
        try:
            fn()
        except Exception as e:
            check(False, f"{fn.__name__} raised {type(e).__name__}: {str(e)[:200]}")
    run.__name__ = fn.__name__
    return run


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
    check(all(x[6] in ("not there", "unjudged") for x in mine),
          "a cited folder whose newer folder is not held gives no item there: each key not there or unjudged "
          f"({sorted(set(x[6] for x in mine))})")
    none = S.newer(reg_data=shadow_registry(None), quiet=True)
    check(none == [], f"a shadow registry marking no folder superseded lists none ({len(none)} listed)")


def test_newer_identity():
    """IA-1, IA-2: the cited item is found by what Shopify states about it, never by position."""
    old = {"at": "/data/__schema/types/7", "name": "LineItem", "fields": [
        {"name": "id", "description": "ID"}, {"name": "merchantEditable", "description": "Editable"},
        {"name": "gone", "description": "Removed later"}]}
    new = {"at": "/data/__schema/types/9", "name": "LineItem", "fields": [
        {"name": "id", "description": "ID"}, {"name": "added", "description": "New"},
        {"name": "merchantEditable", "description": "Editable"}]}
    steps, why = S.steps_of(old, "/fields/1")
    p, v, bad = S.follow(new, steps)
    check(steps == [("key", "fields"), ("in", "name", "merchantEditable")] and p == "/fields/2" and
          v == old["fields"][1] and bad is None,
          f"a member that moved is found by its name at its new place ({p}), not by its old position (/fields/1 holds "
          f"{new['fields'][1]['name']})")
    p, v, bad = S.follow(new, S.steps_of(old, "/fields/2")[0])
    check(p is None and bad and bad[0] == "not there", f"a member whose name the newer type lacks is not there ({bad})")
    twice = dict(new, fields=new["fields"] + [{"name": "id", "description": "again"}])
    p, v, bad = S.follow(twice, S.steps_of(old, "/fields/0")[0])
    check(p is None and bad and bad[0] == "unjudged", f"a name stated by two members is unjudged ({bad})")
    steps, why = S.steps_of({"list": [{"x": 1}]}, "/list/0")
    check(steps is None and why, f"an element that states no name or id gives no identity ({why})")
    route = {"at": "10-20", "id": "parent", "children": [{"id": "packing-slips", "title": {"value": "Edit"}}]}
    ident, why = S.identity("structures/shopify/admin-router/items.jsonl", route, "/children/0/title")
    check(ident == (("route", "id", "packing-slips"), [("key", "title")]),
          f"a route's member is identified by the innermost route's id, then its key ({ident})")

    old_c, new_c, fo, n = "f" * 40, "e" * 40, FX + "/old", FX + "/new"
    rows = {"A": {"at": "/0/3", "name": "A", "x": 1, "items": [{"name": "p", "v": 1}, {"name": "q", "v": 2}]},
            "B": {"at": "/0/4", "name": "B", "x": 1}, "C": {"at": "/0/6", "name": "C", "x": 1}}
    newer_rows = [{"at": "/0/5", "name": "A", "x": 1, "items": [{"name": "q", "v": 2}, {"name": "p", "v": 1}]},
                  {"at": "/0/4", "name": "B", "x": 2}, {"at": "/0/7", "name": "D", "x": 1},
                  {"at": "/0/8", "name": "D", "x": 1}]
    S._ROWS[(old_c, fo + "/items.jsonl")] = ([(r["at"], f"/{i}", r) for i, r in enumerate(rows.values())],
                                             {r["at"]: r for r in rows.values()})
    S._ROWS[(new_c, n + "/items.jsonl")] = ([(r["at"], f"/{i}", r) for i, r in enumerate(newer_rows)],
                                            {r["at"]: r for r in newer_rows})

    def judged(name, inside=None, value=None, sha_of=None):
        v = rows[name] if inside is None else K.pointer(rows[name], inside)
        k = K.parse_key(K.key("observed-sh", fo + "/items.jsonl", rows[name]["at"], inside, K.json_sha(v),
                              commit=old_c))
        return S.judge(k, fo, n, commit=new_c)
    got = {"A": judged("A"), "A member": judged("A", "/items/0"), "B": judged("B"), "C": judged("C")}
    rows["D"] = {"at": "/0/9", "name": "D", "x": 1}
    S._ROWS[(old_c, fo + "/items.jsonl")][0].append(("/0/9", "/3", rows["D"]))
    S._ROWS[(old_c, fo + "/items.jsonl")][1]["/0/9"] = rows["D"]
    got["D"] = judged("D")
    check(got["A"][0] == "changed" and "items (by name: in another order)" in got["A"][2] and
          got["A member"][0] == "moved" and K.parse_key(got["A member"][1])["inside"] == "/items/1" and
          K.parse_key(got["A member"][1])["loc"] == "/0/5" and got["B"][0] == "changed" and
          got["B"][2] == "differs: x" and got["C"][0] == "not there" and got["D"][0] == "unjudged",
          "judge(), on fixture rows read at the registry's commit: a row whose members moved is changed, with "
          "what differs; its member, found by name at its new row and index, moved; a changed value changed; a "
          "row whose name the newer folder lacks not there; a name two newer rows state unjudged "
          f"({ {x: y[0] for x, y in got.items()} })")
    one = {"at": "/0/3", "name": "A", "x": 1}
    S._ROWS[(new_c, n + "/items.jsonl")] = ([("/0/12", "/0", dict(one, at="/0/12"))], {"/0/12": dict(one, at="/0/12")})
    S._ROWS[(old_c, fo + "/items.jsonl")] = ([("/0/3", "/0", one)], {"/0/3": one})
    k = K.parse_key(K.key("observed-sh", fo + "/items.jsonl", "/0/3", None, K.json_sha(one), commit=old_c))
    g = S.judge(k, fo, n, commit=new_c)
    check(g[0] == "moved", f"a whole view row (its `at` like a line pointer, /0/3) holding the same value at another "
                           f"`at` is moved: its `at`, the capture's, is not compared ({g[0]})")
    for key in [x for x in S._ROWS if x[0] in (old_c, new_c)]:
        del S._ROWS[key]

    out = S.newer(quiet=True)
    router = [x for x in out if "admin-router" in x[4]]
    ok = bool(router)
    for x in router:
        k = K.parse_key(x[3])
        cited = S.cited(k)
        rid = S.K.pointer(cited[0], cited[1]).get("id")
        nk = K.parse_key(x[7]) if x[7] else None
        nv = K.located(nk)[0] if nk else None
        ok = ok and x[6] not in ("not there",) and nk and nk["commit"] == S.COMMIT and \
            nk["path"].startswith(x[5] + "/") and isinstance(nv, dict) and nv.get("id") == rid
    check(ok, f"each of the {len(router)} router key(s) cited at an older commit is found by its route id in the newer "
              f"build at the registry's commit {S.COMMIT[:10]} ({sorted(set(x[6] for x in router))})")
    # DRF-ORD-67's key as it stood before the migration's step 3 re-cited it at the newer capture (commit 476860f2),
    # pinned here so the judgement is tested whatever the domain cites today
    old67 = ("observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10/"
             "items.jsonl /data/__schema/types/1888 --in /fields/18 "
             "sha256:841b1b8b60db2d6e7ea039557354706f3fd22c15f48af9263f4fe57eb63a060f")
    _, _, outcome, nkey, _ = S.newer_key(old67)
    nk = K.parse_key(nkey) if nkey else None
    good = outcome == "moved" and nk and nk["inside"] == "/fields/19" and \
        K.located(nk)[0]["name"] == K.located(K.parse_key(old67))[0]["name"] == "merchantEditable"
    check(good, f"DRF-ORD-67's LineItem.merchantEditable (/fields/18) is moved, to /fields/19, not changed ({outcome})")
    from collections import Counter
    c = Counter(x[6] for x in out)
    check(set(c) <= {"same", "moved", "changed", "not there", "unjudged"} and sum(c.values()) == len(out),
          f"every key has one outcome ({dict(sorted(c.items()))})")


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


@guarded
def test_origin():
    """IA-4, IA-6: each item states whose words its value is, as observed-sh states it."""
    check(S.compose([("name", "platform"), ("run", "capture"), ("position", "rule")], "platform") ==
          "platform; capture: run; rule: position" and
          S.compose([("run_id", "capture"), ("note", "agent")]) == "capture: run_id; agent: note" and
          S.compose([("structure", "agent"), ("seen", "capture"), ("note", "agent")]) == "agent; capture: seen" and
          S.compose([("a", "platform"), ("b", "platform")]) == "platform",
          "compose(): one word where every field has it, else the main word and each other with its fields")
    o = S.Origins({"contract": {"fields": {"*": {"origin": "platform"}, "run": {"origin": "capture"},
                                           "frame": {"origin": "rule"}}},
                   "view": {"refs": {"frame": "frames.jsonl"}}})
    check(o.of({"at": "x", "name": "N", "run": "r"}, None, False) == "platform; capture: run" and
          o.of({"at": "x", "name": "N", "run": "r"}, "/run", False) == "capture" and
          o.of({"name": "N", "frame": 3}, None, True) == "capture; rule: frame",
          "Origins: a view row by its contract's fields, a member by its field, a capture's record by READING's rule")
    meta = json.load(open(S.paths()["meta"], encoding="utf-8"))
    check("origin" in meta["fields"] and "by_form" in meta["fields"]["origin"] and
          meta["fields"]["value"]["origin"] != "platform",
          "extract.meta.json says how origin is set, and no longer gives every value origin platform")
    want = {
        "index/structure-notes.tsv": "agent; capture: seen",
        "index/run-notes.tsv": "capture: run_id; agent: note",
    }
    for f, o_ in want.items():
        it = first_item("runs/index-tables.jsonl", lambda it: it["file"] == f)
        check(it is not None and it.get("origin") == o_,
              f"a line of {f} has origin {o_!r} (its sidecar's columns) ({it and it.get('origin')!r})")
    it = first_item("shopify/admin-live-events.jsonl", lambda it: it["form"] == "records")
    check(it is not None and it.get("origin", "").startswith("capture"),
          f"a capture's record (admin-live-events, a file view.rows does not name) is the capture's "
          f"({it and it.get('origin')!r})")
    it = first_item("shopify/admin-roles.jsonl", lambda it: it["form"] == "view")
    check(it is not None and it.get("origin") == "platform", f"a view row is the platform's ({it and it.get('origin')!r})")
    it = first_item("runs/actions.jsonl", lambda it: True)
    check(it is not None and it.get("origin") == "capture", f"a run's actions.jsonl row is the capture's "
                                                            f"({it and it.get('origin')!r})")
    ex = S.read_tsv(S.paths()["excluded"])
    meta_rows = [r for r in ex if r["entry"].endswith("/meta.json")]
    check(meta_rows and not any("not Shopify's words" in r["reason"] for r in meta_rows) and
          all("META_OWN" in r["reason"] for r in meta_rows),
          f"no meta.json is left out as \"not Shopify's words\"; each reason cites capture/fidelity.py's META_OWN "
          f"({len(meta_rows)} rows)")
    files = S.read_tsv(S.paths()["files"])
    titled = [r for r in files if r["form"] == "meta"]
    it = first_item("shopify/plan-comparison-public.jsonl", lambda it: it["form"] == "meta")
    ok = False
    if it:
        ok, why, _ = S.check_item(it)
    check(titled and it is not None and ok and it["origin"] == "platform",
          f"meta.json's title and caption are extracted ({len(titled)} meta.json files), each at its key")


FX = "structures/shopify/fx"
NEW, OLD = FX + "/new", FX + "/old"


def fixture_access():
    """A small extract, built into an index by build_index: an older capture (OLD, its default "no: NEW", captured
    after NEW, so that only the default decides which place is shown) beside its newer folder."""
    tmp = tempfile.mkdtemp(prefix="sh-access-fx-")
    items = []

    def add(folder, rel, loc, value, unit="row", origin="platform"):
        path = f"{folder}/{rel}"
        text = unit == "lines"
        sha = K.lines_sha(value) if text else K.json_sha(value)
        items.append({"key": K.key("observed-sh", path, loc, None, sha, commit=S.COMMIT), "structure": "shopify/fx",
                      "folder": folder, "default": "yes" if folder == NEW else f"no: {NEW}", "file": path,
                      "form": "file" if text else "view", "unit": unit, "origin": origin, "trail": [],
                      "value": value})
    add(NEW, "items.jsonl", "/0", {"at": "/0", "name": "Alpha", "price": 696, "text": "zebra price"})
    add(NEW, "items.jsonl", "/1", {"at": "/1", "name": "Alpha", "price": 588, "text": "zebra price"})
    for i in range(11):
        add(NEW, "items.jsonl", f"/g{i}", {"at": f"/g{i}", "name": "Gamma", "text": "quokka"})
    add(OLD, "items.jsonl", "/g0", {"at": "/g0", "name": "Gamma", "text": "quokka"})
    add(OLD, "items.jsonl", "/5", {"at": "/5", "name": "Delta", "text": "wombat"})
    add(NEW, "items.jsonl", "/7", {"at": "/7", "name": "Epsilon", "text": "ibis"})
    add(OLD, "items.jsonl", "/7", {"at": "/7", "name": "Zeta", "text": "ibis kiwi"})
    add(NEW, "items.jsonl", "/8", {"at": "/8", "name": "Note", "text": "capture note heron"}, origin="agent")
    for j in range(5):
        add(NEW, "page.md", f"L{3 * j + 1}-L{3 * j + 2}", f"## Heron {j}\nheron section {j}", unit="lines")
    p = S.paths(tmp)
    os.makedirs(os.path.join(p["extract"], "shopify"))
    with open(os.path.join(p["extract"], "shopify/fx.jsonl"), "wb") as f:
        for it in items:
            f.write((S.dumps({k: it[k] for k in S.FIELDS}) + "\n").encode("utf-8"))
    sha, n = S.sha_file(os.path.join(p["extract"], "shopify/fx.jsonl"))
    S.write_tsv(p["parts"], ["part", "items", "bytes", "sha256"], [("shopify/fx.jsonl", len(items), n, sha)])
    S.write_tsv(p["files"], ["file", "folder", "structure", "default", "form", "read_as", "items"],
                [(f"{NEW}/items.jsonl", NEW, "shopify/fx", "yes", "view", "rows by at", 15),
                 (f"{OLD}/items.jsonl", OLD, "shopify/fx", f"no: {NEW}", "view", "rows by at", 3),
                 (f"{NEW}/page.md", NEW, "shopify/fx", "yes", "file", "Markdown sections", 5)])
    reg = [{"folder": NEW, "captured": "2026-11-01T00:00:00Z"}, {"folder": OLD, "captured": "2026-12-01T00:00:00Z"}]
    S.build_index(tmp, reg=reg)
    return tmp, {it["value"]["at"] if isinstance(it["value"], dict) else it["key"]: it for it in items
                 if it["folder"] == NEW}, items


def ptr_keys(res):
    return [p["key"] for r in res["results"] for p in r["pointers"]]


@guarded
def test_index_fixture():
    tmp, by_at, items = fixture_access()
    try:
        res = S.lookup("zebra", top=10, access=tmp)
        a, b = by_at["/0"]["key"], by_at["/1"]["key"]
        check(a in ptr_keys(res) and b in ptr_keys(res),
              "IA-5: two places whose strings match but whose numbers differ (a price 696 and 588) are not folded: "
              "each is its own pointer")
        res = S.lookup("quokka", top=10, access=tmp)
        ps = [p for r in res["results"] for p in r["pointers"]]
        gk = [it["key"] for it in items if isinstance(it["value"], dict) and it["value"].get("name") == "Gamma"]
        shown = ps[0] if len(ps) == 1 else None
        lines = []
        if shown and shown["same_value_at"]:
            m = re.match(r"^\S+ L(\d+)-L(\d+)$", shown["same_value_at"])
            allp = open(S.paths(tmp)["places"], encoding="utf-8").read().split("\n")
            lines = [l.split("\t") for l in allp[int(m.group(1)) - 1:int(m.group(2))]]
        check(shown is not None and K.parse_key(shown["key"])["path"].startswith(NEW + "/") and
              shown["same_value_places"] == 11 and len(lines) == 11 and all(l[0] == shown["key"] for l in lines) and
              sorted(l[1] for l in lines) == sorted(k for k in gk if k != shown["key"]) and
              [l[2] for l in lines if l[1].split(":", 1)[1].startswith(OLD)] == [f"no: {NEW}"],
              "IA-5, IA-3: twelve places of one value fold into one pointer, the default folder's (though the older "
              "capture is captured later); all eleven others are listed, at the lines the pointer names, the older "
              f"capture's with its default ({shown and shown['same_value_places']} listed, {len(lines)} lines)")
        res = S.lookup("wombat", top=10, access=tmp)
        ps = [p for r in res["results"] for p in r["pointers"]]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            S.print_lookup(res)
        check(len(ps) == 1 and K.parse_key(ps[0]["key"])["path"].startswith(OLD + "/") and
              ps[0]["default"] == f"no: {NEW}" and f'"no: {NEW}"' in out.getvalue(),
              "IA-3: an older capture's own words are found, as its own pointer, marked with its registry default")
        res = S.lookup("ibis", top=10, access=tmp)
        groups = {p["key"]: r["group"] for r in res["results"] for p in r["pointers"]}
        e_new = by_at["/7"]["key"]
        e_old = next(it["key"] for it in items if it["folder"] == OLD and it["value"].get("at") == "/7")
        check(e_new in groups and e_old in groups and groups[e_new] != groups[e_old] and
              all(set(r) == {"rank", "structure", "file", "group", "pointers", "unlisted"} for r in res["results"]),
              "IA-3: the same locator in an older capture (another item) is its own pointer in its own group, never "
              "listed with the newer folder's item by position")
        res = S.lookup("heron", top=10, access=tmp)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            S.print_lookup(res)
        text = out.getvalue().split("\n")
        keys = [i for i, l in enumerate(text) if l.startswith("   observed-sh@")]
        check(keys and all(text[i + 1].startswith("     origin: ") for i in keys) and
              any(text[i + 1].startswith("     origin: agent") for i in keys),
              f"IA-4: every pointer is printed with its origin ({len(keys)} pointers; the capture's note as agent)")
        brief = io.StringIO()
        with contextlib.redirect_stdout(brief):
            S.print_lookup(res, brief=True)
        lines = brief.getvalue().rstrip("\n").split("\n")[1:-1]
        check(len(lines) == len(res["results"]) and all(" observed-sh@" in l and "  | " in l for l in lines)
              and all(len(l.split("  | ", 1)[1].split("  (+")[0]) <= 201 for l in lines),
              f"--brief: one line a group, its first pointer's key and quoted line, cut at 200 ({len(lines)} lines)")
        usage = io.StringIO()
        with contextlib.redirect_stdout(usage):
            rc = S.main(["lookup", "--help"])
        check(rc == 0 and usage.getvalue().startswith(S.__doc__.strip()[:40]),
              "lookup --help prints the usage, and looks up nothing")
        page = [r for r in res["results"] if r["group"] == f"{NEW}/page.md"]
        check(page and len(page[0]["pointers"]) == 3 and page[0]["unlisted"] == [(f"{NEW}/page.md", 2)] and
              f"2 in {NEW}/page.md" in out.getvalue(),
              "check 5: a group's matching items its three pointers leave out are counted, with their file")
        res = S.lookup("Out of stock X Shopify heron DRF-INV-5", top=1, access=tmp,
                       all_to=os.path.join(tmp, "all.tsv"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            S.print_lookup(res, os.path.join(tmp, "all.tsv"))
        dropped = dict(res["dropped"])
        allrows = open(os.path.join(tmp, "all.tsv"), encoding="utf-8").read().strip().split("\n")[1:]
        check(dropped.get("out") == "a stop word" and dropped.get("x") == "one letter" and
              dropped.get("Shopify") == "a reference platform's name" and
              dropped.get("DRF-INV-5") == "a domain record's id" and "dropped from the question: " in out.getvalue()
              and "out (a stop word)" in out.getvalue(),
              f"IA-8: the words dropped from a question are printed, each with its reason ({res['dropped']})")
        check(res["matches"] == len(allrows) == 6 and len(res["results"]) == 1 and
              f"{res['matches']} item(s) hold a term" in out.getvalue(),
              f"check 5: what the bounds leave out is reachable: the matches are counted ({res['matches']}) and --all "
              f"writes every one ({len(allrows)} rows)")
        check("widened" not in res and not hasattr(S, "Pairs") and "widen" not in S.lookup.__code__.co_varnames,
              "IA-11: nothing widens a question's words (no widened terms, no pairing class, no option)")
    finally:
        shutil.rmtree(tmp)


@guarded
def test_index_built():
    db_path = S.paths()["db"]
    if not os.path.exists(db_path):
        check(False, "lookup: no lookup.sqlite (run sh_access.py build)")
        return
    db = sqlite3.connect(db_path)
    reg = S.registry()
    older = {r["folder"] for r in reg if S.older_folder(r["default"])}
    in_extract = 0
    for r in S.read_tsv(S.paths()["files"]):
        if r["folder"] in older:
            in_extract += int(r["items"])
    indexed = sum(db.execute("SELECT count(*) FROM items WHERE folder=?", (f,)).fetchone()[0] for f in older)
    placed = sum(db.execute("SELECT count(*) FROM folded WHERE file LIKE ?", (f + "/%",)).fetchone()[0] for f in older)
    routers = [f for f in older if "router" in f]
    r_ex = sum(int(r["items"]) for r in S.read_tsv(S.paths()["files"]) if r["folder"] in routers)
    r_ix = sum(db.execute("SELECT count(*) FROM items WHERE folder=?", (f,)).fetchone()[0] +
               db.execute("SELECT count(*) FROM folded WHERE file LIKE ?", (f + "/%",)).fetchone()[0] for f in routers)
    check(in_extract > 0 and indexed + placed == in_extract and r_ex == r_ix and indexed > 0,
          f"IA-3: every item of the {len(older)} superseded folders is in the index ({indexed}) or a listed place "
          f"({placed}), of {in_extract}; the {len(routers)} older router folders' {r_ex} items all reachable")
    marked = db.execute("SELECT count(*) FROM items WHERE deflt LIKE 'no:%'").fetchone()[0]
    check(marked == indexed, f"each indexed older-capture item carries its folder's default ({marked})")
    db.close()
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
                                             for _, q in p["quotes"]) and p["origin"]
            except Exception:
                ok = False
            bad += not ok
    check(bad == 0, f"every pointer the lookup gives resolves at its key, its quotes in its value, its origin stated "
                    f"({bad} failed)")


@guarded
def test_tree():
    """Every node of the manual trees resolves at its key (the menu entry it was read from), its title Shopify's; each
    menu is held apart, in its own order (IA-12)."""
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

    def page(at, menu):
        return json.dumps({"at": at, "menu": menu})

    def node(u, kids=None):
        d = {"title": u.split("/")[-1], "url": u, "hasChildren": bool(kids)}
        if kids is not None:
            d["children"] = kids
        return d
    m = "/en/manual"
    data = "\n".join([
        page("p1", [node(m + "/a", [node(m + "/a/1"), node(m + "/a/2")]), node(m + "/b")]),
        page("p2", [node("/en/partners/x"), node("/en/partners/y")]),
        page("p3", [node(m + "/a", [node(m + "/a/2"), node(m + "/a/3")]), node(m + "/b")]),
    ]).encode("utf-8") + b"\n"
    rows = S.manual_tree(S.COMMIT, "en", data=data, md=set())
    got = [(x[0], x[1], x[3]) for x in rows]
    want = [(m, 0, m + "/a"), (m, 1, m + "/a/1"), (m, 1, m + "/a/2"), (m, 1, m + "/a/3"), (m, 0, m + "/b"),
            ("/en/partners", 0, "/en/partners/x"), ("/en/partners", 0, "/en/partners/y")]
    check(got == want, "on a fixture, each menu is held apart in its own order, its pages' child lists merged in the "
                       f"order they state ({got == want})")
    for loc in ("en", "ar"):
        trows = S.read_tsv(S.paths()["tree"](loc))
        seq = [r["menu"] for r in trows]
        blocks = [x for i, x in enumerate(seq) if i == 0 or seq[i - 1] != x]
        menus = S.menus_of(S.show(S.COMMIT, f"{S.HELP}/routes-{loc}.jsonl"))
        tops_ok = len(blocks) == len(set(blocks)) == len(menus)
        for name, (lists, _) in menus.items():
            tops = [K.unesc(r["url"]) for r in trows if r["menu"] == name and r["depth"] == "0"]
            tops_ok = tops_ok and tops == S.merged(lists[None])
        order = {}
        for r in trows:
            order.setdefault((r["menu"], K.unesc(r["url"])), len(order))
        opposite = 0
        for name, (lists, _) in menus.items():
            for parent, seqs in lists.items():
                for q in seqs:
                    pos = [order.get((name, u)) for u in q]
                    opposite += sum(1 for a, b in zip(pos, pos[1:]) if a is None or b is None or a > b)
        check(tops_ok and opposite == 0,
              f"{loc}: the built tree holds its {len(menus)} menus apart, each top in its pages' order, and no page's "
              f"menu lists two entries in the order opposite to the tree's ({opposite} opposite)")


@guarded
def test_reading_guide():
    fp = os.path.join(S.ACCESS, "reading-guide.md")
    text = open(fp, encoding="utf-8").read()
    gone = ["finds and fences nothing", "beside it the older capture's key at the same place",
            "`value` is Shopify's bytes", "It widens a question's words", "README, \"Starting points\")"]
    check(not any(g in text for g in gone), "IA-9: the statements the inspection found contradicted are gone "
                                            f"({[g for g in gone if g in text]})")
    need = ["or the latest capture where none did", "admin-control", "webhook-topic-cli", "webhook-received-other",
            "Layout", "listed (no fetch run asked for the destination)", "origin"]
    check(all(x in text for x in need), f"IA-9: the guide's corrections are in ({[x for x in need if x not in text]} "
                                        f"missing)")
    parts = re.split(r"^## ", text, flags=re.M)[1:]
    counts = {int(p.split(".")[0]): len(("## " + p).split()) for p in parts}
    table = {int(a): int(b) for a, b in re.findall(r"^\| (\d) \| [^|]+ \| (\d+) \|$", text, flags=re.M)}
    check(table and table == counts, f"each part's word count in the guide's table is its own ({table} vs {counts})")


def main():
    for t in (test_coverage, test_newer, test_newer_identity, test_fidelity, test_build_twice, test_origin,
              test_index_fixture, test_index_built, test_tree, test_reading_guide):
        print(f"-- {t.__name__}")
        try:
            t()
        except Exception as e:      # an old shape of the code raises where the fix changed a function
            check(False, f"{t.__name__} raised {type(e).__name__}: {str(e)[:200]}")
    print(f"{len(FAILS)} failure(s)" if FAILS else "all sh_access tests pass")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())

"""Tests method/check_discovery.py on a made-up model, with the cases that must fail."""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_discovery as C

FAILED = []


def check(name, got, want):
    if got != want:
        FAILED.append(name)
        print(f"FAIL {name}: got {got!r}, want {want!r}")


def model(discovery_rows, parts=("CM-ORD-001",)):
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "merged")); os.makedirs(os.path.join(d, "domain", "select"))
    with open(os.path.join(d, "merged", "capabilities.tsv"), "w") as f:
        f.write("cap_id\tdomain\tarea\tcapability\n")
        for c, a in [("CM-ORD-001", "ORD"), ("CM-CNT-001", "CNT"), ("CM-CNT-002", "CNT"), ("CM-MKT-001", "MKT")]:
            f.write(f"{c}\tC\t{a}\tx\n")
    with open(os.path.join(d, "domain", "select", "ord-parts.tsv"), "w") as f:
        f.write("part\tcap_id\twhy\n" + "".join(f"ORD\t{c}\tx\n" for c in parts))
    with open(os.path.join(d, "discovery.tsv"), "w") as f:
        f.write("\t".join(C.COLUMNS) + "\n")
        for r in discovery_rows:
            f.write("\t".join(r) + "\n")
    return d


def row(i, covers, when="after GM", status="routed"):
    return [i, "a candidate", "the map", "shopify", "a module", when, status, "", covers]


def problems(d):
    out = C.check(d)
    return out if isinstance(out, list) else out[0]


def main():
    ok = model([row("SC-1", "CM-CNT-002", "before GM", "being read"), row("SC-2", "area:CNT;area:MKT")])
    check("every capability in a part or a row: pass", problems(ok), [])
    check("MUST FAIL: a capability in no part and no row",
          [p for p in problems(model([row("SC-1", "CM-CNT-002")])) if "in no part" in p][:1] != [], True)
    check("MUST FAIL: one capability covered by two rows",
          any("covers CM-CNT-002, which SC-1" in p for p in problems(model([row("SC-1", "CM-CNT-002"), row("SC-2", "CM-CNT-002;area:CNT;area:MKT")]))), True)
    check("MUST FAIL: an area covered by two rows",
          any("which SC-1 covers too" in p for p in problems(model([row("SC-1", "area:CNT;area:MKT"), row("SC-2", "area:CNT")]))), True)
    check("MUST FAIL: a capability the model doesn't hold",
          any("CM-XYZ-009" in p for p in problems(model([row("SC-1", "area:CNT;area:MKT;CM-XYZ-009")]))), True)
    check("MUST FAIL: a `when` outside its list",
          any("`when`" in p for p in problems(model([row("SC-1", "area:CNT;area:MKT", when="later")]))), True)
    check("MUST FAIL: a `status` outside its list",
          any("`status`" in p for p in problems(model([row("SC-1", "area:CNT;area:MKT", status="being read: today")]))), True)
    check("MUST FAIL: an id written twice",
          any("id written twice" in p for p in problems(model([row("SC-1", "area:CNT"), row("SC-1", "area:MKT")]))), True)
    print("all check_discovery tests pass" if not FAILED else f"{len(FAILED)} failure(s)")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())

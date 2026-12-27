"""Print GraphQL types in full from a schema an observed repository holds, with the citation a quote from them takes.

Usage: python3 -I method/schema_type.py STRUCTURE_DIR TYPE [TYPE ...]
       python3 -I method/schema_type.py STRUCTURE_DIR --search WORD [WORD ...]
  e.g. python3 -I method/schema_type.py /home/user/observed-sh/structures/shopify/admin-graphql-schema/2026-10 Market

A schema structure's items.jsonl keeps each description only up to its first line break, so a longer description
is cut short there. The full text is in the introspection answer its meta.json names, a record of a fetch archive
held in git. This prints each type from that record: its description, then each field, input field or enum value
with its type and description. --search lists the types whose name or description holds any WORD.

A quote from it is cited with the source and locator printed at the top, which method/quote_check.py reads. A
field's or value's name is printed with its description below it, as the schema holds them one after the other, so
"<name> <description>" can be quoted. Lines in square brackets are this tool's own, never the schema's words.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from warc_text import read_record


def type_name(t):
    if not t:
        return ""
    if t.get("kind") == "NON_NULL":
        return type_name(t.get("ofType")) + "!"
    if t.get("kind") == "LIST":
        return "[" + type_name(t.get("ofType")) + "]"
    return t.get("name") or ""


def archive_path(root, rel):
    """The fetch archive at rel: in the repository's tree where it is held there; for observed-sh, whose archives left
    its git history for its release raw-1 on 2026-11-09, in the folder method/observed_archive.py fills, and only if its
    sha256 is the one observed-sh's index/SHA256SUMS states."""
    path = os.path.join(root, rel)
    if os.path.isfile(path):
        return path
    import hashlib, observed_archive
    if os.path.realpath(root) != os.path.realpath(observed_archive.OBS):
        sys.exit(f"no file {path}")
    held = os.path.join(observed_archive.ARCHIVE, rel)
    if not os.path.isfile(held):
        return None          # not held here: load() reads the folder's own items.jsonl instead
    if hashlib.sha256(open(held, "rb").read()).hexdigest() != observed_archive.sums().get(rel):
        sys.exit(f"{held}'s sha256 is not the one observed-sh's index/SHA256SUMS states for {rel}")
    return held


def load(structure):
    meta = json.load(open(os.path.join(structure, "meta.json"), encoding="utf-8"))["source"]
    root = subprocess.run(["git", "-C", structure, "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                          check=True).stdout.strip()
    commit = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True,
                            check=True).stdout.strip()
    cdx = os.path.join(root, os.path.dirname(meta["warc"]), "fetch.cdx")
    offset = None
    for line in open(cdx, encoding="utf-8"):      # CDX a b a m s k r M V g u: V, the ninth, is the offset
        f = line.split()
        if len(f) == 11 and f[10] == meta["record_id"]:
            offset = int(f[8])
    if offset is None:
        sys.exit(f"no record {meta['record_id']} in {cdx}")
    held = archive_path(root, meta["warc"])
    if held is None:
        return load_items(structure, root, commit)
    warc, status, headers, body = read_record(held, offset)
    data = json.loads(body.decode("utf-8"))
    types = (data.get("data") or data)["__schema"]["types"]
    return f"{os.path.basename(root)}@{commit}:{meta['warc']}", offset, {t["name"]: t for t in types}


def load_items(structure, root, commit):
    """The folder's own items.jsonl, where its fetch archive is not held here (observed-sh's default 2026-10 capture,
    say): every type, with each description up to its first line break, as the view keeps it. Each type is cited by
    its row's `at` (domain_keys' key form), and the output says the descriptions are cut."""
    rel = os.path.relpath(os.path.join(structure, "items.jsonl"), root)
    types = {}
    for line in open(os.path.join(structure, "items.jsonl"), encoding="utf-8"):
        if line.strip():
            row = json.loads(line)
            types[row["name"]] = row
    note = ("its row's `at` (shown with each type) [the fetch archive is not held here, so this is the folder's "
            "items.jsonl: each description up to its first line break]")
    return f"{os.path.basename(root)}@{commit}:{rel}", note, types


def show(t):
    print(f"## {t['name']} [{t['kind']}]" + (f" [at {t['at']}]" if t.get("at") else ""))
    print(t.get("description") or "[no description]")
    for key in ("fields", "inputFields", "enumValues"):
        for f in t.get(key) or []:
            print(f["name"])                            # the name, then its description, as the schema holds them
            if f.get("description"):
                print("    " + f["description"].replace("\n", "\n    "))
            ty = type_name(f.get("type"))
            if ty or f.get("isDeprecated"):
                print("    [" + "; ".join(x for x in (f"type {ty}" if ty else "",
                                                     f"deprecated: {f.get('deprecationReason')}" if f.get("isDeprecated") else "") if x) + "]")
    print()


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    source, offset, types = load(argv[0])
    print(f"source: {source}\nlocator: {offset}" + (" (type <name>)" if isinstance(offset, int) else "") + "\n")
    if argv[1] == "--search":
        words = [w.lower() for w in argv[2:]]
        for name, t in sorted(types.items()):
            text = (name + " " + (t.get("description") or "")).lower()
            if any(w in text for w in words):
                print(f"{name} ({t['kind']}): {(t.get('description') or '').splitlines()[0][:160] if t.get('description') else ''}")
        return
    for name in argv[1:]:
        if name not in types:
            print(f"## {name}: not a type of this schema\n")
            continue
        show(types[name])


if __name__ == "__main__":
    main(sys.argv[1:])

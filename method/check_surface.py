"""Search the working files for the framings of the work that is now history (PLAN.md, risk 14).

Usage: python3 -I method/check_surface.py

The work done between G1 and the reset of 25 October 2026 is outside the working files, at the commit HISTORY.md
names. This check searches every working file except evidence/ (raw captures) for the terms that work used, and
fails where one appears outside the places allowed to name it:
- HISTORY.md and reports/, which name history by design, and this script, which names the terms;
- founder-messages/, the founder's messages saved verbatim, which are bases and may name anything;
- a link pinned to a commit, which is a deliberate way into history (it is removed before the search);
- an evidence run's id, such as 20261019T003516Z-proposals-Q6-zid: the runs that work captured are evidence like any
  other (CLAUDE.md), so naming one names evidence, not a framing (it is removed before the search);
- the platforms' own words, captured before G1 (PLATFORM_DATA below);
- the pairs in ALLOWED below, each with its reason. A path ending in "/" allows the term in every file under it.

Prints each hit outside those places, and each allowance in ALLOWED that no longer matches anything, and exits 1 if
there is either: an unused allowance would let the term back in unnoticed.
"""
import re, subprocess, sys

TERMS = {
    "the re-frame": r"\bre-?fram",
    "the method of 24 October": r"METHOD\.md|\b[Aa]mendments? [1-4]\b|\b[Aa]mendment 4[a-f]\b",
    "the obligation model": r"\bobligation model\b|(?<![\w-])model/",
    "the payment seam": r"\bseam\b",
    "the re-frame's folder": r"studies/proposals|\bproposals folder\b",
    "the decision records": r"\bD-00\d\b|\bdecisions/",
    "the glossary": r"\bglossary\b|12-glossary",
    "the areas list": r"\b34 areas\b|\bareas list\b|(?<![\w-])areas\.tsv",
    "the Yemen setup options": r"yemen-setup-options|\bsetup options\b",
    "the milestone reports": r"(?<![\w-])M[0-8]\b",
    "the re-frame's questions": r"\bQ[4-8]\b|drafts?/Q\d",
    "the risk register": r"risks\.tsv",
    "the Knowledge Map": r"Knowledge Map|km-questions|(?<![\w./-])register/",
    "scripts now in history": r"slice_coverage|decision_status|km_select|record_ids|yemen_digest|copy_statements|inventory_quotes|r5_cards|check_r5",
}
# Terms matched whatever their case; the rest are matched as written ("Knowledge Map", not this repository's name).
CASE_FREE = {"the re-frame", "the payment seam", "the glossary", "the Yemen setup options", "the obligation model"}
NAMES_HISTORY = re.compile(r"^(HISTORY\.md|reports/|founder-messages/|method/check_surface\.py$)")
# The platforms' own words, captured and quoted before G1 and unchanged since (Q1's map: its platform folders, quote
# checks and side-by-side map; and the pilot's records per platform): their terms ("glossary", "amendment 1", "M1") are
# the platforms', not the history's. The rest of Q1's folder, written by the coordinator, is searched.
PLATFORM_DATA = re.compile(r"^studies/(concern-map/(platforms|checks|map)/|subjects/S-01/(shopify|salla|zid|woocommerce|bigcommerce)/)")
# (file, term): why it may appear there
ALLOWED = {
    ("PLAN.md", "the re-frame"): "G1's three choices, and the reset's own record (Stage 2's note, section 5, section 11)",
    ("PLAN.md", "the areas list"): "Stage 5's cross-check, which names the list by a pinned link",
    ("PLAN.md", "the Knowledge Map"): "the class's model's seed and the kinds (Stage 4A, section 6), and Q3's rows, agreed at G0",
    ("founder-decisions.tsv", "the re-frame"): "the reset decision names what it ends",
    ("studies/subjects/S-01/method-report.md", "the re-frame"): "G1's three choices, as the pilot put them",
    ("questions/Q3-placing-rows.md", "the Knowledge Map"): "Q3's rows, agreed at G0",
    ("founder-decisions.tsv", "the Knowledge Map"): "the G0 decision on Q3's rows",
    ("questions/Q1-concern-map.md", "the obligation model"): "Q1's list of paths not to open",
    ("questions/Q1-concern-map.md", "the Yemen setup options"): "Q1's list of paths not to open",
    ("questions/Q1-concern-map.md", "the Knowledge Map"): "Q1's list of paths not to open",
    ("questions/Q2-yemen-stress-test.md", "the obligation model"): "Q2's list of paths not to read",
    ("questions/Q2-yemen-stress-test.md", "the Yemen setup options"): "Q2's list of paths not to read",
    ("questions/Q2-yemen-stress-test.md", "the Knowledge Map"): "Q2's list of paths not to read",
    ("studies/subjects/S-01/briefs/A-one-platform.md", "the obligation model"): "the brief's list of paths its agents must not read",
    ("studies/subjects/S-01/briefs/A-one-platform.md", "the Yemen setup options"): "the brief's list of paths its agents must not read",
    ("studies/subjects/S-01/briefs/A-one-platform.md", "the Knowledge Map"): "the brief's list of paths its agents must not read",
    ("studies/yemen-cases/brief.md", "the obligation model"): "Stage 1's list of paths its agents must not read",
    ("studies/yemen-cases/brief.md", "the Yemen setup options"): "Stage 1's list of paths its agents must not read",
    ("studies/yemen-cases/brief.md", "the Knowledge Map"): "Stage 1's list of paths its agents must not read",
    ("studies/subjects/S-01/briefs/E-rows.md", "the Knowledge Map"): "Q3's brief, reading the rows at the commit PLAN.md links",
    ("studies/class-model/", "the Knowledge Map"): "the class's model's seed, the Knowledge Map's index (PLAN.md, Stage 4A)",
    ("studies/class-model/inspection-A.md", "the areas list"): "the first brief's proposed merged file, studies/class-model/areas.tsv, not the history's list",
    ("architecture/", "the Knowledge Map"): "the founder's decisions of 30 October: the architecture plan's sources graded by its source types, and its page rebuilt from the model at GM",
    ("method/km_page.py", "the Knowledge Map"): "the script that rebuilds the Knowledge Map's page from the model at GM (the founder, 30 October)",
    ("method/km_page_template.html", "the Knowledge Map"): "the template of the Knowledge Map's page, rebuilt from the model at GM (the founder, 30 October)",
    ("method/README.md", "the Knowledge Map"): "the row for the script that rebuilds the Knowledge Map's page (the founder, 30 October)",
    ("method/q3.py", "the Knowledge Map"): "Q3's rows, read at the commit PLAN.md links (section 6, Q3's rows), for their id, question and needed_by",
    ("studies/class-model/review-framework.md", "the glossary"): "the review's list of the established documents the framework produces, arc42's Glossary among them, not the history's glossary",
    ("studies/class-model/framework.md", "the glossary"): "arc42's section 12, Glossary, which the framework maps to its language viewpoint, not the history's glossary",
    ("studies/class-model/standards-catalog.md", "the glossary"): "arc42's section 12, Glossary, and the standards' own glossaries, quoted from their public texts, not the history's glossary",
    ("studies/class-model/standards-catalog.md", "the milestone reports"): "the catalog's citation tags for MADR's template ([M], [M4], [Md]), not the history's milestone reports",
    ("studies/class-model/inspection-Q3R.md", "the glossary"): "the Knowledge Map's own definition of needed_by's spine, quoted from its page at e4d5cee",
    ("studies/class-model/inspection-Q3R.md", "the obligation model"): "a line of q3.py quoted (ROOT = MODEL/../..), not the history's model",
    ("studies/class-model/inspection-DR3.md", "the milestone reports"): "the inspection's own mutant ids, M1 to M8, not the history's milestone reports",
    ("studies/class-model/inspection-P.md", "the milestone reports"): "the inspection's own finding ids, M1 to M8, not the history's milestone reports",
    ("studies/class-model/points/", "the milestone reports"): "S-02's register rows M1 to M9, which the points' files name, not the history's milestone reports",
    ("studies/class-model/q3/", "the milestone reports"): "S-02's register rows M1 to M9, which Q3's check names, not the history's milestone reports",
    ("studies/class-model/q3/", "the glossary"): "the Knowledge Map's own question LNG-01, which asks for a glossary, placed by Q3's check, not the history's glossary",
    ("studies/class-model/held/", "the milestone reports"): "a carrier's name in Shopify's list of tracking carriers (\"M3 Logistics\"), held as the held pass's entry, not the history's milestone reports",
    ("studies/class-model/held-vs-read.tsv", "the glossary"): "the address of Salla's community glossary page, counted among the pages held, not the history's glossary",
    ("STATE.md", "the Knowledge Map"): "the founder's decisions of 30 October: the architecture plan's sources graded by its source types, and its page rebuilt from the model at GM",
    ("STATE-history.md", "the Knowledge Map"): "STATE.md's history to 16 December, moved unchanged on 26 December (configuration management)",
    ("decisions-in-force.tsv", "the Knowledge Map"): "the status accounting of the founder's row of 30 October on source types and the page at GM",
    ("studies/class-model/inspection-R.md", "the obligation model"): "the inspection's name for its test model directory, `model/`, in the inspector's scratchpad",
    ("studies/class-model/inspection-B.md", "the obligation model"): "the re-inspection's name for its test model directory, `model/`, in the inspector's scratchpad",
    ("studies/subjects/S-02/notes-register.md", "the re-frame"): "the register's note that decisions.md was recast under the founder's intent of 29 October",
    ("studies/subjects/S-02/notes-register.md", "the milestone reports"): "the register's short names for its moved rows, S02-M1 to S02-M8",
    ("studies/subjects/S-02/shopify/notes.md", "the milestone reports"): "the Shopify part's names for its two searches, M1 and M2",
    ("studies/subjects/S-02/shopify/statements.tsv", "the milestone reports"): "the Shopify part's names for its two searches, M1 and M2, and Shopify's own store list (\"M8 My Store 8\"), quoted",
    ("studies/subjects/S-02/shopify/citations.tsv", "the milestone reports"): "Shopify's own store list (\"M8 My Store 8\"), quoted",
    ("studies/subjects/S-02/slices/RD1/statements.tsv", "the milestone reports"): "Shopify's own store list (\"M8 My Store 8\"), quoted",
    ("studies/subjects/S-02/zid/notes.md", "the re-frame's questions"): "the Zid part's short name for a held run, 20261019T052111Z-proposals-Q8-zid",
    ("studies/class-model/held/salla/", "the re-frame's questions"): "the held pass's part SA-30's own finding ids, Q4 to Q7, not the history's questions",
    ("studies/class-model/parts/", "the re-frame's questions"): "SA-30's own finding ids, Q4 to Q7 (\"SA-30's Q5\"), cited in the parts' evidence, not the history's questions",
    ("studies/class-model/merged/", "the re-frame's questions"): "SA-30's own finding ids, Q4 to Q7 (\"SA-30's Q5\"), carried by the merge, not the history's questions",
    ("studies/class-model/parts/", "the milestone reports"): "SA-42's own finding ids, M3 to M7 (\"SA-42's M6\"), and a carrier in Shopify's tracking list (\"M3 Logistics\"), cited in the parts, not the history's milestone reports",
    ("studies/class-model/merged/", "the milestone reports"): "SA-42's own finding ids, M3 to M7, and Shopify's carrier \"M3 Logistics\", carried by the merge, not the history's milestone reports",
    ("method/held_router_gates.py", "the milestone reports"): "its docstring cites SA-42's own finding id M6, not the history's milestone reports",
    ("studies/class-model/inspection-DRB.md", "the re-frame's questions"): "the money brief's own question numbers, Q1 to Q5, as its inspection names them, not the history's questions",
    ("studies/class-model/inspection-DRC.md", "the re-frame's questions"): "the run sheets' own question numbers (Q1 to Q6), as their inspection names them, not the history's questions",
    ("studies/class-model/inspection-DRE.md", "the re-frame's questions"): "the three new run sheets' own question numbers (Q1 to Q4), as their inspection names them, not the history's questions",
    ("studies/class-model/domain/review/", "the re-frame's questions"): "the run sheets' own question numbers (Q1 to Q8), as the domain's reviews and corrections name them, not the history's questions",
    ("studies/class-model/domain/extract/shopify.tsv", "the milestone reports"): "Shopify's own words in its schema and its carrier list (\"M3 Logistics\"), extracted by script",
    ("studies/class-model/access/", "the glossary"): "Shopify's own file names and help-center titles (\"Shopify Capital glossary of terms\"), listed by method/sh_access.py, not the history's glossary",
    ("studies/class-model/inspection-DRD.md", "the re-frame's questions"): "the run sheets' own question numbers (Q1 to Q7), as their inspection names them, not the history's questions",
    ("studies/class-model/parts/", "the payment seam"): "Shopify's own Editions text, quoted (\"Give customers a seam…\"), not the history's payment seam",
    ("studies/class-model/merged/", "the payment seam"): "Shopify's own Editions text, quoted, carried by the merge, not the history's payment seam",
}
PINNED = re.compile(r"https://github\.com/Hamza-ye/[\w.-]+/(?:blob|tree)/[0-9a-f]{40}/[^\s)\]>|]*")
RUN_ID = re.compile(r"\b\d{8}T\d{6}Z-[\w.-]+")


def allowance(f, term):
    """The ALLOWED key that lets term appear in file f, or None."""
    for key in ALLOWED:
        path, t = key
        if t == term and (f == path or (path.endswith("/") and f.startswith(path))):
            return key
    return None


def files():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                         capture_output=True, text=True, check=True).stdout.split("\n")
    return [f for f in out if f and not f.startswith("evidence/") and not f.startswith('"evidence/')]


def main():
    hits, allowed_seen = [], set()
    for f in files():
        if NAMES_HISTORY.match(f) or PLATFORM_DATA.match(f):
            continue
        try:
            text = open(f, encoding="utf-8").read()
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
            continue
        for n, line in enumerate(text.split("\n"), 1):
            line = RUN_ID.sub("<run>", PINNED.sub("<pinned link>", line))
            for term, pattern in TERMS.items():
                if re.search(pattern, line, re.I if term in CASE_FREE else 0):
                    key = allowance(f, term)
                    if key:
                        allowed_seen.add(key)
                        continue
                    hits.append((f, n, term, line.strip()[:160]))
    for f, n, term, line in hits:
        print(f"{f}:{n}: {term}: {line}")
    unused = sorted(set(ALLOWED) - allowed_seen)
    print(f"\n{len(hits)} hit(s) outside the allowed places; {len(allowed_seen)} allowed pair(s) seen:")
    for f, term in sorted(allowed_seen):
        print(f"  {f}: {term} ({ALLOWED[(f, term)]})")
    for f, term in unused:
        print(f"unused allowance: {f}: {term}")
    return 1 if hits or unused else 0


if __name__ == "__main__":
    sys.exit(main())

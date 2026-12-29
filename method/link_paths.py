"""Make every file, folder, commit and pull request a Markdown file names a link that opens on GitHub (PLAN.md,
section 9; the founder, 28 December 2026).

Usage: python3 -I method/link_paths.py                  the check: exits 1 where a file's name is still plain text, or
                                                        a relative link leads nowhere
       python3 -I method/link_paths.py --write [FILE …]  writes the links (every working Markdown file, or these)
       python3 -I method/link_paths.py --text FILE       prints FILE, a pull request's or an issue's text, with its
                                                        links as full addresses at this branch's last commit
       python3 -I method/link_paths.py --unfound         lists what looks like a file's name and leads to no file

A name is linked only where git holds what it names. What was measured on 28 December, by a reader who wrote none of
it: of the links from a short name one file has, 1 in 130 was wrong; into the evidence repositories, 5 in 130.
- a file of this repository: by its path from the document's folder, a folder above it, or the root; else by the one
  file whose path ends so. A short name several files have is linked only to the one in the document's own study;
  elsewhere it stays text, and its writer gives the path. The link is relative, so it opens the version beside the document;
- with a line (`PLAN.md L23`, `x.py:9`): the file as the sentence's writer read it, since lines move: the commit the
  text names, else the one that wrote the sentence, or the one before it where that commit changed those lines too;
- with a section ("`PLAN.md`, section 9"): that heading;
- a file that left the working tree: its last version, at its commit;
- a file, a run or a folder of an evidence repository: at the commit the text gives, else at the clone's own. Where two
  of them hold that path, the one the sentence names, else the one its section last named, else the only one the
  document names;
- a file of the WooCommerce release: the copy held in evidence/, else WooCommerce's public repository at its tag, whose
  files are the release's own (28 December 2026: each file cited then, compared byte for byte);
- a bare name such as `meta.json`, after a folder in the same paragraph: that folder's, where it holds one;
- a web address written without https://: that address;
- a command: the script it runs. A commit: its page. "PR #N": its page.
Left as they are: code blocks, text already in a link, evidence/ and the working copies of platforms' pages (raw
captures), and founder-messages/ (verbatim).
Without the evidence repositories, or in a clone without history, the check covers what it can see.
"""
import bisect, collections, os, re, subprocess, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER, OWN = "https://github.com/Hamza-ye/", "sharrwah-knowledge-map"
WOO, RELEASE = "https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/", "/home/user/woocommerce-release/11.2.1/woocommerce/"
SH, SA, OPC = "observed-sh", "observed-sa", "other-product-class"
EVIDENCE = [SH, SA, OPC]
# Folders whose names a citation leaves out, in the order tried.
INSIDE = {SH: ["structures/shopify", "structures", "docs", "index", "derived",
               *(f"structures/shopify/help-center/help.shopify.com@en-ar/md/{d}" for d in ("en/manual", "en"))], SA: ["structures/salla", "structures", "docs", "index", "derived"],
          OPC: [f"{p}{d}" for p in ("zid", "bigcommerce", "woocommerce") for d in ("", "/structures")]}
SKIP = re.compile(r"evidence/|founder-messages/|.*/working-copies/")
EXT = r"(?:md|tsv|csv|jsonl|json|py|sh|yml|yaml|html|txt|sqlite|php|js|mjs|ts|tsx|pdf|png|zip|sha256|har|graphql|xml)"
LINES = r"(?:(?:[: ]|#)L?(\d+)(?:-L?(\d+))?)?"
# What a code span may be: a repository's key, or a path with an optional line, then anything a citation adds.
KEY = re.compile(r"(observed-sh|observed-sa|other-product-class|opc|sharrwah-knowledge-map)(?:@([0-9a-f]{7,40}))?:([^\s<>]+)(.*)$", re.S)
REPO_AT = re.compile(r"(observed-sh|observed-sa|other-product-class|sharrwah-knowledge-map)@([0-9a-f]{7,40})$")
PATH = re.compile(r"((?:…/|\.{1,3}/|/)?[\w.@+,=%~-]+(?:/[\w.@+,=%~-]+)*/?)" + LINES + r"((?: sha256:\w+| /\S+)*)$")
RUN = re.compile(r"\d{8}T\d{6}Z-[\w.-]+")
BARE = re.compile(r"(?<![\w/.@:…-])((?:[\w.-]+/)*[\w-][\w.-]*\.(?:md|tsv|csv|jsonl|json|py|sh|yml))\b(?![/\w@-])((?: L\d+(?:-L?\d+)?)?)")
PULL = re.compile(r"\b(?:PR|[Pp]ull request) #(\d+)")
WEB = re.compile(r"(?:[a-z0-9-]+\.)+(?:com|sa|dev|io|net|org|ye|co|ai|app)(?:/[^\s<>{}…()|]*)$")
SHA = re.compile(r"[0-9a-f]{7,40}$")
COMMAND = re.compile(r"(?:python3|sh|bash)\s")
ROOT_DOCS = re.compile(r"(?:README|CLAUDE|AGENTS|PLAN|LOG|GAPS|READING|OPERATING)\.md$")
TARGET = re.compile(r"\]\((?:[^()\s]|\([^()\s]*\))*\)")
# A name both this repository and an evidence one hold (`README.md`) is the other's only as "observed-sh's `README.md`".
OWNED = re.compile(r"(observed-sh|observed-sa|other-product-class)(?: repository)?'s [^.;()|\n]{0,60}$")
EACH = re.compile(r"\b(?:[Tt]heir|[Ee]ach [\w -]{1,40}['’]s|(?:two|three|four|five) \w+['’])(?: own)? [\[`(]*$|\b[Tt]heir(?: own)? [^;|]{0,40}(?:,| and| or) [\[`]*$")
MENTION = re.compile(r"observed-sh|observed-sa|other-product-class|sharrwah-knowledge-map|this repository")
# Text no name is linked in: code blocks, link definitions, links, addresses, HTML tags and comments.
CLOSED = re.compile(r"(?P<fence>^[ >]*(?P<f>```+|~~~+).*?(?:^[ >]*(?P=f)[ \t]*$|\Z))|(?P<def>^\[[^\]\n]+\]:.*$)|(?P<com><!--.*?-->)"
                    r"|(?P<link>\[(?:[^\[\]`]|`[^`]{1,400}`|\[(?:[^\[\]`]|`[^`]{1,400}`)*\])*\](?:\((?:[^()\s]|\([^()\s]*\))*(?:\s\"[^\"]*\")?\)|\[[^\]\n]*\]))"
                    r"|(?P<url><?https?://[^\s)>\]|`]+>?)|(?P<code>(?P<t>`+)(?!`)(?P<body>.+?)(?<!`)(?P=t)(?!`))", re.M | re.S)
RELATIVE = re.compile(r"\]\(([^()\s]+)\)|^\[[^\]\n]+\]:\s*(\S+)", re.M)


# Files that left an evidence repository, at the last commit that held each.
GONE = {"structures/REGISTER.tsv": (SH, "24fd48bfad858247562939af27174bed1388a7f9")}


# Anchors inside a platform's own words, quoted in a document.
# Names that mean no file held here, though one has the name: a file each of several folders has, one not made yet, or
# one that stood only in a scratch copy (read one by one, 28 December).
_BRIEFS = "studies/class-model/briefs/"
NOT_HERE = {("PLAN.md", "CLAUDE.md"), ("studies/class-model/inspection-H.md", "README.md"), ("studies/class-model/inspection-Q3M.md", "README.md"),
            ("studies/class-model/briefs/DR-run-others-not-held.md", "README.md"),
            ("studies/concern-map/matching-notes.md", "work"),  ("studies/class-model/inspection-H.md", "docs/READING.md"),
            *(("studies/class-model/held/salla/notes-SA-19.md", n) for n in ("source.html", "merchant@ar", "merchant@en", "items.jsonl", "meta.json")),
            *(("studies/class-model/inspection-H.md", n) for n in ("structures/README.md", "docs/GAPS.md", "structures/REGISTER.tsv", "index/ledger", "derived")),
            ("studies/class-model/inspection-Q3M.md", "GAPS.md"), ("studies/class-model/pilot-run.md", "work"), ("studies/class-model/inspection-S2.md", "GAPS.md"), ("studies/class-model/inspection-S2.md", "s2-captures.tsv"),
            *((_BRIEFS + d, "rows.tsv") for d in ("DR-needs-design.md", "PL-pilot-tasks.md", "PL-pilot.md")),
            *((d, "rows.tsv") for d in ("studies/class-model/pilot-run.md",)),
            *((d, "review") for d in (_BRIEFS + "PL-pilot-tasks.md", _BRIEFS + "DR-needs-design.md", "studies/class-model/pilot-run.md"))}
# The last commit before the reset of 25 October, which holds every file the reset removed (HISTORY.md).
RESET = "4923e1c96a0296abdaf3f5bdbd8c155e09acfebf"
QUOTED = {("studies/concern-map/map/side-by-side.md", "#request-app-refund")}


def git(repo, *args, data=None):
    folder = ROOT if repo == OWN else os.path.join("/home/user", repo)
    r = subprocess.run(["git", "-C", folder, *args], input=data, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


class Repos:
    """What git holds: this repository's files now and before, and any object of the evidence repositories, asked once."""
    def __init__(self):
        self.files = [f for f in git(OWN, "ls-files").split("\n") if f]
        self.held = set(self.files)
        self.folders = {"/".join(p[:i]) for p in (f.split("/") for f in self.files) for i in range(1, len(p))}
        self.all = self.held | self.folders
        self.ends = collections.defaultdict(list)
        for f in self.all:
            self.ends[f.rsplit("/", 1)[-1]].append(f)
        self.gone, self.gone_ends, commit = {}, collections.defaultdict(list), None
        # Each path's last deletion: the version to show is the one before it.
        for line in git(OWN, "log", "--diff-filter=D", "--no-renames", "--name-only", "--format=%x00%P").split("\n"):
            if line.startswith("\0"):
                commit = line[1:].split(" ")[0]
            elif line and line not in self.held and line not in self.gone and commit:
                self.gone[line] = commit
                self.gone_ends[line.rsplit("/", 1)[-1]].append(line)
        self.head = {r: git(r, "rev-parse", "HEAD").strip() for r in [OWN] + EVIDENCE if r == OWN or os.path.isdir(f"/home/user/{r}/.git")}
        self.waits, self.seen, self.asked = False, {}, collections.defaultdict(set)

    def ask(self, repo, name):
        """The object's kind and full id, or None. While names are gathered, an unknown one waits for `answer`."""
        if repo not in self.head or "\n" in name or re.search(r"(^|[:/])\.{0,2}(/|$)", name.rstrip("/")):
            return None   # git stops at a path with "..", and an empty step names nothing
        if (repo, name) not in self.seen:
            self.asked[repo].add(name)
            self.waits = True
        return self.seen.get((repo, name))

    def answer(self):
        """Asks git for every name waiting; True if there was one."""
        some = False
        for repo, names in self.asked.items():
            if not names:
                continue
            names, some = sorted(names), True
            out = git(repo, "cat-file", "--batch-check=%(objecttype) %(objectname)", data="\n".join(names) + "\n").split("\n")
            if len(out) != len(names) + 1:
                sys.exit(f"link_paths: git answered {len(out) - 1} of {len(names)} names of {repo}")
            for n, line in zip(names, out):
                p = line.rsplit(" ", 1)
                kind = p[0] if len(p) == 2 and p[0] in ("blob", "tree", "commit") else None
                self.seen[repo, n] = (kind, p[1]) if kind else None
        self.asked.clear()
        return some


def slug(title):
    title = re.sub(r"\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])", r"\1", title)
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


class Linker:
    def __init__(self, repos, full=None, writing=False):
        self.doc, self.sentence, self.shas, self.named = "", "", [], ""
        self.r, self.full, self.writing, self.heads, self.blames = repos, full, writing, {}, {}

    # ---- addresses
    def at(self, repo, commit, path, first="", last="", kind="blob"):
        lines = f"#L{first}" + (f"-L{last}" if last else "") if first and kind == "blob" else ""
        plain = "?plain=1" if lines and path.endswith((".md", ".tsv", ".csv")) else ""
        return f"{OWNER}{repo}/{kind}/{commit}/{quote(path.strip('/'), safe='/@,=+~')}{plain}{lines}"

    def headings(self, path):
        if path not in self.heads:
            names, count = {}, collections.Counter()
            text = open(os.path.join(ROOT, path), encoding="utf-8", errors="replace").read() if path in self.r.held and os.path.exists(os.path.join(ROOT, path)) else ""
            text = re.sub(r"(?ms)^[ ]*(```+|~~~+).*?^[ ]*\1[ \t]*$", "", text)
            for m in re.finditer(r"(?m)^#{1,6}[ \t]+(.+?)[ \t]*#*$", text):
                s = slug(m[1])
                names[s + (f"-{count[s]}" if count[s] else "")] = m[1]
                count[s] += 1
            self.heads[path] = names
        return self.heads[path]

    def section(self, path, number):
        found = [s for s, t in self.headings(path).items() if re.match(re.escape(number) + r"(?:\.(?!\d)|[ :]|$)", t)]
        return "#" + found[0] if len(found) == 1 else ""

    def written_at(self, doc, line):
        """The commit that wrote the document's line: its line numbers were read there."""
        if doc not in self.blames:
            self.blames[doc] = [l.split(" ")[0].lstrip("^") for l in git(OWN, "blame", "-s", "-l", "HEAD", "--", doc).split("\n")] if doc else []
        b = self.blames[doc]
        return b[line - 1] if 0 < line <= len(b) else self.r.head[OWN]

    def read_at(self, doc, line, path, first, last=""):
        """The version of a file whose lines the document cites. A commit can hold a document and the changes it asked
        for: then the lines were read either in it or before it. It is the version whose cited lines share more words
        with the citing line, the earlier one where they tie."""
        commit = self.written_at(doc, line)
        before = git(OWN, "rev-parse", "-q", "--verify", f"{commit}^").strip()
        now, then = (git(OWN, "show", f"{c}:{path}").split("\n") if c else [""] for c in (commit, before))
        a, b = int(first) - 1, int(last or first)
        if now[a:b] == then[a:b] or then == [""]:
            return commit
        said = git(OWN, "show", f"HEAD:{doc}").split("\n")[line - 1:line]
        words = lambda ls: set(re.findall(r"\w{4,}", " ".join(ls).lower()))
        return commit if now != [""] and len(words(now[a:b]) & words(said)) > len(words(then[a:b]) & words(said)) else before

    def own(self, doc, path, first="", last="", number="", line=0):
        if self.named and git(OWN, "cat-file", "-t", f"{self.named}:{path}"):   # "`X.md` at `657cd861`"
            return self.at(OWN, git(OWN, "rev-parse", self.named).strip(), path, first, last)
        if first and path in self.r.held:
            commit = self.full or (self.read_at(doc, line, path, first, last) if self.writing else self.r.head[OWN])
            if self.writing and not git(OWN, "cat-file", "-t", f"{commit}:{path}"):
                commit = self.r.head[OWN]
            return self.at(OWN, commit, path, first, last)
        anchor = self.section(path, number) if number else ""
        if self.full:
            return self.at(OWN, self.full, path, kind="blob" if path in self.r.held else "tree") + anchor
        up = os.path.relpath(path, os.path.dirname(doc) or ".")
        return quote(up, safe="/@,=+~") + anchor

    # ---- names
    def find_own(self, doc, name):
        """A path of this repository now, or None; a name that could be two files is None."""
        folder, everything = name.endswith("/"), self.r.all if "/" in name else self.r.held
        name = name.rstrip("/")
        here = os.path.dirname(doc)
        while True:
            p = os.path.normpath(os.path.join(here, name))
            if p in everything and (not folder or p in self.r.folders):
                return p
            if not here:
                break
            here = os.path.dirname(here)
        ends = [p for p in self.r.ends.get(name.rsplit("/", 1)[-1], []) if p.endswith("/" + name) and p in everything
                and not p.startswith("evidence/") and (not folder or p in self.r.folders)]
        if len(ends) > 1:   # only the one in the document's own study: elsewhere the nearest was wrong in 128 links of 233
            near = lambda p: len(os.path.commonprefix([p.split("/"), doc.split("/")]))
            best = max(near(p) for p in ends)
            ends = [p for p in ends if near(p) == best] if best > 2 else []
        return ends[0] if len(ends) == 1 else None

    def find_gone(self, name):
        name = name.rstrip("/")
        if name in self.r.gone:
            return name
        last = name.rsplit("/", 1)[-1]
        if any(p.endswith("/" + name) and not p.startswith("evidence/") for p in self.r.ends.get(last, [])):
            return None   # a file has the name now, so it may be meant
        # Nor one a short name never meant: what the reset removed (CLAUDE.md: history, reached by a full link only), and
        # one platform's copy of a file each has.
        ends = [p for p in self.r.gone_ends.get(last, []) if p.endswith("/" + name) and self.r.gone[p] != RESET
                and not re.match(r"studies/class-model/held/(?:shopify|salla|zid|bigcommerce|woocommerce)/", p)]
        return ends[0] if len(ends) == 1 else None

    def find_evidence(self, name, repos, first="", last="", commit=None, last_path=None):
        """The address of a path of an evidence repository; None where none, or two, hold it."""
        found = []
        for repo in repos:
            c = commit or next((s for s in reversed(self.shas) if self.r.ask(repo, s + "^{commit}")), None) or self.r.head.get(repo)
            tries = [name.strip("/")] + [f"{d}/{name.strip('/')}" for d in INSIDE.get(repo, [])]
            if RUN.match(name):
                tries = [f"{d}{name}" for d in (["raw/runs/"] if repo != OPC else [f"{p}/raw/runs/" for p in ("zid", "bigcommerce", "woocommerce")])]
            got = [(repo, c, t, g[0]) for t in tries for g in [self.r.ask(repo, f"{c}:{t.rstrip('/')}")] if g]
            if repo == OPC and len(got) > 1 and got[0][2] != name.strip("/"):   # each platform's: only the one the document or the sentence names
                named = [p for p in ("zid", "bigcommerce", "woocommerce") if p in self.sentence.lower()] or [p for p in ("zid", "bigcommerce", "woocommerce") if f"/{p}/" in self.doc.lower()]
                got = [g for g in got if len(named) == 1 and g[2].startswith(named[0] + "/")]
                if not got:
                    return None
            found += got[:1]
        if len(found) == 1:
            repo, c, t, kind = found[0]
            c = (self.r.ask(repo, c + "^{commit}") or (0, c))[1]
            return self.at(repo, c, t, first, last, kind)
        return None

    def before(self, text, i):
        """The text before a point, without the addresses of its links."""
        return TARGET.sub("]", text[max(0, i - 1500):i])[-400:]

    def last_sentence(self, before):
        return re.split(r"(?<=[.;|])\s|\n\s*\n|\n\s*[-*|] ", before[-400:])[-1]

    def mention(self, before):
        """The repository the sentence names last before this point."""
        m = MENTION.findall(self.last_sentence(before))
        return m[-1] if m else None

    def evidence_order(self, doc, name, before):
        named = self.mention(before)
        if named in EVIDENCE:
            return [[named], [r for r in EVIDENCE if r != named]]
        for word, repo in (("shopify", SH), ("salla", SA), ("zid", OPC), ("bigcommerce", OPC), ("woocommerce", OPC)):
            if word in name.lower():
                return [[repo], [r for r in EVIDENCE if r != repo]]
        for word, repo in (("/shopify/", SH), ("/salla/", SA), ("/zid/", OPC), ("/bigcommerce/", OPC), ("/woocommerce/", OPC)):
            if word in doc.lower():
                return [[repo], [r for r in EVIDENCE if r != repo]]
        near = self.near or (self.only[0] if len(self.only) == 1 else None)
        return [[near], [r for r in EVIDENCE if r != near]] if near in EVIDENCE else [EVIDENCE]

    def release(self, doc, name, first, last):
        """A file of the WooCommerce release."""
        held = "evidence/product-class/woocommerce-11.2.1/files/" + name
        if held in self.r.held:
            return self.own(doc, held, first, last)
        kind = "blob" if os.path.isfile(RELEASE + name) else "tree" if os.path.isdir(RELEASE + name) else None
        if not kind or not re.match(r"(?:includes|src|i18n|templates|patterns)(?:/|$)|[\w-]+\.(?:php|txt)$", name):
            return None
        lines = f"#L{first}" + (f"-L{last}" if last else "") if first else ""
        return WOO.replace("/blob/", f"/{kind}/") + quote(name.strip("/")) + lines

    def path(self, doc, name, first, last, number, line, before):
        first, last = first or "", last or ""
        self.doc, self.sentence = doc, self.last_sentence(before)
        self.shas = re.findall(r"(?<![\w@])[0-9a-f]{7,40}(?!\w)", self.sentence)
        for repo in [OWN] + EVIDENCE:
            for lead in (f"/home/user/{repo}", repo):
                if name == lead or name == lead + "/":
                    return OWNER + repo
                if name.startswith(lead + "/"):
                    rest = name[len(lead) + 1:]
                    return self.find_evidence(rest, [repo], first, last) if repo != OWN else self.path(doc, rest, first, last, number, line, "")
        if name.startswith(("…/", ".../")):
            return self.elided(name.split("/", 1)[1], first, last)
        if name.startswith(RELEASE.rstrip("/")):
            rest = name[len(RELEASE):].strip("/")
            return self.release(doc, rest, first, last) if rest else WOO.replace("/blob/", "/tree/").rstrip("/")
        if name.startswith("/") or (doc, name.rstrip("/")) in NOT_HERE:
            return None
        if RUN.match(name):
            return self.run(doc, name, first, last)
        named = self.mention(before)
        if ROOT_DOCS.search(name) and EACH.search(TARGET.sub("]", before)):   # "each repository's `CLAUDE.md`": a kind of file
            return None
        if name == "README.md" and doc and not self.full:   # every folder and repository has one: only the one the sentence names
            beside = os.path.normpath(os.path.join(os.path.dirname(doc), name))
            if named in EVIDENCE and not self.elided(name, first, last, deep=False):
                return self.find_evidence(name, [named], first, last)
            if "/" in beside and beside in self.r.held or re.search(r"(?:this|our) repository(?:'s|’s)?[ \w,(]*$", self.sentence):
                return self.own(doc, beside if "/" in beside and beside in self.r.held else name, first, last, number, line)
            return self.elided(name, first, last, deep=False)
        owned = OWNED.search(before)
        if owned:
            got = self.find_evidence(name, [owned[1]], first, last)
            if got or ROOT_DOCS.search(name):
                return got
        if named in EVIDENCE and (name.split("/")[0] in ("docs", "index", "capture", "raw", "structures", "derived")):
            got = self.find_evidence(name, [named], first, last)
            if got:
                return got
        own = self.find_own(doc, name) if "/" in name or "." in name else None
        if own:
            return self.own(doc, own, first, last, number, line)
        if "/" in name.rstrip("/"):
            for repos in self.evidence_order(doc, name, before):
                got = self.find_evidence(name, repos, first, last)
                if got:
                    return got
            got = self.release(doc, name, first, last)
            if got:
                return got
        got = self.elided(name, first, last, deep="/" in name)
        if got:
            return got
        if ROOT_DOCS.search(name):
            for repos in self.evidence_order(doc, name, before)[:1]:
                got = self.find_evidence(name, repos, first, last) if len(repos) == 1 else None
                if got:
                    return got
        if name in GONE:
            return self.at(*GONE[name], name, first, last)
        gone = self.find_gone(name) if "." in name else None
        if not gone:
            return None
        if self.named and git(OWN, "cat-file", "-t", f"{self.named}:{gone}"):
            return self.at(OWN, git(OWN, "rev-parse", self.named).strip(), gone, first, last)
        read = self.read_at(doc, line, gone, first, last) if first and self.writing and doc else None   # the version whose lines are cited
        return self.at(OWN, read if read and git(OWN, "cat-file", "-t", f"{read}:{gone}") else self.r.gone[gone], gone, first, last)

    def run(self, doc, name, first, last):
        got = self.find_evidence(name, EVIDENCE, first, last)
        if got:
            return got
        p = "evidence/product-class/runs/" + name.rstrip("/")
        return self.own(doc, p, first, last) if p in self.r.all else None

    def elided(self, rest, first, last, deep=True):
        """"…/steps/149.text.txt": below the folder the paragraph cited last, where that holds it. A bare name, not
        `deep`, is looked for in that folder alone, or beside that file."""
        m = re.match(re.escape(OWNER) + r"([\w-]+)/(?:blob|tree)/([0-9a-f]+)/([^?#]+)", self.last or "")
        if not m or m[1] == OWN:
            return None
        parts = m[3].split("/")
        for i in range(len(parts), 2 if deep else len(parts) - 2, -1):
            got = self.r.ask(m[1], f"{m[2]}:{'/'.join(parts[:i])}/{rest.rstrip('/')}")
            if got:
                return self.at(m[1], m[2], "/".join(parts[:i]) + "/" + rest, first, last, got[0])
        return None

    def span(self, doc, body, number, lines, line, before):
        """Where a code span leads, or None."""
        body = body.strip()
        m = REPO_AT.match(body)
        if m:
            got = self.r.ask(m[1], m[2] + "^{commit}")
            return f"{OWNER}{m[1]}/tree/{got[1]}" if got else None
        m = re.match(r"woocommerce-11\.2\.1:([^\s:#]+)(?:[ :#]+L?(\d+)(?:-L?(\d+))?)?", body)
        if m:
            return self.release(doc, m[1], m[2] or "", m[3] or "")
        m = KEY.match(body)
        if m:
            repo, rest = OPC if m[1] == "opc" else m[1], m[4]
            path = re.match(r"([^\s:#]+?)(?:[:#]L?(\d+)(?:-L?(\d+))?)?$", m[3])
            l = re.match(r"\s*L(\d+)(?:-L?(\d+))?", rest)
            if not path:
                return None
            a, b = (l[1], l[2]) if l else (path[2], path[3])
            if repo == OWN and not m[2]:
                return self.path(doc, path[1], a, b, number, line, "")
            return self.find_evidence(path[1], [repo], a or "", b or "", m[2])
        if SHA.match(body) and re.search(r"\d", body):
            named = self.mention(before)
            for repo in ([named] if named in EVIDENCE else []) + [OWN] + EVIDENCE:
                got = self.r.ask(repo, body + "^{commit}")
                if got:
                    return f"{OWNER}{repo}/commit/{got[1]}"
            return None
        if COMMAND.match(body):
            for word in body.split():
                own = self.find_own("", word) if "/" in word and "." in word and not re.search(r"[<>*$]", word) else None
                if own:
                    return self.own(doc, own)
            return None
        if WEB.match(body):
            return "https://" + quote(body, safe="/@,=+~?&%#:;!*$'")
        m = PATH.match(body)
        if m and ("/" in m[1] or re.search(r"\." + EXT + "$", m[1]) or RUN.match(m[1])):
            a, b = (m[2], m[3]) if m[2] else lines
            return self.path(doc, m[1], a, b, number, line, before)
        return None

    # ---- a document
    def close(self, text):
        """Notes the evidence repository named last in the section."""
        named = [x for x in MENTION.findall(text) if x in EVIDENCE]
        self.near = named[-1] if named else self.near

    def after(self, text, end):
        """The section, or the first and last line, that the text names after a file."""
        named = re.match(r"(?:,? (?:L|lines? )\d+(?:(?:-L?| to )\d+)?)?,? \(?(?:as )?at (?:commit )?`?([0-9a-f]{7,40})\b", text[end:end + 90])
        self.named = named[1] if named and git(OWN, "cat-file", "-t", named[1]).strip() == "commit" else ""
        m = re.match(r"(?:'s|,|:)?\s?\(?sections?\s(\d+(?:\.\d+)*)", text[end:end + 40])
        l = re.match(r",?\s\(?(?:lines?\s|L)(\d+)(?:(?:\sto\s|-)L?(\d+))?(?![\d,.]\d)", text[end:end + 40])
        return m[1] if m else "", l[1] if l else "", l[2] or "" if l else ""

    def document(self, doc, text):
        """The text with its links, and what looks like a file's name and leads nowhere."""
        out, unfound, pos = [], [], 0
        self.near, self.only = None, sorted(set(re.findall(r"observed-sh|observed-sa|other-product-class", TARGET.sub("]", text))))
        self.last, starts = None, [0] + [m.end() for m in re.finditer("\n", text)]
        breaks = [m.start() for m in re.finditer(r"\n\s*\n|\n#", text)]
        titles = [m.start() for m in re.finditer(r"(?m)^#", text)]
        block = 0
        line_of = lambda i: bisect.bisect_right(starts, i)

        def section_before(i):
            m = re.search(r"\bsections? (\d+(?:\.\d+)*) of (?:the )?$", text[max(0, i - 30):i])
            return m[1] if m else ""

        def plain(a, b):
            """Names outside code: files with an extension, and pull requests."""
            i = a
            for m in sorted([*BARE.finditer(text, a, b), *PULL.finditer(text, a, b)], key=lambda m: m.start()):
                if m.start() < i:
                    continue
                if m.re is PULL:
                    named = self.mention(self.before(text, m.start()))
                    url = None if named in EVIDENCE else f"{OWNER}{OWN}/pull/{m[1]}"
                    whole = m[0]
                else:
                    l = re.match(r" L(\d+)(?:-L?(\d+))?", m[2] or "")
                    number, a1, b1 = self.after(text, m.end())
                    url = self.path(doc, m[1], l[1] if l else a1, l[2] if l else b1, number or section_before(m.start()),
                                    line_of(m.start()), self.before(text, m.start()))
                    whole = m[0]
                    if not url:
                        unfound.append((line_of(m.start()), m[0]))
                if url:
                    out.append(text[i:m.start()] + f"[{whole}]({url})")
                    self.last = url if url.startswith("https://github.com/") else self.last
                    i = m.end()
            out.append(text[i:b])

        for m in CLOSED.finditer(text):
            while block < len(breaks) and breaks[block] < m.start():
                self.last, block = None, block + 1
            while titles and titles[0] < m.start():
                self.near = None
                titles.pop(0)
            plain(pos, m.start())
            self.close(text[pos:m.start()])
            pos = m.end()
            if m["link"]:
                self.close(TARGET.sub("]", m[0]))
            if not m["code"]:
                got = re.findall(r"\]\((https://github\.com/[^)\s]+)\)$", m[0]) if m["link"] else []
                self.last = got[0] if got else self.last
                self.close(self.last or "") if got else None
                out.append(m[0])
                continue
            number, *lines = self.after(text, m.end())
            url = self.span(doc, m["body"], number or section_before(m.start()), lines, line_of(m.start()), self.before(text, m.start()))
            if url:
                out.append(f"[{m[0]}]({url})")
                self.close(m[0])
                self.last = url if url.startswith("https://github.com/") else self.last
                self.close(url)
            else:
                out.append(m[0])
                p = PATH.match(m["body"].strip())
                if KEY.match(m["body"]) or p and (re.search(r"\." + EXT + "$", p[1]) or p[1].endswith("/") or RUN.match(p[1])):
                    unfound.append((line_of(m.start()), m["body"]))
        plain(pos, len(text))
        return "".join(out), unfound

    def broken(self, doc, text):
        """Relative links that lead to no file, or to no heading of it."""
        bad = []
        body = re.sub(r"(?ms)^[ >]*(```+|~~~+).*?^[ >]*\1[ \t]*$", lambda m: "\n" * m[0].count("\n"), text)
        body = re.sub(r"(?<![\[`])`[^`\n]+`(?!\]|`)", "", body)
        for m in RELATIVE.finditer(body):
            url = m[1] or m[2]
            if (doc, url) in QUOTED or re.match(r"[a-z]+:|<|/|\.\.\.$", url):   # an address, or a platform's own link inside a quote
                continue
            from urllib.parse import unquote
            path, _, anchor = unquote(url).partition("#")
            p = os.path.normpath(os.path.join(os.path.dirname(doc), path.split("?")[0])) if path else doc
            if p not in self.r.all and p != ".":
                bad.append((body.count("\n", 0, m.start()) + 1, url, "no such file"))
            elif anchor and p.endswith(".md") and not re.match(r"L\d+", anchor) and anchor not in self.headings(p):
                bad.append((body.count("\n", 0, m.start()) + 1, url, "no such heading"))
        return bad


def documents(repos, chosen=()):
    chosen = [os.path.relpath(os.path.abspath(f), ROOT) for f in chosen]
    return [f for f in (chosen or repos.files) if f.endswith(".md") and not SKIP.match(f) and os.path.isfile(os.path.join(ROOT, f))]


def link_all(linker, texts):
    """Runs over the texts until git has been asked for every name they hold."""
    done, waiting = {}, dict(texts)
    while waiting:   # a document whose names are all answered is finished
        again = {}
        for d, t in waiting.items():
            linker.r.waits = False
            done[d] = linker.document(d, t)
            if linker.r.waits:
                again[d] = t
        linker.r.answer()
        waiting = again
    return done


def main(argv):
    repos = Repos()
    if argv[:1] == ["--text"] and len(argv) == 2:
        text = open(argv[1], encoding="utf-8").read()
        sys.stdout.write(link_all(Linker(repos, full=repos.head[OWN]), {"": text})[""][0])
        return 0
    if argv and argv[0] not in ("--write", "--unfound"):
        print(__doc__)
        return 2
    linker = Linker(repos, writing=argv[:1] == ["--write"])
    texts = {d: open(os.path.join(ROOT, d), encoding="utf-8").read() for d in documents(repos, argv[1:])}
    done = link_all(linker, texts)
    if argv[:1] == ["--unfound"]:
        for d, (_, missing) in done.items():
            for line, name in missing:
                print(f"{d}:{line}\t{name}")
        return 0
    if argv[:1] == ["--write"]:
        changed = 0
        for d, (new, _) in done.items():
            if new != texts[d]:
                with open(os.path.join(ROOT, d), "w", encoding="utf-8", newline="") as f:
                    f.write(new)
                changed += 1
        print(f"{changed} of {len(texts)} files written")
        if len(argv) > 1:   # for the writer to see
            for d, (_, missing) in done.items():
                for line, name in missing:
                    print(f"{d}:{line}: leads to no file held: {name}")
        return 0
    bad = 0
    for d, (new, _) in done.items():
        for i, (a, b) in enumerate(zip(texts[d].split("\n"), new.split("\n")), 1):
            if a != b:
                bad += 1
                print(f"{d}:{i}: a file, commit or pull request is named without its link: {a.strip()[:140]}")
        for line, url, why in linker.broken(d, texts[d]):
            bad += 1
            print(f"{d}:{line}: a link leads nowhere ({why}): {url}")
    missing = sum(len(m) for _, m in done.values())
    print(f"{len(texts)} documents; {bad} problem(s); {missing} name(s) that lead to no file held (--unfound lists them)")
    if bad:
        print("python3 -I method/link_paths.py --write FILE writes the links")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

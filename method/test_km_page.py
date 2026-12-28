"""Tests km_page.py's domain views (briefs/DR-domain-design.md, section 7): "Records, by hub" and "What is open".

    python3 -I method/test_km_page.py [-v]

Two kinds of test:
- on made-up files: how a platform cell, an evidence key and a record's notes are read, and that depends.tsv and
  references.tsv are not read (the views show the domain only);
- on the page built from the current files (--draft --split, at HEAD), in headless Chromium through Playwright: every
  merged row appears in its view, every status count matches the merged files', the open view holds exactly the
  varies, disputed and open rows, "nothing held" and "absent from a complete list" read apart, the evidence opens,
  each record has its notes, links to an item and to a capability land, no page error, no sideways scroll at phone
  width, and every published file is under 16 MB. It is skipped, saying why, where the merged files differ from HEAD
  (the page refuses them) or Node's Playwright is missing.
"""
import collections, csv, functools, http.server, json, os, shutil, subprocess, sys, tempfile, threading, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import km_page as K  # noqa: E402

csv.field_size_limit(10**9)
LIMIT = 16_000_000
OPEN = ("varies", "disputed", "open")


def tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def write(path, head, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\t".join(head) + "\n" + "".join("\t".join(r.get(c, "") for c in head) + "\n" for r in rows))


class FakePinned:
    def __init__(self, files):
        self.files = files

    def text(self, rel):
        return next((v for k, v in self.files.items() if rel.endswith(k)), None)


SHA = "b22c71ed1065dea228b12ab9a43aa02d9eabaae6"


class TestDomainReading(unittest.TestCase):
    def test_cell(self):
        self.assertEqual(K.dcell("Order | stated in a complete list"), ["Order", "stated in a complete list"])
        self.assertEqual(K.dcell("a | b | not held"), ["a | b", "not held"])
        self.assertEqual(K.dcell("- | not held"), ["-", "not held"])
        self.assertEqual(K.dcell("Order.taxLines | stated in a complete list | elsewhere in its model"),
                         ["Order.taxLines", "stated in a complete list; elsewhere in its model"])

    def test_evidence_keys(self):
        ev = K.devidence(f"shopify Order <- observed-sh@{SHA}:structures/shopify/x/items.jsonl /data/1 sha256:ab ;; "
                         "woocommerce WC_X::get_item_schema id <- woocommerce-11.2.1:includes/a.php L116 sha256:cd ;; "
                         f"zid code <- sharrwah-knowledge-map@{SHA}:evidence/p/raw.txt L6-L354 --in /x sha256:ef", "c0ffee")
        self.assertEqual([e[0] for e in ev], ["shopify", "woocommerce", "zid"])
        self.assertEqual(ev[0][1], "Order")
        self.assertEqual(ev[0][4], f"https://github.com/Hamza-ye/observed-sh/blob/{SHA}/structures/shopify/x/items.jsonl")
        self.assertNotIn("sha256", ev[0][3])
        self.assertEqual(ev[1][4], "https://plugins.trac.wordpress.org/browser/woocommerce/tags/11.2.1/includes/a.php#L116")
        self.assertEqual(ev[2][4], f"{K.REPO}/blob/{SHA}/evidence/p/raw.txt#L6-L354")
        self.assertEqual(K.devidence("", "c"), [])

    def test_domain_data_reads_by_columns_and_only_the_domain(self):
        d = tempfile.mkdtemp()
        try:
            base = ["id", "record"]
            tail = list(K.DPLAT) + ["basis", "meanings", "scope", "vp_id", "binding_time", "closes_by", "settled_when",
                                    "evidence", "status", "part"]
            cells = {"shopify": "Order | stated in a complete list", "salla": "- | not held",
                     "zid": "order.x | absent from a complete list at its commit", "woocommerce": "- | not held",
                     "bigcommerce": "- | not held"}
            ev = f"shopify Order <- observed-sh@{SHA}:a/items.jsonl /1 sha256:00"
            write(os.path.join(d, "records.tsv"), base[:1] + ["hub", "record", "cap_ids"] + tail,
                  [dict(id="DR-ORD-1", hub="ORD", record="the order", cap_ids="CM-ORD-001", evidence=ev, status="varies",
                        part="DR-ORD-1", **cells)])
            # a column no current file has, read as the file's own
            write(os.path.join(d, "fields.tsv"), base + ["field", "kind", "a_new_column"] + tail,
                  [dict(id="DRF-ORD-1", record="DR-ORD-1", field="total", kind="money", a_new_column="x", status="open",
                        closes_by="capture", evidence=ev, part="DR-ORD-1", **cells)])
            write(os.path.join(d, "qualities.tsv"), ["id", "record", "cap_id", "platform", "quality", "value", "kind",
                                                     "evidence", "part"],
                  [dict(id="DRQ-ORD-1", record="DR-ORD-1", cap_id="CM-ORD-001", platform="shopify", quality="q",
                        value="v", kind="bound", evidence=ev, part="DR-ORD-1")])
            write(os.path.join(d, "depends.tsv"), ["decision_key", "domain_id", "rests_as", "part"],
                  [dict(decision_key="arch:first-3", domain_id="DRF-ORD-1", rests_as="binds", part="DR-ORD-1")])
            write(os.path.join(d, "references.tsv"), ["reference", "axis", "value", "evidence", "status", "part"],
                  [dict(reference="shopify", axis="a", value="v", status="open", part="DR-ORD-1")])
            dom, dev = K.domain_data(d, FakePinned({"DR-ORD-1/notes.md": "# t\n\n## Questions\n\n- an answer\n"}), "c")
            self.assertEqual(list(dom["files"]), list(K.DFILES))
            self.assertNotIn("depends", dom["files"])
            self.assertNotIn("references", dom["files"])
            self.assertNotIn("depends", json.dumps(dom))
            f = dom["files"]["fields"]
            self.assertEqual(f["own"], ["field", "kind", "a_new_column"])
            self.assertTrue(f["items"])
            r = f["rows"][0]
            self.assertEqual(r["line"], 2)
            self.assertEqual(r["cells"][K.DPLAT.index("zid")], ["order.x", "absent from a complete list at its commit"])
            self.assertEqual(r["cells"][K.DPLAT.index("salla")], ["-", "not held"])
            self.assertNotIn("evidence", r)
            self.assertEqual(r["nev"], 1)
            self.assertIn("fields:2", dev)
            self.assertIn("qualities:2", dev)
            self.assertFalse(dom["files"]["qualities"]["items"])
            self.assertEqual(dom["notes"], {"DR-ORD-1": "# t\n\n## Questions\n\n- an answer\n"})
        finally:
            shutil.rmtree(d)


NODE_SCRIPT = r"""
const { chromium } = require('playwright');
(async () => {
  const [url, fieldId, capId] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({viewport: {width: 1280, height: 900}});
  const errors = [], external = [];
  const ext = u => /fonts\.(googleapis|gstatic)\.com/.test(u || '');
  page.on('console', m => { if (m.type() === 'error') (ext(m.location().url) || ext(m.text()) ? external : errors).push(m.text()); });
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  page.on('requestfailed', r => { if (ext(r.url())) external.push(r.url() + ' ' + ((r.failure() || {}).errorText || '')); else errors.push('requestfailed: ' + r.url()); });
  await page.goto(url + '#records', {waitUntil: 'load'});
  await page.waitForSelector('#dstatus', {timeout: 60000});
  await page.waitForFunction(() => document.getElementById('loading').hidden, null, {timeout: 60000});
  const out = {};
  out.table = await page.$$eval('#dstatus td[data-file]', ts => ts.map(t => [t.dataset.file, t.dataset.status, +t.textContent]));
  await page.evaluate(() => document.querySelectorAll('details.drec').forEach(d => d.open = true));
  await page.waitForFunction(() => [...document.querySelectorAll('details.drec')].every(d => d.dataset.done));
  await page.evaluate(() => document.querySelectorAll('#records details.dev').forEach(d => d.open = true));
  await page.waitForFunction(() => [...document.querySelectorAll('#records details.dev')].every(d => d.dataset.done));
  out.records = await page.$$eval('#records [data-row]', es => es.map(e => [e.dataset.row, e.dataset.status]));
  out.evidence = await page.$$eval('#records details.dev', ds => ds.map(d => [d.dataset.k, d.querySelectorAll('li').length, d.querySelectorAll('a[href^="http"]').length]));
  out.notes = await page.$$eval('#records .dnotes', ns => ns.map(n => [n.dataset.notes, n.querySelectorAll('details.dnote').length, n.closest('details.drec').dataset.rec]));
  out.cells = await page.$$eval('#records .dcell', cs => cs.map(c => [c.dataset.how, c.querySelector('.h').textContent.trim(), (c.querySelector('.v') || {}).textContent || '']));
  out.recordsWidth = await page.evaluate(() => document.querySelector('#view-records').scrollWidth);
  out.open = await page.$$eval('#open [data-row]', es => es.map(e => [e.dataset.row, e.dataset.status]));
  out.text = await page.evaluate(() => { document.querySelectorAll('section[role=tabpanel]').forEach(s => s.hidden = false); const t = document.body.innerText; return t; });
  out.tabs = await page.$$eval('nav.tabs button', bs => bs.map(b => b.dataset.tab));
  // an item's link lands on it, its record open
  await page.goto(url + '#capabilities', {waitUntil: 'load'});
  await page.waitForSelector('#dstatus', {state: 'attached', timeout: 60000});
  await page.evaluate(id => { location.hash = 'dr-' + id; }, fieldId);
  await page.waitForTimeout(300);
  out.itemLink = await page.evaluate(id => { const e = document.getElementById('dr-' + id); return !!e && !document.getElementById('view-records').hidden && e.closest('details.drec').open; }, fieldId);
  // a capability link from a record lands on the capability, open
  await page.evaluate(id => { const a = document.querySelector(`#records a[href="#cap-${id}"]`); a.click(); }, capId);
  await page.waitForTimeout(300);
  out.capLink = await page.evaluate(id => { const d = document.getElementById('cap-' + id); return !!d && d.open && !document.getElementById('view-capabilities').hidden; }, capId);
  // phone width: no sideways scroll on either view
  await page.setViewportSize({width: 390, height: 800});
  out.phone = {};
  for (const tab of ['records', 'open', 'guide']) {
    await page.evaluate(t => { location.hash = t; }, tab);
    await page.waitForTimeout(150);
    if (tab === 'records') await page.evaluate(() => document.querySelectorAll('details.drec').forEach(d => d.open = true));
    await page.waitForTimeout(150);
    out.phone[tab] = await page.evaluate(() => document.documentElement.scrollWidth);
  }
  out.errors = errors; out.external = external;
  await browser.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.log(JSON.stringify({fatal: String(e && e.stack || e)})); process.exit(1); });
"""


class TestBuiltPage(unittest.TestCase):
    """The page built from the current files, in a headless browser."""

    @classmethod
    def setUpClass(cls):
        cls.out = tempfile.mkdtemp(prefix="km-page-test-")
        page = os.path.join(cls.out, "knowledge-map.html")
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "km_page.py"), "--draft", "--split", "--out", page],
                           capture_output=True, text=True, cwd=K.ROOT)
        if r.returncode:
            shutil.rmtree(cls.out)
            raise unittest.SkipTest(f"the page wasn't built: {(r.stderr or r.stdout).strip()}")
        cls.build = r.stdout.strip()
        cls.page = page
        with open(page, encoding="utf-8") as f:
            html = f.read()
        cls.data = json.loads(html.split('<script type="application/json" id="data">', 1)[1]
                              .split("</script>", 1)[0].replace("<\\/", "</"))
        cls.merged = {f: tsv(os.path.join(K.DOMAIN, f + ".tsv")) for f in K.DFILES if os.path.exists(os.path.join(K.DOMAIN, f + ".tsv"))}
        cls.browser = None
        if shutil.which("node"):
            class Handler(http.server.SimpleHTTPRequestHandler):
                # as the host serves it: the page carries no charset of its own
                extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                                  ".html": "text/html; charset=utf-8", ".json": "application/json; charset=utf-8"}

                def log_message(self, *a):
                    pass
            handler = functools.partial(Handler, directory=cls.out)
            srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            script = os.path.join(tempfile.mkdtemp(prefix="km-page-node-"), "check.js")
            with open(script, "w", encoding="utf-8") as f:
                f.write(NODE_SCRIPT)
            field = next((r["id"] for r in cls.merged.get("fields", [])), "")
            cap = next((c for r in cls.merged.get("records", []) for c in r["cap_ids"].replace(",", ";").split(";")
                        if c.strip() in {x[0] for x in cls.data["caps"]}), "").strip()
            p = subprocess.run(["node", script, f"http://127.0.0.1:{srv.server_address[1]}/knowledge-map.html", field, cap],
                               capture_output=True, text=True, timeout=600)
            srv.shutdown()
            srv.server_close()
            shutil.rmtree(os.path.dirname(script))
            try:
                cls.browser = json.loads(p.stdout.strip().splitlines()[-1])
            except (ValueError, IndexError):
                cls.browser = {"fatal": p.stderr or p.stdout}
            cls.field, cls.cap = field, cap

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.out, ignore_errors=True)

    def need_browser(self):
        if self.browser is None:
            self.skipTest("node is not installed")
        if "fatal" in self.browser:
            if "Cannot find module 'playwright'" in self.browser["fatal"]:
                self.skipTest("Node's playwright is not installed")
            self.fail(self.browser["fatal"])

    def item_rows(self):
        return {(f, i + 2): r for f in K.DITEMS for i, r in enumerate(self.merged.get(f, []))}

    def test_each_published_file_under_16_mb(self):
        sizes = {n: os.path.getsize(os.path.join(self.out, n)) for n in os.listdir(self.out)}
        print(f"\n  {self.build}\n  files: " + ", ".join(f"{n} {s / 1e6:.2f} MB" for n, s in sorted(sizes.items())), file=sys.stderr)
        self.assertTrue(all(s < LIMIT for s in sizes.values()), sizes)

    def test_data_holds_every_row(self):
        for f, rows in self.merged.items():
            got = self.data["dom"]["files"][f]["rows"]
            self.assertEqual([(r["line"], r.get("id"), r.get("status")) for r in got],
                             [(i + 2, r.get("id"), r.get("status")) for i, r in enumerate(rows)], f)

    def test_no_decision_in_the_domain_views(self):
        self.assertNotIn("depends", self.data["dom"]["files"])
        self.need_browser()
        self.assertNotIn("decisions", self.browser["tabs"])
        self.assertNotIn("depends.tsv", self.browser["text"])

    def test_every_row_in_the_records_view(self):
        self.need_browser()
        want = {f"{f}:{i + 2}": r.get("status", "") for f in K.DFILES for i, r in enumerate(self.merged.get(f, []))}
        got = collections.Counter(k for k, _ in self.browser["records"])
        self.assertEqual(set(got), set(want))
        self.assertEqual({k for k, n in got.items() if n > 1}, set(), "a row shown twice")
        self.assertEqual(dict(self.browser["records"]), want)

    def test_status_counts(self):
        self.need_browser()
        merged = {f: collections.Counter(r["status"] for r in self.merged.get(f, [])) for f in K.DITEMS}
        table = {(f, s): n for f, s, n in self.browser["table"]}
        for f, c in merged.items():
            for s, n in c.items():
                self.assertEqual(table.get((f, s)), n, f"{f} {s}: the table")
            for (tf, s), n in table.items():
                if tf == f and s not in c:
                    self.assertEqual(n, 0, f"{f} {s}")
        shown = collections.Counter((k.split(":")[0], s) for k, s in self.browser["records"] if k.split(":")[0] in K.DITEMS)
        self.assertEqual(shown, collections.Counter({(f, s): n for f, c in merged.items() for s, n in c.items()}))

    def test_open_view_is_exactly_the_open_rows(self):
        self.need_browser()
        want = {f"{f}:{ln}": r["status"] for (f, ln), r in self.item_rows().items() if r["status"] in OPEN}
        self.assertEqual(len(self.browser["open"]), len(want), "a row shown twice, or missing")
        self.assertEqual(dict(self.browser["open"]), want)

    def test_nothing_held_apart_from_absent(self):
        self.need_browser()
        cells = self.browser["cells"]
        none = [c for c in cells if c[0] == "not held"]
        absent = [c for c in cells if c[0] == "absent from a complete list at its commit"]
        self.assertTrue(none and all("nothing held" in c[1] and "absent" not in c[1] for c in none))
        self.assertTrue(all("absent from a complete list" in c[1] and c[2].startswith("looked for: ") for c in absent))
        n = sum(1 for f in K.DITEMS for r in self.merged.get(f, []) for p in K.DPLAT if r[p].endswith("| absent from a complete list at its commit"))
        self.assertEqual(len(absent), n)

    def test_evidence_opens(self):
        self.need_browser()
        want = {f"{f}:{i + 2}": len([e for e in r["evidence"].split(" ;; ") if e.strip()])
                for f in K.DFILES for i, r in enumerate(self.merged.get(f, [])) if r.get("evidence", "").strip()}
        got = {k: n for k, n, _ in self.browser["evidence"]}
        self.assertEqual(got, want)
        self.assertTrue(all(a == n for _, n, a in self.browser["evidence"]), "an entry without its source's link")

    def test_each_record_has_its_notes(self):
        self.need_browser()
        recs = [r["id"] for r in self.merged["records"]]
        notes = {rec: (part, n) for part, n, rec in self.browser["notes"]}
        self.assertEqual(sorted(notes), sorted(recs))
        for rec in recs:
            if rec in self.data["dom"]["notes"]:
                self.assertGreater(notes[rec][1], 0, f"{rec}: its notes' sections")

    def test_links_land(self):
        self.need_browser()
        if self.field:
            self.assertTrue(self.browser["itemLink"], f"#dr-{self.field}")
        if self.cap:
            self.assertTrue(self.browser["capLink"], f"#cap-{self.cap}")

    def test_no_page_errors(self):
        self.need_browser()
        if self.browser["external"]:
            print(f"\n  external font requests that failed (not the page's): {len(self.browser['external'])}", file=sys.stderr)
        self.assertEqual(self.browser["errors"], [])

    def test_no_sideways_scroll_at_phone_width(self):
        self.need_browser()
        self.assertEqual({t: w for t, w in self.browser["phone"].items() if w > 391}, {})


if __name__ == "__main__":
    unittest.main()

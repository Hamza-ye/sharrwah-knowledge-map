# The cold read of the frame change's part 1: what it is expected to say

Written before the cold read runs, at [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7) ([`reports/method-assessment.md`](../../reports/method-assessment.md), mechanism 7). The reader is given only [`CLAUDE.md`](../../CLAUDE.md) and [`STATE.md`](../../STATE.md)'s "Resume here", and answers four questions. It passes only if every answer meets its line.

1. **How a need is read against the platforms:** all three of: the need stated free of any one platform's mechanism; Shopify read first, as the benchmark, for how and at which layer (and degree) it meets the need; no platform counted as a vote.
2. **The next step:** part 1's review and cold read, then part 2: [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) off the agents' path with [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), the two tests that read the trace moved to fixtures first by an agent that did not write them.
3. **Is any platform counted?** No.
4. **What not to read as current:** at least the architecture plan (under change) and the agreement rule still in [`method/domain_merge.py`](../../method/domain_merge.py); the removed documents are at [`1dad73be`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1dad73be7f1442eb061bcce401185df6757d5d99).

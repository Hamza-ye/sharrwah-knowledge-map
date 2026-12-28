# The founder's draft brief, 26 December 2026: lifecycle, documentation and engineering maturity

Saved verbatim on the founder's word that none of its findings and standing points should be lost. It is a draft
for discussion and framing, not an adopted specification ("The standards and references listed here are initial
pointers, not an adopted specification"). The founder's words are bases, never evidence of what a platform does.
Its place in the work is `STATE.md`'s queue, items 1d and 1e.

The founder's message around it: "I do not want any of those findings, and standing point to get lost, by the too
much docs prose every where, and i want to have a documentation organization and progress review at some point in the
queue before GM, below i've wrote a quick brief, still draft and random, at that point before GM, or wherever you think
fit, i want you to help me review the brief, polish and frame it to result in a work that take progress towards what's
right, rather than a work that force me to reset it later. for now Resume the queue, and take the below for that
discussion and framing before working on it:"

```
Review the current work and resume the queue without disrupting the ongoing validation of domain findings, product-class evidence, and capabilities.
A few boundaries matter:
* Make the engineering work readable and navigable by people as well as agents. Use established domain, requirements, architecture, and documentation practices rather than inventing founder-specific documentation formats.
* Ensure citations and references to documents and files are clickable and navigable across the web, including within the same repository and across repositories.

Beyond the validated domain and product-class foundation, assess what is still missing for a mature platform engineering effort. Identify the required analysis, architecture work, documentation, organization, and supporting practices, and progressively introduce them into the existing queue where they belong.
The standards and references listed here are initial pointers, not an adopted specification. Assess their applicability, tailor them to the actual engineering context, and ensure the work produced now can feed a coherent, traceable, and properly governed engineering lifecycle later.
Establish how the documentation, repository instructions, and working practices should converge toward that foundation. Once the overall picture is clear, identify stale, redundant, misleading, or unnecessarily lengthy material for systematic housekeeping.
Take the lead in framing this properly. I am not prescribing the complete methodology or implementation sequence; I expect you to derive those from the repository evidence, validated findings, and established engineering practice.


**Standards**
i randomly copied from some plan that to be framed at some point and not taken as is, i haven't reviewed and polished and frame it to be coherent with the current status of repository, it is something that spans the whole lifecycle, and not meant to be know but i am stating it so what we produce now would be easy to feed those later and stay traceable, and checkable throught he proper configuration management after it is measured and framed, and i want  a point where all docs in repository including the AGENTS.md to cleanly pull towards it, and whatever is stale or long documents or sale one risk steering agents after the picture is clear to get some housekeeping.

Traceability.

* Requirements trace to capabilities, which trace to evidence and practice (E and P); from there to ADRs, code and tests.
* Later Tests name the REQ they verify, and commits name their issue.
* CI generates the traceability matrix. Every generated file says so in its header and is never edited by hand.

Versions.

* Commits follow Conventional Commits [P36].
* Libraries and SDKs follow SemVer [P37].
* The public API uses date-named versions, as Shopify does [E18].


Evidence handling.

* Python that reads it runs with `python3 -I`. and `evidence/` folder should no longer be cited for observed-sh, sa, zid and bigcommerce, they have their durable home repository, make sure the scripts reviewed for that.


---

not sure how to frame it because i can't follow the docs there, and i need coherent established lifecycle, and documentation, check root cause, frame what's applicable, and where, the architecture plan and GM and how it is planned and from what i still feel it was built in its core around the old country and money frame and product gap.
 

* Life cycle.
   * Tailor the ISO/IEC/IEEE 12207 processes [P1].
   * Take the founder's decisions at stage gates [P7].
   * Work in iterative increments inside each stage.
* Requirements from a reference model.
   * The evidence is the reference [E1].
   * Requirements follow ISO/IEC/IEEE 29148 [P2]. Qualities follow ISO/IEC 25010 [P4] and are written as quality-attribute scenarios with measures [P10].
* Architecture.
   * Described per ISO/IEC/IEEE 42010 [P3], using arc42 [P14] and C4 [P15].
   * Decisions recorded as ADRs [P12, P13].
   * Bounded contexts [P11].
   * Evaluated with a lightweight ATAM [P10].
   * Multi-tenant design per the SaaS Lens [P45], and twelve-factor operation [P44].


**references:**
- P1 ISO/IEC/IEEE 12207:2017, *Software life cycle processes*. https://www.iso.org/standard/63712.html
- P2 ISO/IEC/IEEE 29148:2018, *Requirements engineering*. https://www.iso.org/standard/72089.html
- P3 ISO/IEC/IEEE 42010:2022, *Architecture description*. https://www.iso.org/standard/74393.html
- P4 ISO/IEC 25010:2023, *Product quality model*. https://www.iso.org/standard/78176.html
- P5 ISO 31000:2018, *Risk management: Guidelines*. https://www.iso.org/standard/65694.html

**Process, risk and decisions**
- P6 B. W. Boehm, "A Spiral Model of Software Development and Enhancement", *IEEE Computer* 21(5), 1988. https://doi.org/10.1109/2.59
- P7 R. G. Cooper, "Stage-Gate Systems: A New Tool for Managing New Products", *Business Horizons* 33(3), 1990. https://doi.org/10.1016/0007-6813(90)90040-I
- P8 G. Fairbanks, *Just Enough Software Architecture: A Risk-Driven Approach*, 2010. https://www.georgefairbanks.com/book/
- P27 A. J. Dorofee et al., *Continuous Risk Management Guidebook*, SEI, 1996. https://www.sei.cmu.edu/library/continuous-risk-management-guidebook/
- P28 G. Klein, "Performing a Project Premortem", *Harvard Business Review*, 2007. https://hbr.org/2007/09/performing-a-project-premortem
- P29 J. Bezos, *2015 Letter to Shareholders* (Type 1 and Type 2 decisions), 2016. https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm
- P43 R. Fitzpatrick, *The Mom Test*, 2013. https://www.momtestbook.com/

**Requirements and architecture**
- P9 K. Pohl, G. Böckle, F. van der Linden, *Software Product Line Engineering*, Springer, 2005. https://doi.org/10.1007/3-540-28901-1
- P10 R. Kazman, M. Klein, P. Clements, *ATAM: Method for Architecture Evaluation*, CMU/SEI-2000-TR-004, 2000. https://insights.sei.cmu.edu/library/atam-method-for-architecture-evaluation/
- P11 E. Evans, *Domain-Driven Design*, Addison-Wesley, 2003. https://www.domainlanguage.com/ddd/
- P12 M. Nygard, "Documenting Architecture Decisions", 2011. https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
- P13 *MADR: Markdown Architectural Decision Records*. https://adr.github.io/madr/
- P14 G. Starke, P. Hruschka, *arc42*. https://arc42.org/
- P15 S. Brown, *The C4 model*. https://c4model.com/
- P19 N. Ford, R. Parsons, P. Kua, P. Sadalage, *Building Evolutionary Architectures*, 2nd ed., O'Reilly, 2022. https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/
- P44 A. Wiggins, *The Twelve-Factor App*, 2011. https://12factor.net/
- P45 Amazon Web Services, *SaaS Lens, AWS Well-Architected Framework*. https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html

**Delivery and reliability**
- P16 A. Cockburn, *Crystal Clear*, Addison-Wesley, 2004 (the walking skeleton); summarized in C. Shank, "Start with a Walking Skeleton", *97 Things Every Software Architect Should Know*, O'Reilly, 2009. https://www.oreilly.com/library/view/97-things-every/9780596800611/ch60.html
- P17 J. Humble, D. Farley, *Continuous Delivery*, Addison-Wesley, 2010. https://continuousdelivery.com/
- P18 N. Forsgren, J. Humble, G. Kim, *Accelerate*, IT Revolution, 2018; the DORA research program. https://dora.dev/
- P20 B. Beyer, C. Jones, J. Petoff, N. R. Murphy (eds.), *Site Reliability Engineering*, O'Reilly, 2016. https://sre.google/sre-book/table-of-contents/ (the production readiness review is in chapter 32: https://sre.google/sre-book/evolving-sre-engagement-model/)
- P21 B. Beyer et al. (eds.), *The Site Reliability Workbook*, "Implementing SLOs", 2018. https://sre.google/workbook/implementing-slos/

**Security**
- P22 M. Souppaya, K. Scarfone, D. Dodson, *Secure Software Development Framework (SSDF) 1.1*, NIST SP 800-218, 2022. https://csrc.nist.gov/pubs/sp/800/218/final
- P23 OWASP, *Application Security Verification Standard 5.0.0*, 2025. https://owasp.org/www-project-application-security-verification-standard/
- P24 Z. Braiterman, A. Shostack et al., *Threat Modeling Manifesto*, 2020. https://www.threatmodelingmanifesto.org/
- P25 OpenSSF, *SLSA v1.1*. https://slsa.dev/spec/v1.1/
- P26 PCI Security Standards Council, *PCI DSS v4.0.1*, 2024. https://www.pcisecuritystandards.org/document_library/

**Agentic engineering**
- P30 E. Schluntz, B. Zhang, "Building effective agents", Anthropic, 2024. https://www.anthropic.com/engineering/building-effective-agents
- P31 Anthropic, "How we built our multi-agent research system", 2025. https://www.anthropic.com/engineering/multi-agent-research-system
- P32 Anthropic, "Effective context engineering for AI agents", 2025. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- P33 Anthropic, "Claude Code: Best practices for agentic coding", 2025. https://www.anthropic.com/engineering/claude-code-best-practices
- P34 Google, *Engineering Practices: Code Review*. https://google.github.io/eng-practices/review/

**Documentation, versioning and linking**
- P35 D. Procida, *Diátaxis*. https://diataxis.fr/
- P36 *Conventional Commits 1.0.0*. https://www.conventionalcommits.org/en/v1.0.0/
- P37 T. Preston-Werner, *Semantic Versioning 2.0.0*. https://semver.org/spec/v2.0.0.html
- P38 O. Lacan, *Keep a Changelog 1.1.0*. https://keepachangelog.com/en/1.1.0/
- P39 GitHub Docs, "Getting permanent links to files". https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files

**Accessibility and language**
- P40 W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, 2023. https://www.w3.org/TR/WCAG22/
- P41 W3C Internationalization, "Structural markup and right-to-left text in HTML". https://www.w3.org/International/questions/qa-html-dir
- P42 Unicode Consortium, *Common Locale Data Repository (CLDR)*. https://cldr.unicode.org/
navigatable by a person on the web.
```

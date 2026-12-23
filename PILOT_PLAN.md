# Pilot Plan — The Visual Handbook of Data & AI

**Status:** Pilot graph validation complete; Concept 01 research and manuscript in progress (1 of 12 spreads).  
**Purpose:** Test the knowledge architecture, teaching method, visual identity and page formats before scaling to the full handbook.

## 1. What the pilot must prove

The pilot is a learning and production experiment, not merely a small version of the finished book. It must show that the book can:

- Explain an idea before its jargon.
- Connect a standalone entry to useful prerequisites and further concepts.
- Serve both a beginner and a technically experienced reader.
- Explain mechanisms and trade-offs rather than repeat definitions.
- Use visuals that teach and remain legible in print.
- Support both non-linear reference and connected learning paths.
- Be produced consistently without a complicated workflow.

## 2. Scope: 12 spreads and 16 concepts

The current pilot contains 12 editorial spreads. Four spreads compare two distinct concepts; therefore the graph contains 16 canonical concept nodes.

| # | Proposed spread | Canonical concept IDs | Domain |
|---:|---|---|---|
| 1 | Data vs Information | `FND-04`, `FND-05` | Foundations |
| 2 | Metadata | `FND-06` | Foundations |
| 3 | SQL | `DE-05` | Data Engineering |
| 4 | ETL vs ELT | `DE-06`, `DE-07` | Data Engineering |
| 5 | Data Mesh | `DA-06` | Architecture and Management |
| 6 | Data Quality | `DQ-01` | Architecture and Management |
| 7 | Correlation vs Causation | `STAT-02`, `STAT-03` | Analytics and Statistics |
| 8 | Overfitting | `ML-04` | Machine Learning |
| 9 | Embeddings | `ML-06` | Machine Learning / Generative AI |
| 10 | Transformer and Attention | `GEN-03`, `GEN-02` | Generative AI |
| 11 | Retrieval-Augmented Generation (RAG) | `GEN-07` | Generative AI |
| 12 | AI Agent | `AG-01` | Agentic AI |

In addition, test at least one **Quick Decode** (one landscape page), one **Visual Concept Board** (one landscape page), and one **Deep Dive** (approximately four landscape pages). The pilot page count may change to accommodate these tests; do not force a 24-page target if it harms the experiment. The standard two-page Concept Spread should use a Visual Concept Board as its anchor page and a companion page for mechanism, example, limits and connections.

## 3. Research and manuscript template

Use one repeatable dossier for each spread. It is a working checklist, not a mandatory visible layout. Put the material in the working notes for the concept and retain the final source record in the project materials; do not turn every checklist item into a separate repository file.

### A. Research dossier

1. **Scope and question:** What exactly is being explained, and what is outside scope?
2. **Canonical definition:** Give a technically sound definition in plain language. Record accepted variants where definitions differ.
3. **Problem and motivation:** What need led to this idea?
4. **Foundations:** List essential and helpful prerequisites; identify missing concepts.
5. **Mechanism:** Explain the components, sequence, assumptions and how it works.
6. **Example:** Build one accurate, concrete example. Use Everyday Bank where appropriate, but choose another domain if it explains the idea better.
7. **Terminology:** Define acronyms, jargon, aliases and commonly confused terms.
8. **Applications:** Show where and why it is used; distinguish capability from aspiration.
9. **Limitations and trade-offs:** Explain failure modes, boundaries, cost, risk and context dependence.
10. **Concept links:** Record prerequisite, building-block, contrast, implementation and application links.
11. **Visual teaching hypothesis:** State what the reader should understand from the main visual and what misconception it should prevent.
12. **Confidence and review:** Mark stability, evidence status, date checked and what would trigger a re-review.

### B. Source register and claim check

For every important technical claim, record at least one suitable source and what it supports. Prefer original research, textbooks, standards and official specifications; use official vendor documents for implementation-specific facts, not universal definitions. Record title, author/organisation, URL or citation, date/version, date checked, source type, claim supported and any caveat.

A concept is **not research-complete** merely because a few links have been collected. The sources must support the definition, mechanism and material limitations in the draft. Flag disagreements rather than smoothing them away.

### C. Manuscript structure

Use the following sequence where it suits the concept:

1. A real question, observation or problem.
2. The central idea in plain English.
3. Why the idea exists.
4. How it works, step by step.
5. A worked or real-world example.
6. The terminology readers will encounter.
7. What it is often confused with.
8. Limitations, assumptions and trade-offs.
9. Connections: what to understand first and what to explore next.
10. A memorable summary or mental model.

Keep three layers in mind: **Understand it** (intuition), **See how it works** (mechanism and example), and **Go deeper** (technical details, mathematics and limitations). Use only the layers needed; avoid filling a template for its own sake.

## 4. Dependency-aware writing sequence

The proposed writing order is not the printed order. It follows the likely learning dependencies and should be adjusted after Phase 4 graph validation.

| Sequence | Spread | Why it comes here | Status |
|---:|---|---|---|
| 1 | Data vs Information | Establishes the language for the rest of the book | [NEXT] |
| 2 | Metadata | Builds on data, representation and context | [NOT STARTED] |
| 3 | SQL | Introduces querying over structured data | [NOT STARTED] |
| 4 | ETL vs ELT | Builds on transformation and data movement | [NOT STARTED] |
| 5 | Data Quality | Connects intended use, dimensions, validation and trust | [NOT STARTED] |
| 6 | Data Mesh | Requires domain, product and governance foundations | [NOT STARTED] |
| 7 | Correlation vs Causation | Introduces careful interpretation of evidence | [NOT STARTED] |
| 8 | Overfitting | Builds on models, training and generalisation | [NOT STARTED] |
| 9 | Embeddings | Builds on vectors and learned representations | [NOT STARTED] |
| 10 | Transformer and Attention | Explains a mechanism and an architecture separately | [NOT STARTED] |
| 11 | RAG | Combines retrieval with generative models | [NOT STARTED] |
| 12 | AI Agent | Connects models, tools, state, planning and feedback | [NOT STARTED] |

Do not begin the full manuscript run until the pilot graph has been reviewed. It is fine to start the first research dossier as soon as its foundations and scope are clear.

## 5. Pilot workflow and current status

| Phase | Work | Status | Completion test |
|---|---|---|---|
| 1. Graph validation | Confirm 16 nodes, supporting concepts, aliases, dependencies and prerequisite cycles | [DONE] | 50 prerequisite links classified; acyclic check passed; four missing support concepts added in `KNOWLEDGE_ARCHITECTURE.md` |
| 2. Research | Complete source-backed dossiers for all 12 spreads | [IN PROGRESS — 1/12] | Definitions, mechanisms, examples, limits and claims have adequate sources |
| 3. Writing | Draft and edit the 12 spreads; add cross-references | [IN PROGRESS — 1/12 DRAFT] | Beginner and practitioner editorial checks pass |
| 4. Visual briefs | Define learning objective, visual board, reading path, labels and misconception checks | [IN PROGRESS — 1/12 BRIEF DRAFTED] | Each visual has a clear teaching purpose and accurate content |
| 5. Format feasibility | Test A4-landscape trim, paper, colour, binding and a physical dummy; compare printer routes | [NOT STARTED] | A printer-supported specification and physical reading experience are approved |
| 6. Templates | Prototype Quick Decode, Visual Concept Board, Concept Spread and Deep Dive in landscape | [NOT STARTED] | Typography, density, hierarchy and gutter behaviour work at actual print size |
| 7. Assembly | Produce complete pilot pages and print/digital review exports | [NOT STARTED] | All spreads are coherent, navigable and technically consistent |
| 8. Reader testing | Test with beginner and practitioner readers using printed pages | [NOT STARTED] | Feedback and comprehension observations are documented |
| 9. Revision and decision | Score, revise and decide whether to scale | [NOT STARTED] | Score target reached and major issues resolved |

## 6. Landscape visual-note approach

Meiosis Publications is the reference for the **poster-like, one-topic-per-page learning format**: concise theory, strong visual flow, colour-coded groups, annotated diagrams, formulas, arrows and quick recall. Its product pages describe A3/poster-style mind maps and one chapter per page. The handbook should adapt this method for adult Data and AI learning, not copy any layout, lettering, artwork or trade dress.

Working direction for the pilot:

- **Orientation:** landscape.
- **Initial page proportion:** A-series landscape, approximately 1.414:1 (A4 = 297 × 210 mm; A3 = 420 × 297 mm). Use A4 landscape for the first physical book dummy; A3 is a poster/master-artboard reference, not an assumed book trim. Do not use 16:9 for the whole printed page by default.
- **Visual anchor:** one main concept map, process, comparison or technical illustration.
- **Reading path:** clear numbered/labelled progression; no random cloud of disconnected facts.
- **Density:** concise and rich, but less compressed than exam-revision sheets. Preserve enough explanation for mechanisms, assumptions and limitations. Use two or three clear zones rather than long paragraphs across the full page; set type size for the final print dimensions.
- **Two-page spread:** page 1 carries the primary visual board; page 2 expands the mechanism, worked example, common confusion, limitations and cross-links. Avoid critical content across the gutter.
- **Layered production:** sketch/illustration first; exact technical shapes and all labels added as editable vector/text elements. Never publish AI-generated gibberish as labels.

The format is provisional until the pilot includes a printed dummy. A landscape large-format hardcover may require custom printing; mainstream print-on-demand specifications must be checked before the page template is finalised.

## 7. Visual brief template

For each spread, answer:

- **Learning objective:** What should the reader understand after seeing this page?
- **Main visual:** What diagram, comparison, process or scene will teach it best?
- **Visual sequence:** What should the reader look at first, second and third?
- **Exact elements:** Which labels, arrows, values, components or relationships must be technically precise?
- **Misconception to prevent:** What might a reader infer incorrectly from the visual?
- **Cross-links:** Which earlier/later concepts should be signposted?
- **Page orientation and proportion:** landscape; begin with A-series proportion (~1.414:1), then validate physical trim.
- **Production method:** Editable vector/diagram and live text for exact technical content; generated art only for suitable creative illustration.
- **Gutter behaviour:** Does each page work alone? Are essential labels clear of the binding gutter?
- **Print check:** Can the labels, contrast and reading hierarchy be understood at final size and in grayscale?

## 8. Examples and consistency

Use the fictional Everyday Bank where banking makes an idea tangible. Reusable transaction:

- Transaction: `TXN-1042`
- Customer: `C-208`
- Amount: ₹25,000 INR
- Location: Delhi
- Time: 10:35 AM
- Status: Completed

Do not imply that an unusual transaction is confirmed fraud. Keep prediction, decision, action and outcome separate. Use healthcare, agriculture, transport, education, retail and other settings when more suitable.

## 9. Evaluation scorecard

| Criterion | Weight |
|---|---:|
| Technical accuracy | 25% |
| Clarity | 20% |
| Visual teaching effectiveness | 20% |
| Conceptual completeness | 15% |
| Practical relevance | 10% |
| Writing quality | 5% |
| Cross-reference consistency | 5% |
| **Total** | **100%** |

**Target:** 85/100 or higher, with no serious unresolved technical error.

Minimum acceptance questions:

- Can a beginner explain the idea in their own words?
- Can a practitioner follow the mechanism and recognise the limits?
- Does the visual add explanatory value beyond decoration?
- Are terminology and common confusions handled accurately?
- Are assumptions, uncertainty and trade-offs honest?
- Can a reader find prerequisites and related topics?
- Are the sources appropriate to the claims?
- Does the page work at actual print size?

## 10. What not to do during the pilot

- Do not write hundreds of entries before the pilot validates the teaching method.
- Do not treat every jargon term as an equally important concept.
- Do not merge distinct concepts merely because they share a spread.
- Do not produce final artwork before the manuscript and visual brief are stable.
- Do not lock a 16:9 slide canvas as the physical page ratio; prototype A-series landscape first.
- Do not lock trim size or hardcover binding until a printer has confirmed the specification and a physical dummy has been reviewed.
- Do not let trending terminology set the architecture.
- Do not claim graph validation until dependencies, duplicates and prerequisite cycles have been checked.
- Do not treat the provisional page count as a target that content must be forced to meet.

## 11. Pilot completion and scale-up decision

Proceed to handbook-scale production only when:

- The concept-first method works across foundational, engineering, analytics and AI topics.
- The learning and reference paths both work.
- Quick Decode, Concept Spread and Deep Dive have distinct useful roles.
- Readers understand the explanations and visuals.
- The visual system is repeatable without becoming monotonous.
- Landscape trim, binding, paper and full-colour print quality have been proven with a physical dummy and a viable printer route.
- Sources and technical review are manageable at scale.
- The scorecard target is met and no serious technical issue remains.

**Next action:** refine the landscape visual brief for **Data vs Information**, then test one A4-landscape physical page and a two-page spread. Before scaling the layout, compare a small set of printer/binding options and approve the actual trim only after seeing a physical dummy.


## 12. Concept 01 — Data vs Information

**Concept nodes:** `FND-04` Data and `FND-05` Information  
**Entry type:** Concept Spread (two pages)  
**Research status:** Complete for first draft  
**Manuscript status:** Draft v0.1; editorial and reader review pending  
**Research checked:** 23 December 2026  
**Stability:** Evergreen  
**Evidence status:** Mixed across disciplines; practical data-management distinction is well established in that context

### A. Scope and working definition

This spread teaches the distinction used in data management and information systems. It does not attempt to settle every philosophical, legal or mathematical definition of information.

- **Data:** recorded representations of values, observations, events or states, organised in a form that can be stored, communicated or processed.
- **Information:** what those data communicate when interpreted in a particular context and in relation to a question or purpose.

A useful mental model is **data + context + question/purpose → information**. This is an explanatory model, not a universal equation or a claim that information must always be produced by software processing.

### B. Research findings and editorial decisions

1. **The distinction is context-dependent.** DAMA-DMBOK uses the practical data-management formulation “information is data in context” and identifies business meaning, format, timeframe and relevance to intended use as important context. The US government Data.gov glossary similarly describes data as values representing concepts and explains that meaning varies with context.
2. **Do not define data as meaningless or necessarily raw.** A labelled, structured dataset can already be meaningful. Processed and aggregated outputs can still be data in another system. Data can be collected, observed, measured, generated, simulated or derived.
3. **Do not define information only as processed data.** Processing can produce a result that is irrelevant or misleading. Meaning depends on interpretation, context, definitions and purpose. Some formal/legal definitions use “information” more broadly to include facts, data and opinions in any medium.
4. **The distinction is often functional, not physical.** Ackoff described the difference as functional rather than structural. Buckland's information-science analysis includes data, documents, objects and events among things that can be informative. The same recorded item can be data for one task and information for a person or process asking a question of it.
5. **DIKW is a model, not a law of nature.** Ackoff's influential data–information–knowledge–understanding–wisdom hierarchy is useful as a discussion aid, but the definitions and transformation sequence have been debated. Do not present a rigid pyramid as universal consensus.
6. **Information theory is a different technical use.** Shannon's mathematical theory treats information in terms of message possibilities and uncertainty for communication engineering; it explicitly abstracts away from semantic meaning. Do not conflate that measure with business information or human understanding.

### C. Source register

| Source | What it supports | Caveat / editorial use |
|---|---|---|
| [DAMA-DMBOK, 1st edition, Chapter 1.2 — Data, Information, Knowledge](https://media.techtarget.com/searchDataManagement/downloads/A_taste_of_DAMA_DMBOK.pdf#page=2) | Data as representations of facts; information as data in context; relevant context includes meaning, format, timeframe and usage | Strong professional data-management framing; do not claim it is the only definition across all disciplines |
| [Data.gov — Glossary: Data vs. Information](https://resources.data.gov/glossary/data-vs.-information/) | Data as values representing concepts; context affects meaning; information emerges through analysis/combination in this practical framing | Government glossary, useful for applied interpretation rather than a universal theory |
| [ISO/IEC 2382:2015 — Information technology vocabulary](https://www.iso.org/standard/63598.html) | Authoritative IT vocabulary reference; official ISO catalogue says the standard was last reviewed and confirmed in 2025 and remains current | Use as a terminology anchor; avoid implying that one standard resolves every disciplinary meaning |
| [NIST CSRC — Information glossary](https://csrc.nist.gov/glossary/term/information) | Shows that information has multiple formal definitions, including broad communication/representation definitions and context-sensitive semantic definitions | Demonstrates why the book must name the context in which a definition is being used |
| [Ackoff (1989), “From Data to Wisdom”](https://faculty.ung.edu/kmelton/documents/datawisdom.pdf) | Classic articulation of the DIKW hierarchy; data as symbols representing properties of objects/events; functional distinction between data and information | Historical conceptual model, not a universally accepted law or mandatory transformation pipeline |
| [Buckland (1991), “Information as Thing”](https://people.ischool.berkeley.edu/~buckland/thing.html) | Distinguishes information-as-process, information-as-knowledge and information-as-thing; includes data and records among things regarded as informative | Information-science perspective; use to explain why categories can overlap |
| [Shannon (1948), “A Mathematical Theory of Communication”](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) | Separates communication-engineering information measures from semantic meaning; information relates to the set/probability of possible messages | Technical information theory, not a definition of semantic or business information |
| [Zins (2007), “Conceptual Approaches for Defining Data, Information, and Knowledge”](https://doi.org/10.1002/asi.20508) | Review of 130 definitions from 45 scholars, demonstrating conceptual diversity | Useful evidence of definitional plurality, not a settled replacement definition |
| [Rowley (2007), “The Wisdom Hierarchy”](https://doi.org/10.1177/0165551506070706) and [Frické (2009), “The Knowledge Pyramid: A Critique”](https://doi.org/10.1177/0165551508094050) | Reviews and critiques the DIKW model and the lack of clarity/consensus around transformation claims | Present DIKW as an influential model with limitations, not a fixed universal ladder |
| [Tredinnick (2025), “Theory and Metatheory in the Nature of Information”](https://doi.org/10.3390/info16090791) | Recent review documents continuing conceptual ambiguity and lack of a single foundational theory of information | Current scholarly review; supports careful qualification rather than pretending the debate is closed |

### D. Manuscript draft v0.1

# Data vs Information

## The difference is context

A system can store millions of values and still fail to answer a simple question: **What do these values actually tell us?**

That question points to the difference between data and information.

**Data are recorded representations of values, observations, events or states. Information is what those data communicate when we interpret them in a particular context and for a particular purpose.**

The two are closely connected, but they are not interchangeable in every situation.

### Start with a transaction

Imagine a row from a bank's transaction system:

| Transaction ID | Amount | Currency | City | Time | Status |
|---|---:|---|---|---|---|
| TXN-1042 | 25,000 | INR | Delhi | 10:35 AM | Completed |

These recorded values are **data**. They describe a transaction, but interpreting them requires us to know what each field means. Is the amount in rupees? Is the time the transaction time or the time it was processed? What does “Completed” mean in this system?

Those definitions, units, time references and business rules provide **context**.

Now ask a question: *Did this completed transaction exceed the bank's configured ₹20,000 review threshold?*

With the field definitions and threshold understood, the same row communicates something more specific: **TXN-1042 is a completed ₹25,000 transaction in Delhi at 10:35 AM, and its amount is above the configured review threshold.**

That interpretation is **information** for the question being asked. It does not mean the transaction is fraudulent. The threshold is a review rule, not proof of wrongdoing.

### Context changes what data can tell us

The same transaction can answer different questions:

- **What was the amount?** ₹25,000.
- **Was it completed?** Yes.
- **Did it exceed the review threshold?** Yes, assuming the configured threshold is ₹20,000.

The recorded values did not change. The question and relevant context changed, so the information we drew from them changed too.

Context can include:

- The meaning of each field and the definitions people agree to use.
- Units, formats, time zones, dates and the period being described.
- The entity, population or business process the data refers to.
- Where the data came from and how it was produced.
- The question being asked and the decision or task the result is meant to support.

This is why a number without a label can be difficult to interpret, while the same number in a well-defined table may be immediately useful. Metadata and schemas help make some of this context explicit; they do not replace the need to understand the question.

### The distinction is about use, not file format

It is tempting to say that data are raw and information is processed. That can be a useful first approximation, but it is too rigid.

Data do not have to be raw. A cleaned table, a calculated total or a machine-generated prediction can still be data for the next system that receives it. And information does not have to be a polished report: a single labelled value can be informative when its meaning and context are understood.

The same item can play both roles. A daily transaction summary may be information for an operations manager. When that summary is stored in a reporting table and passed to another application, it becomes data for that application to process.

So data and information are not necessarily two different substances. The distinction is often **functional**: are we looking at recorded representations, or at what they mean for a particular question and use?

### A useful way to remember it

**Data tell us what has been recorded. Information tells us what those records mean in this situation.**

Keep the context attached. Without definitions, units, timeframes and purpose, a perfectly accurate value can still lead to the wrong interpretation. And adding context does not guarantee truth: the source data may be incomplete, outdated or wrong.

> **Go deeper — two cautions**  
> The familiar Data → Information → Knowledge → Wisdom (DIKW) pyramid is an influential way to discuss how people use recorded observations, but it is not a universal law. The definitions and the idea of a fixed upward transformation have been debated.  
> In information theory, “information” has a more technical meaning related to uncertainty across possible messages. Shannon's theory deliberately separates that engineering measure from the semantic meaning of a message.

**Connect the dots:** Next, explore **Metadata**—the descriptions that help people and systems interpret data consistently. Later, connect this idea to **Data Quality**, because whether data are “good” depends on what they are meant to support.

### E. Visual teaching brief

**Learning objective:** The reader should understand that data are recorded representations and information is their interpreted meaning in context—not simply raw values versus processed output.

**Main visual:** A three-stage horizontal visual: **Recorded data → Context → Answer to a question**. Keep the data row constant. Place context cards around it (field definitions, INR currency, time meaning, completion status, review threshold and intended question). Show two different questions producing two different information statements from the same row.

**Secondary visual:** A loop or role-switch illustration: “A report is information to a person; stored as a table, it is data to the next system.” This prevents a rigid one-way pipeline interpretation.

**Misconceptions to prevent:**

- Do not depict data as meaningless, context-free or always raw.
- Do not imply that processing alone guarantees useful information.
- Do not imply that exceeding a review threshold means fraud.
- Do not draw DIKW as a compulsory natural law.
- Do not confuse semantic meaning with Shannon's mathematical measure of information.

**Cross-links:** `FND-06` Metadata; `FND-08` Schema; `FND-09` Context and Meaning; `DQ-01` Data Quality; later entry on Knowledge/DIKW if selected for the full handbook.

### F. Editorial questions before approval

- Check whether the main title/subtitle should say “data and information” or retain “Data vs Information” for discoverability.
- Decide how much DIKW critique fits on the spread without overwhelming beginners; keep the core explanation primary.
- Verify that the visual distinguishes field-level metadata from wider business context.
- Test with a reader unfamiliar with databases: can they explain why the same row can yield different information for different questions?
- Keep the ₹20,000 threshold clearly identified as an illustrative configured rule, not a statement about a real bank's policy.

**Current decision:** the working definition above is approved for the manuscript draft, subject to normal editorial and reader testing. The philosophical and disciplinary caveat remains visible.


## 13. Blueprint-first production workflow (mandatory)

The pilot uses a gated, model-agnostic workflow to minimise unnecessary image generation and make production reproducible by another AI agent or human collaborator. The approved textual blueprint is the source of truth; artwork is its rendering.

**Sequence:** research dossier → manuscript → page blueprints → human approval → one image per page → page-level QA → two-page PDF → final spread QA → reader and print test.

Do not generate visual artwork while the blueprint is draft or awaiting approval. A two-page concept must be reviewed as a pair before either page is generated. Generate one separate PNG per page. The pilot image canvas is 16:9; it is not a final print trim decision.

### Blueprint approval gate

Approve only when: (a) definitions and claims are source-backed and qualified; (b) each page has one clear learning objective and core message; (c) page roles complement rather than repeat; (d) examples and numbers are consistent; (e) visual composition and reading order are explicit; (f) cross-links are valid; (g) misconceptions and limitations are addressed; (h) no essential content is delegated to the image model to invent. Target ≥85/100 on the project scorecard and no critical technical error. A human must explicitly approve the version.

### Page image gate

Compare the image to the approved blueprint. Check exact text, labels, numbers, arrows, diagram semantics, reading order, legibility, whitespace, overlap/clipping, consistency, accessibility, file dimensions and PNG integrity. Any critical content or technical error fails the page. Do not assemble a PDF containing unapproved images.

### Final spread gate

Check the two pages together for continuity, complementary teaching roles, repetition, consistent example values and cross-references. Confirm the PDF has exactly the approved pages in the right order. Retain the separate original PNGs. Print readiness requires a separate physical-format test.

For the full agent instructions, source-of-truth hierarchy, image prompt template and review-record fields, follow Section 15 of `PROJECT_BIBLE.md`.

## 14. Concept 01 — Data vs Information: textual page blueprint v0.1

**Status: DRAFT — AWAITING HUMAN REVIEW. No image generation is authorised until both page blueprints are approved together.**

**Spread ID:** `FND-SP-01`  
**Concept IDs:** `FND-04` Data; `FND-05` Information  
**Domain:** Foundations of Data and Information  
**Canvas:** two separate 16:9 landscape PNG images for the digital pilot; physical trim remains open.  
**Page roles:** Page 01 = Visual Concept Board; Page 02 = Companion Explanation.  
**Central idea:** Data are recorded representations of values, observations, events or states. Information is data interpreted in context to address a question or purpose. This is a practical data-management framing, not a universal definition across all disciplines.

### 14.1 Spread-level learning objectives

By the end of the spread, the reader should be able to:

1. Explain the practical distinction between data and information.
2. Understand why the same data can support different information for different questions.
3. Identify the role of definitions, units, time, comparison, entity and purpose.
4. Distinguish a recorded observation, an interpretation, an alert and a confirmed fact.
5. Explain why information is not necessarily certain, complete or correct.
6. Recognise how metadata helps establish meaning and context.

**Core memory statement:** “Data is what we record. Information is what we understand from it in a particular context.”

---

### 14.2 Page 01 — Visual Concept Board

**Page ID:** `FND-SP-01-P01`  
**Page title:** *Same data. Different questions. Different information.*  
**Supporting line:** Context helps us understand what recorded data tells us.

**Learning objective:** Show visually that a fixed record can support different interpretations depending on the question and relevant context.

**Core message:** The same record can support different answers, but an answer must never claim more than the available evidence supports.

#### Exact content

**Opening sequence:** `DATA → CONTEXT → QUESTION → INFORMATION`

**Example record — A transaction is recorded:**

| Field | Value |
|---|---|
| Transaction ID | TXN-1042 |
| Amount | ₹25,000 |
| Currency | INR |
| City | Delhi |
| Time | 10:35 AM |
| Status | Completed |

**Question 1 — Is this a large transaction?**  
Context: The illustrative review threshold is ₹20,000.  
Interpretation: **It exceeds the review threshold.**

**Question 2 — Is this unusual for the customer?**  
Context required: The customer's historical transaction pattern.  
Interpretation: **Cannot determine from this record alone.**

**Question 3 — Is this fraud?**  
Context required: Additional evidence, risk indicators and investigation.  
Interpretation: **This record alone cannot establish fraud.**

**Closing takeaway:** *The same record can support different answers. But an answer must never claim more than the available evidence supports.*

#### Visual composition and reading order

Use a clear left-to-right path:

1. Left: a hand-drawn transaction slip containing the six fields above.
2. Middle: contextual clues around it—field meaning, illustrative threshold, customer history and evidence.
3. Right: three separate question branches, each leading to its exact interpretation above.
4. Bottom: the closing takeaway as the strongest memory anchor.

Use three coordinated but distinguishable branch colours. Make “cannot determine” visibly different from a confirmed result. Use a magnifying glass as a symbol of investigation, not certainty. A character such as Sara (analyst) may guide the reader, but should not obscure the record or branches.

#### Must show / must not imply

- Must show that the transaction record remains unchanged across all three questions.
- Must show that different context is needed for different questions.
- Must label ₹20,000 as an illustrative configured review threshold, not a real bank policy.
- Must not imply that crossing the threshold proves fraud or that the customer is suspicious.
- Must not invent customer history or investigation results.
- Must not use a one-way “raw data becomes truth” pipeline.

#### Page 01 quality checks

- Can the central idea be understood at a glance?
- Are the three questions meaningfully different?
- Is the illustrative threshold clearly labelled?
- Is an alert/review condition distinguished from a confirmed finding?
- Does the visual show where more evidence is required?
- Are all transaction values identical to the companion page?

---

### 14.3 Page 02 — Companion Explanation

**Page ID:** `FND-SP-01-P02`  
**Page title:** *What changes when we add context?*  
**Supporting line:** Data and information are closely related, but they emphasise different things.

**Learning objective:** Explain the terms, the role of context, the limits of the distinction and the connection to metadata.

**Core message:** Meaning depends on context, purpose and the evidence available; information is not automatically truth or certainty.

#### Zone A — Understand the terms

**DATA**  
Recorded representations of values, observations, events or states.  
Examples: `25000`, `Delhi`, `10:35 AM`, `Completed`.

**INFORMATION**  
Data interpreted in context to address a particular question or purpose.  
Example: “A completed transaction of ₹25,000 in Delhi.”

Editorial qualification: This is a practical data-management distinction. Disciplines such as information science and information theory use broader or different definitions.

#### Zone B — What does context contribute?

Show five contextual elements around the same transaction:

| Context element | What it tells us |
|---|---|
| Meaning | What does the amount represent? |
| Definition | What does Completed mean? |
| Time | When did the event happen? |
| Comparison | Is ₹25,000 large relative to a baseline? |
| Purpose | What question are we trying to answer? |

Exact explanatory sentence: “A number by itself may be difficult to interpret. Its meaning becomes clearer when we know what it measures, when it was recorded, what it relates to and why we are examining it.”

#### Zone C — Three important distinctions

1. **Data is not always raw or meaningless.** Data can already be structured, labelled, validated or transformed.
2. **Information is not simply processed data.** Processing can change data without necessarily producing a useful answer.
3. **Information is not the same as certainty.** A warning, prediction or interpretation can be useful information without proving that the underlying claim is true.

#### Zone D — Go deeper: two meanings of information

“Information” has different meanings in different disciplines. In everyday data management, we often describe information as data interpreted in context. In information theory, information is treated mathematically in relation to uncertainty across possible messages; Shannon's theory deliberately abstracts away from semantic meaning. Keep this as a small note, not a second technical lesson.

#### Zone E — Connect the dots: Metadata

Use this conceptual illustration, not a mandatory processing pipeline:

- **DATA:** `25000`
- **METADATA:** Amount · INR · Transaction value · Field definition
- **INFORMATION:** A completed transaction of ₹25,000.

Caption: “Metadata helps establish the meaning and context of data.”

Bridge to next concept: **“How does a system know what a field means? That is where Metadata comes in.”**

#### Zone F — Remember it this way

**Data is what we record.**  
**Information is what we understand from it.**

Qualification: “Understanding depends on context, purpose and the evidence available.”

#### Visual composition and reading order

Use four principal visual zones, not six equally weighted panels:

1. Top: side-by-side definitions of Data and Information.
2. Centre: five contextual clues arranged around the recurring transaction slip.
3. Lower left: three misconceptions and their corrections.
4. Lower right: Metadata connection and a compact “Go Deeper” note.
5. Bottom edge: memorable closing statement and next-concept bridge.

Retain the same transaction slip, character, palette, paper texture, line quality and visual symbols from Page 01. Use blue for Data, green for Information and purple for Context/Metadata, but ensure labels and shape also carry meaning so colour is not the only signal.

#### Must show / must not imply

- Must show that data may already be structured or meaningful.
- Must show that information depends on question/purpose and relevant context.
- Must show that metadata helps explain data but is not identical to all context.
- Must show that information may be incomplete, misleading or uncertain.
- Must not depict Data and Information as permanently separate substances or a compulsory one-way pipeline.
- Must not present DIKW as a universal hierarchy; the DIKW pyramid is deliberately omitted from this spread.
- Must not conflate semantic information with Shannon's mathematical treatment.
- Must not call a transaction fraudulent based only on its amount or threshold.

#### Page 02 quality checks

- Does this page explain rather than repeat Page 01?
- Are both definitions concise and properly qualified?
- Are the five context elements understandable to a beginner?
- Are the three misconceptions corrected accurately?
- Is the information-theory note small and non-distracting?
- Is Metadata introduced without attempting to teach its full entry?
- Does the closing sentence accurately capture the central idea?

---

### 14.4 Cross-page consistency rules

- Use the same `TXN-1042` record and exact values on both pages.
- The ₹20,000 threshold appears only as an illustrative review rule; it is not a fraud rule.
- Page 01 demonstrates the central idea; Page 02 explains and qualifies it. Avoid repeating the three question branches in full on Page 02.
- Page 01 should be visually dominant and immediately understandable. Page 02 should be intellectually deeper, not merely another summary infographic.
- Use consistent terms: recorded data, context, question/purpose, interpretation, evidence, metadata.
- Distinguish field-level metadata from wider business context.
- The next concept is Metadata (`FND-06`).

### 14.5 Research and editorial guardrails

The source register and manuscript in Section 12 remain the research basis. Preserve these qualifications:

- Data are not necessarily raw, meaningless or context-free.
- Information is not merely “processed data”; processing alone does not guarantee usefulness.
- The data/information distinction is functional and context-dependent, not an absolute separation.
- Information does not guarantee truth, completeness or certainty.
- DIKW is an influential model, not a universal law; omit the pyramid from these two pages.
- Shannon's mathematical information theory is not the same as semantic/business meaning.
- A report can be information to a person and data to a downstream system.
- A review threshold does not prove fraud.

### 14.6 Blueprint review record

- Blueprint version: `v0.1`
- Status: `DRAFT — AWAITING HUMAN REVIEW`
- Blueprint score: not yet assessed
- Human approval: not yet granted
- Image generation: **HOLD**
- Required next action: review both page specifications together; record requested changes or explicit approval.

---

## 14.7. Concept 01 — Data vs Information: textual page blueprint v0.2

**Status: DRAFT — READY FOR HUMAN REVIEW; NOT APPROVED FOR IMAGE GENERATION.** This revision supersedes v0.1 for production planning. Version 0.1 remains the review baseline above. Both pages are specified and assessed together as one learning experience.

**Spread ID:** `FND-SP-01`  
**Blueprint version:** `v0.2`  
**Concept IDs:** `FND-04` Data; `FND-05` Information  
**Canvas:** two separate 16:9 landscape PNG images for the digital pilot; physical trim remains open.  
**Page roles:** Page 01 = demonstrate the idea; Page 02 = explain and qualify the idea.  
**Recurring example:** Transaction `TXN-1042`, associated with customer `C-208`.  
**Central idea:** Data are recorded representations of values, observations, events or states. Information is data interpreted in context to address a question or purpose. This is a practical data-management framing, not a universal definition across all disciplines.

### 14.7.1. Spread-level learning objectives

By the end of the two-page experience, the reader should be able to:

1. Explain the practical distinction between recorded data and information interpreted for a purpose.
2. Understand why the same record can support different questions and different levels of interpretation.
3. Identify the roles of field meaning, definitions, time, comparison, purpose and evidence.
4. Distinguish a recorded value, a rule-based review result, an unresolved anomaly question and a fraud conclusion.
5. Explain why information is not automatically complete, correct or certain.
6. Explain how metadata helps interpret fields without being the same as all wider context.

**Core memory statement:** “Data is what we record. Information is what we understand from it in a particular context.”

**Teaching contract:** Page 01 must make the idea understandable at a glance through one unchanged record and three questions. Page 02 must deepen understanding through definitions, contextual clues and qualifications; it must not repeat the three branches or become a miniature glossary page.

---

### 14.7.2. Page 01 — Visual Concept Board

**Page ID:** `FND-SP-01-P01`  
**Page title:** *Same data. Different questions. Different information.*  
**Supporting line:** One recorded transaction. Three questions. Different evidence needs.

**Learning objective:** Show that the same unchanged record can be examined for different purposes, and that each answer is limited by the context and evidence available.

**Core message:** The record stays the same; the question determines what we examine and what we can responsibly conclude.

#### Exact approved content

**Small opening cue:** `DATA → CONTEXT → QUESTION → INFORMATION`

This is a compact orientation label, not the main diagram and not a claim that information is produced by a mandatory linear pipeline.

**Transaction record — TXN-1042**

| Field | Value |
|---|---|
| Transaction ID | TXN-1042 |
| Customer ID | C-208 |
| Amount | ₹25,000 |
| Currency | INR |
| City | Delhi |
| Time | 10:35 AM |
| Status | Completed |

Use these values exactly. The transaction is illustrative. Do not invent a date, customer profile, historical transactions, risk score or investigation outcome.

**Question 1 — Does this transaction cross the review threshold?**

- Context: Illustrative configured review threshold = ₹20,000.
- Interpretation: **Yes. ₹25,000 is ₹5,000 above the review threshold.**
- Meaning: This is a rule-based review condition, not a finding of suspicious activity or fraud.

**Question 2 — Is this transaction unusual for customer C-208?**

- Context required: Comparable transaction history for C-208 and a relevant comparison period/baseline.
- Interpretation: **Cannot determine from this record alone.**
- Meaning: A single transaction record does not establish what is normal for this customer.

**Question 3 — Is this transaction fraudulent?**

- Context required: Additional evidence, relevant risk indicators and an investigation.
- Interpretation: **This record alone cannot establish fraud.**
- Meaning: A threshold crossing or unusual pattern may prompt review; neither by itself proves fraud.

**Closing takeaway:** *The record stays the same. The question changes what we can learn—and the evidence limits what we can conclude.*

#### Visual composition and reading order

Use a clear left-to-right composition with four visual stages:

1. **Anchor — transaction slip (left, visually dominant):** Show the complete seven-field record. The amount ₹25,000 should be the most visible value; TXN-1042 and C-208 should remain legible identifiers.
2. **Question branches (centre/right):** Three clearly separated branches, each with a question, the context needed and the exact interpretation above. Keep the transaction slip visually connected to all three branches to reinforce that the record is unchanged.
3. **Evidence distinction:** Make the three outcomes visually distinct:
   - Rule met: a clear “Above threshold” result.
   - Insufficient history: “Cannot determine”.
   - Insufficient evidence for a fraud conclusion: “Not established”.
   Do not use a red warning symbol or alarm imagery that implies the customer is suspicious or guilty.
4. **Takeaway (bottom):** One memorable sentence as the closing anchor. It must not compete with the transaction slip.

The opening sequence is a small label near the title. It must not become a second large visual path.

#### Context cues — distinguish their types

If small annotations are used, label their nature explicitly:

- **Field metadata:** What do Amount and Completed mean?
- **Business rule:** What review threshold is being applied?
- **Historical context:** What is typical for C-208 over a comparable period?
- **Investigative evidence:** What other facts support or contradict a fraud hypothesis?

These are different forms of context and must not be drawn as interchangeable decorative icons.

#### Must show / must not imply

- Must show exactly the same transaction record feeding all three questions.
- Must show that C-208 is the customer associated with TXN-1042.
- Must show that the threshold is illustrative and configured, not a real bank policy.
- Must distinguish a rule-based review condition from an anomaly finding and a fraud conclusion.
- Must show where historical data or additional evidence is required.
- Must not equate “above threshold” with “large”, “unusual”, “suspicious” or “fraudulent”.
- Must not invent C-208's historical behaviour or investigation results.
- Must not depict a one-way “raw data becomes truth” pipeline.
- Must not imply that the record itself changes when the question changes.

#### Page 01 quality checks

- Can a beginner identify the one unchanged record and the three different questions within a few seconds?
- Is the customer association explicit?
- Does the first answer state only that the configured threshold is crossed?
- Are “cannot determine” and “not established” clearly different from a negative finding?
- Is the need for historical context and investigation visible?
- Are all values and labels identical to the companion page?
- Is the visual hierarchy still clear when viewed at phone-screen size?

---

### 14.7.3. Page 02 — Companion Explanation

**Page ID:** `FND-SP-01-P02`  
**Page title:** *What changes when we add context?*  
**Supporting line:** Data and information are closely related, but they emphasise different things.

**Learning objective:** Explain the terms and the role of context, clarify what metadata contributes, and prevent the reader from treating information as certainty.

**Core message:** Data provides recorded representations; context and purpose help us interpret those records as information. Metadata explains fields, but it does not supply every kind of context or evidence.

#### Zone A — Understand the terms

**DATA**  
Recorded representations of values, observations, events or states.

**Examples:** `25000`, `Delhi`, `10:35 AM`, `Completed`.

**INFORMATION**  
Data interpreted in context to address a particular question or purpose.

**Example question:** What transaction was recorded as completed in Delhi?  
**Example information statement:** “A transaction of ₹25,000 INR was recorded as completed in Delhi.”

Editorial qualification: This is a practical data-management distinction. Information science and information theory use broader or different definitions.

Do not imply that the information statement is automatically useful for every purpose or that it proves anything about fraud, customer behaviour or business significance.

#### Zone B — Five contextual clues

Use the same TXN-1042 record as the visual anchor. Show five concise annotations. Keep the distinctions explicit:

| Context element | Exact explanatory prompt |
|---|---|
| Meaning | What does the field represent? |
| Definition | What exactly does the value or status mean under the applicable rules? |
| Time | When was it recorded, and what time period matters to the question? |
| Comparison | Compared with what baseline, group or threshold? |
| Purpose | What question are we trying to answer? |

**Exact explanatory sentence:** “A number by itself may be difficult to interpret. Its meaning becomes clearer when we know what it measures, when it was recorded, what it relates to and why we are examining it.”

Meaning and Definition must not be illustrated as duplicates: “Amount” identifies the measured field; its business definition explains what the amount represents. “Completed” is a status value whose precise operational meaning depends on its definition.

#### Zone C — Three misconceptions, compact treatment

Present these as a small “Do not assume” strip, not three large text panels:

1. **Data ≠ meaningless raw material.** Data may already be structured, labelled, validated or transformed.
2. **Processing ≠ useful information automatically.** Processing can change data without answering a meaningful question.
3. **Information ≠ guaranteed truth.** An interpretation, alert or prediction may be useful while remaining incomplete or uncertain.

Keep the short bold statements visually prominent and the explanations brief.

#### Zone D — Metadata connection

**Purpose:** Introduce the next concept without suggesting that metadata transforms data into information.

Show these as related descriptions of one record, not as a compulsory processing pipeline:

- **RECORDED VALUE:** `25000`
- **FIELD METADATA:** Field = Amount; Currency = INR; Meaning = Transaction value.
- **OTHER RECORD CONTEXT:** Status = Completed; City = Delhi; Time = 10:35 AM.
- **INFORMATION STATEMENT:** “A transaction of ₹25,000 INR was recorded as completed in Delhi.”

**Caption:** “Metadata helps explain what a field means. Wider context and a question help us interpret the record.”

**Bridge to next concept:** “How do systems and people know what a field means? That is where Metadata comes in.”

Do not draw arrows that imply Metadata alone converts the value into the information statement. If arrows are used, use a brace, annotation or relationship line to show descriptive association rather than a transformation step.

#### Zone E — A different lens (small optional note)

“Information” has different meanings in different disciplines. In everyday data management, we often describe information as data interpreted in context. In information theory, information is treated mathematically in relation to uncertainty across possible messages; Shannon's theory deliberately abstracts away from semantic meaning.

Keep this as a small “A different lens” note. No equations, entropy lesson or DIKW pyramid on this spread.

#### Zone F — Remember it this way

**Data is what we record.**  
**Information is what we understand from it.**

Qualification: “Understanding depends on context, purpose and the evidence available.”

#### Visual composition and reading order

Use four principal visual zones, with a clear hierarchy:

1. **Top — definitions:** Two concise, side-by-side Data and Information definitions. These introduce the vocabulary, not a large competing illustration.
2. **Centre — context in action:** The recurring transaction slip surrounded by five compact contextual annotations. This is the main teaching visual and should occupy the greatest visual area.
3. **Lower band — qualifications:** The three “Do not assume” misconceptions in a compact strip. The Metadata connection sits alongside or immediately below this band, but must remain visually distinct.
4. **Footer — memory and bridge:** The closing memory statement, a small “A different lens” note if space permits, and the next-concept Metadata bridge. The Shannon note must never displace the core memory statement.

The page has multiple content components, but only one dominant visual anchor: TXN-1042. Do not render six equally weighted panels.

Retain the same transaction slip, character (if used), palette, paper texture, line quality and visual symbols from Page 01. Use blue for Data, green for Information and purple for Context/Metadata. Labels, shapes and text must carry meaning independently of colour.

#### Must show / must not imply

- Must show that data may already be structured, labelled or meaningful.
- Must show that information is interpreted in relation to a question or purpose.
- Must show that metadata explains fields but is not identical to wider business, historical or investigative context.
- Must show that information may be incomplete, misleading or uncertain.
- Must not depict Data and Information as permanently separate substances.
- Must not depict Metadata as a mandatory transformation stage between Data and Information.
- Must not present DIKW as a universal hierarchy; the DIKW pyramid is deliberately omitted.
- Must not conflate semantic information with Shannon's mathematical treatment.
- Must not imply that the descriptive transaction statement establishes unusual behaviour or fraud.

#### Page 02 quality checks

- Does the page deepen Page 01 rather than repeat its three question branches?
- Can a beginner explain the distinction between a recorded value and an interpreted statement?
- Are Meaning and Definition clearly differentiated?
- Are all five context prompts understandable and useful?
- Are the three misconceptions concise and accurate?
- Is the metadata relationship descriptive rather than transformational?
- Is the Shannon note clearly secondary?
- Does the page have one dominant visual anchor and enough whitespace?

---

### 14.7.4. Two-page teaching experience and spread-level review

The two pages must be judged together, not as independent posters.

**Intended learning journey:**

1. **Page 01 creates the question:** The reader sees one transaction and discovers that different questions require different context and evidence.
2. **Page 02 explains the mechanism:** The reader learns what Data and Information mean in this practical framing and sees five ways context supports interpretation.
3. **Page 02 qualifies the lesson:** The reader learns not to confuse recorded data with meaningless raw material, processing with understanding, or information with certainty.
4. **Page 02 opens the next door:** Metadata is introduced as a way to describe fields, not as a magic conversion step.

**Cross-page consistency rules:**

- Use the same `TXN-1042` record, customer `C-208` and exact values on both pages.
- The illustrative ₹20,000 threshold appears only on Page 01 and only as a configured review rule.
- Page 01 demonstrates different questions and evidence limits; Page 02 explains the conceptual reasons.
- Do not repeat the full three-branch example on Page 02.
- Use consistent terms: recorded data, context, question/purpose, interpretation, evidence and metadata.
- Distinguish field metadata from wider business, historical and investigative context.
- Retain the same character and visual identity across both pages if a character is used.
- The next concept is Metadata (`FND-06`).

**Spread-level acceptance questions:**

- Can a reader explain the central distinction after viewing both pages without reading every small note?
- Does Page 01 create curiosity that Page 02 resolves?
- Does Page 02 add explanatory depth rather than merely restating Page 01?
- Is the transaction record a coherent thread rather than a distracting banking example?
- Does the spread avoid suggesting that context or metadata guarantees truth?
- Is the amount of text appropriate for two landscape pages and readable at intended display size?

### 14.7.5. Research and editorial guardrails

Preserve these qualifications:

- Data are not necessarily raw, meaningless or context-free.
- Information is not merely “processed data”; processing alone does not guarantee usefulness.
- The data/information distinction is functional and context-dependent, not an absolute separation.
- Information does not guarantee truth, completeness or certainty.
- Metadata helps explain fields; it is not a substitute for business context, historical baselines or investigative evidence.
- DIKW is an influential model, not a universal law; omit the pyramid from these two pages.
- Shannon's mathematical information theory is not the same as semantic/business meaning.
- A report can be information to a person and data to a downstream system.
- A review threshold does not prove fraud.

The source register and manuscript in Section 12 remain the research basis. Any substantive change to claims must be checked against those sources before approval.

### 14.7.6. Blueprint v0.2 review record

- Blueprint version: `v0.2`
- Supersedes for production planning: `v0.1`
- Status: `DRAFT — READY FOR HUMAN REVIEW`
- Provisional blueprint score: **91/100**
- Technical accuracy: 24/25
- Clarity: 18/20
- Visual teaching effectiveness: 17/20
- Conceptual completeness: 14/15
- Practical relevance: 9/10
- Writing quality: 4/5
- Cross-reference consistency: 5/5
- Human approval: **NOT YET GRANTED**
- Image generation: **HOLD**
- Required next action: human review of both pages as one teaching experience; request changes or explicitly approve v0.2.

**Why the score is provisional:** The specification is materially clearer and more visually disciplined than v0.1, but the score cannot validate actual handwriting legibility, page density, visual hierarchy or reader comprehension. Those require a rendered prototype and reader test after approval. A score is not an approval.

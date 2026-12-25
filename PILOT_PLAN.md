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

## 12. Blueprint-first production workflow (mandatory)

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

## 13. Topic files and pilot register

Each editorial spread has one topic file under `pilot/`. That file is the single source of truth for the topic's research dossier, source register, manuscript, textual page blueprints, review history, approval record and production status. Do not duplicate those details here.

| # | Spread | Canonical concept IDs | Topic file | Current status |
|---:|---|---|---|---|
| 1 | Data vs Information | `FND-04`, `FND-05` | [`FND-SP-01-data-vs-information.md`](pilot/FND-SP-01-data-vs-information.md) | Blueprint v0.2 drafted; awaiting human approval; image generation on hold |
| 2 | Metadata | `FND-06` | `pilot/` topic file to be created | Not started |
| 3 | SQL | `DE-05` | `pilot/` topic file to be created | Not started |
| 4 | ETL vs ELT | `DE-06`, `DE-07` | `pilot/` topic file to be created | Not started |
| 5 | Data Mesh | `DA-06` | `pilot/` topic file to be created | Not started |
| 6 | Data Quality | `DQ-01` | `pilot/` topic file to be created | Not started |
| 7 | Correlation vs Causation | `STAT-02`, `STAT-03` | `pilot/` topic file to be created | Not started |
| 8 | Overfitting | `ML-04` | `pilot/` topic file to be created | Not started |
| 9 | Embeddings | `ML-06` | `pilot/` topic file to be created | Not started |
| 10 | Transformer and Attention | `GEN-03`, `GEN-02` | `pilot/` topic file to be created | Not started |
| 11 | Retrieval-Augmented Generation (RAG) | `GEN-07` | `pilot/` topic file to be created | Not started |
| 12 | AI Agent | `AG-01` | `pilot/` topic file to be created | Not started |

**File naming:** `<SPREAD-ID>-<short-topic-name>.md`. One file per editorial spread, even when a spread teaches multiple canonical concept nodes. Add a topic file when work on that spread begins; do not create empty placeholder files for all future topics.

**Topic-file template:** identity and status; research dossier and source register; editorial intent; manuscript; page-by-page textual blueprint; spread-level teaching review; quality score and findings; human approval record; production and asset references. Keep version history in the same topic file unless a later production need justifies a separate asset directory.


## 14. Low-effort AI-assisted execution protocol

This protocol turns the pilot workflow into a repeatable production loop. The detailed global rules live in Section 16 of PROJECT_BIBLE.md; the concept graph and dependency rules live in Section 18 of KNOWLEDGE_ARCHITECTURE.md.

### 14.1 One topic, one working record

When a topic begins, create its file from templates/TOPIC_TEMPLATE.md. Do not create empty files for future topics. The topic file holds the research, claim evidence, first-principles explanation, manuscript, page blueprints, reviews, approvals and asset references. Keep the pilot register here concise: IDs, links and status only.

### 14.2 Smallest useful batch

Work one spread at a time. Do not research all twelve topics deeply before validating the production method. For each spread, prepare a compact decision packet for human review:
- What the concept is and why it matters.
- Essential/helpful prerequisites and downstream concepts.
- Three to seven key claims with source evidence and uncertainty.
- The first-principles explanation and one worked example.
- The proposed teaching journey and page roles.
- Open questions, risks and decisions needed from the author.

AI should do the preparation and comparison. The author should decide the conceptual framing, examples, trade-offs and approval.

### 14.3 Definition of ready by stage

| Stage | Entry condition | Exit condition |
|---|---|---|
| Research | Canonical IDs and scope identified | Source register and claim matrix complete enough to support the explanation |
| Explanation | Research reviewed | Problem, need, mental model, mechanism, example and limits are coherent |
| Manuscript | Explanation accepted | Reader-facing text is clear, technically sound and connected to prerequisites |
| Blueprint | Manuscript stable | Every page has exact content, visual semantics, reading order and QA checks |
| Image generation | Blueprint explicitly approved by human | One 16:9 landscape image per page generated from approved specification |
| Page QA | Page image exists | Content, technical relationships, text, legibility and file checks pass |
| Spread release | All page images pass | Pair reviewed together; assets, references and status updated |

A high score, model-generated approval or prior approval of another version cannot satisfy a human approval gate.

### 14.4 AI completion report

After any repository task, the assistant/agent reports only:
1. Files created or changed, with links.
2. The key decisions or records updated.
3. Validation performed and its result.
4. Remaining human decisions or blockers.
5. The single next recommended action.

The report must distinguish proposed content from accepted decisions and draft status from approval.

### 14.5 Keep the operating system small

Do not add agents, plugins, databases, dashboards or scripts merely because they are available. First use the topic template, the concept graph and the repeatable task contract. Add automation only when the same manual check repeatedly causes delay or defects. The success metric is human hours per accepted, reader-tested spread, not number of generated assets.


---

## 13. Production System v2.0 — concept-first pilot rules

This section supersedes earlier spread-first assumptions where they conflict. The pilot remains a test of the same knowledge architecture; its editorial unit is the canonical concept and its page(s), not a bundled spread.

### 13.1 What changes and what does not
**Unchanged:** nine domains; canonical concept inventory and stable IDs; essential/helpful prerequisite relationships and validated acyclic graph; 12 pilot topic areas and completed research; conceptual backbone.
**Changed:** one canonical concept per page; further parts only for genuine complexity; separately teach distinct concepts previously bundled for comparison; mandatory adult-oriented hand-drawn visual identity; individual blueprint, approval, asset and QA for each page.

### 13.2 Updated pilot register interpretation
The existing 12 pilot rows remain topic clusters for research planning, not a promise that each row becomes one spread or one page. Count canonical concepts and page treatments separately.
- FND-04 Data → dedicated concept page.
- FND-05 Information → dedicated concept page.
- FND-09 Context and Meaning → prerequisite foundation introduced only as needed; not a third primary page in this pilot.
- FND-06 Metadata → forward reference only.
- TXN-1042 / C-208 remains an illustrative example, but the former three-question threshold/fraud composition is no longer the dominant page design.

### 13.3 Concept-first workflow
1. Select a canonical concept and confirm scope/dependencies.
2. Use one page by default; justify every additional part by conceptual complexity.
3. Research and draft the concept explanation.
4. Define one learning outcome, memory statement and dominant visual teaching device per page.
5. Write the exact page blueprint and hand-drawn visual brief.
6. Obtain explicit human blueprint approval.
7. Produce one page image, using editable text/diagram overlays where needed.
8. Review the image against the approved blueprint and visual contract.
9. For multi-page concepts, review progression and non-repetition.
10. Update topic file, pilot register and README only when gates pass.

### 13.4 First visual prototype acceptance
The first image from the second ChatGPT account is a candidate, not an accepted asset. It must teach only Data (FND-04) or only Information (FND-05); look unmistakably hand-drawn, not corporate/slide/card-based; follow exact approved content; have one dominant teaching illustration and clear reading path; preserve technical text and numbers or leave editable reconstruction space; and pass independent conceptual, visual and legibility review. Submit the original image, exact prompt, page ID and editable source if available. Do not place it in the accepted-assets location before review.

# Pilot Plan — The Visual Handbook of Data & AI

**Status:** Pilot scope defined; concept graph validation in progress.  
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

In addition, test at least one **Quick Decode** (one page) and one **Deep Dive** (approximately four pages). The pilot page count may change to accommodate these tests; do not force a 24-page target if it harms the experiment.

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
| 1. Graph validation | Confirm 16 nodes, aliases, support concepts, dependencies and no prerequisite cycles | [IN PROGRESS] | Dependency map reviewed and approved in `KNOWLEDGE_ARCHITECTURE.md` |
| 2. Research | Complete source-backed dossiers for all 12 spreads | [NOT STARTED] | Definitions, mechanisms, examples, limits and claims have adequate sources |
| 3. Writing | Draft and edit the 12 spreads; add cross-references | [NOT STARTED] | Beginner and practitioner editorial checks pass |
| 4. Visual briefs | Define learning objective, diagram type, visual order, labels and misconception checks | [NOT STARTED] | Each visual has a clear teaching purpose and accurate content |
| 5. Templates | Prototype Quick Decode, Concept Spread and Deep Dive | [NOT STARTED] | Typography, density and hierarchy work at actual print size |
| 6. Assembly | Produce complete pilot pages and exports | [NOT STARTED] | All spreads are coherent, navigable and technically consistent |
| 7. Reader testing | Test with beginner and practitioner readers | [NOT STARTED] | Feedback and comprehension observations are documented |
| 8. Revision and decision | Score the pilot, revise and decide whether to scale | [NOT STARTED] | Score target reached and major issues resolved |

## 6. Visual brief template

For each spread, answer:

- **Learning objective:** What should the reader understand after seeing this page?
- **Main visual:** What diagram, comparison, process or scene will teach it best?
- **Visual sequence:** What should the reader look at first, second and third?
- **Exact elements:** Which labels, arrows, values, components or relationships must be technically precise?
- **Misconception to prevent:** What might a reader infer incorrectly from the visual?
- **Cross-links:** Which earlier/later concepts should be signposted?
- **Production method:** Editable vector/diagram for exact technical content; generated art only where creative illustration is appropriate.
- **Print check:** Can the labels, contrast and reading hierarchy be understood at final size and in grayscale?

## 7. Examples and consistency

Use the fictional Everyday Bank where banking makes an idea tangible. Reusable transaction:

- Transaction: `TXN-1042`
- Customer: `C-208`
- Amount: ₹25,000 INR
- Location: Delhi
- Time: 10:35 AM
- Status: Completed

Do not imply that an unusual transaction is confirmed fraud. Keep prediction, decision, action and outcome separate. Use healthcare, agriculture, transport, education, retail and other settings when more suitable.

## 8. Evaluation scorecard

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

## 9. What not to do during the pilot

- Do not write hundreds of entries before the pilot validates the teaching method.
- Do not treat every jargon term as an equally important concept.
- Do not merge distinct concepts merely because they share a spread.
- Do not produce final artwork before the manuscript and visual brief are stable.
- Do not let trending terminology set the architecture.
- Do not claim graph validation until dependencies, duplicates and prerequisite cycles have been checked.
- Do not treat the provisional page count as a target that content must be forced to meet.

## 10. Pilot completion and scale-up decision

Proceed to handbook-scale production only when:

- The concept-first method works across foundational, engineering, analytics and AI topics.
- The learning and reference paths both work.
- Quick Decode, Concept Spread and Deep Dive have distinct useful roles.
- Readers understand the explanations and visuals.
- The visual system is repeatable without becoming monotonous.
- Sources and technical review are manageable at scale.
- The scorecard target is met and no serious technical issue remains.

**Next action:** complete Phase 1 graph validation. Then create the first research dossier for **Data vs Information** and update the README as each phase changes status.

# Context Handoff — The Visual Handbook of Data & AI

Use this file to restore the project's current context in a new conversation or with a collaborator. `README.md` is the master status tracker and should always be checked first.

## 1. Project identity

- **Author:** Ankit Rathi
- **Brand:** From Data To Decisions
- **Working title:** The Visual Handbook of Data & AI
- **Provisional subtitle:** Concepts, Jargons, Technologies, Frameworks and Buzzwords Explained
- **Tagline:** Understand the language. Visualise the concepts. Decode the technology.

The title and subtitle are provisional. The selected product direction is a hybrid visual handbook: the accessibility of a visual dictionary, the depth of a conceptual textbook and the utility of a professional reference handbook.

## 2. Product promise and audience

Create a large-format, full-colour illustrated book for beginners, students, professionals, managers and technology enthusiasts. Hardcover remains preferred, subject to print feasibility. A reader should be able to open almost any page to decode a term, while also following connected concepts to build holistic understanding.

**Working orientation: landscape.** Use A-series landscape proportions (~1.414:1) as the first design baseline (A4 297 × 210 mm; A3 420 × 297 mm). Prototype a physical A4-landscape page and binding dummy before locking the actual trim. Do not use 16:9 as the default physical page ratio. Around 400 pages is a planning estimate, not a fixed target. The visual direction is an original, adult-oriented hand-drawn visual-note system inspired by the one-topic-per-page, A3/poster-style approach of Meiosis Publications, but with more explanatory depth, technical precision and whitespace; do not copy their trade dress or layouts.

## 3. Governing principles

1. Concepts build on concepts; entries must not become isolated definitions.
2. Explain the problem and idea before jargon, acronyms and buzzwords.
3. Prioritise durable principles, then connect them to current technologies and industry language.
4. Explain mechanisms, examples, assumptions, limitations and trade-offs.
5. Support progressive depth for beginners and practitioners.
6. Use visuals to teach, not decorate.
7. Treat AI as a production aid, not the source of truth; human technical and editorial review is required.

The conceptual backbone is:

**Reality → Representation → Evidence → Intelligence → Decision → Action → Outcome → Learning**

## 4. Repository structure — five root files plus topic-based pilot records

- `README.md` — end-to-end roadmap, current status and next action.
- `PROJECT_BIBLE.md` — product, audience, editorial standards, visual identity and quality rules.
- `KNOWLEDGE_ARCHITECTURE.md` — nine domains, concept types, graph relationships, navigation and pilot nodes.
- `PILOT_PLAN.md` — pilot-wide scope, topic register, writing/validation workflow and milestones.
- `pilot/<spread-id>-<topic>.md` — one source-of-truth file per editorial spread, holding research, sources, manuscript, page blueprints, reviews and approval history.
- `CONTEXT_HANDOFF.md` — this portable summary.

Keep exactly five governance/architecture Markdown files at the repository root. Create one topic Markdown file under `pilot/` per editorial spread when work begins. Do not create separate files for conversations, revisions or individual concept nodes; retain version history in the topic file.

## 5. Knowledge architecture

There are nine navigation domains:

1. Foundations of Data and Information.
2. Computing and Software Foundations.
3. Data Engineering and Platforms.
4. Data Architecture, Governance and Management.
5. Analytics, Statistics and Decision Science.
6. Machine Learning.
7. Generative AI and Foundation Models.
8. Agentic Systems and AI Applications.
9. Trust, Risk and Responsible Use.

Domains are homes, not silos. Each concept should have one primary domain and meaningful cross-links. The graph uses a lightweight concept record and typed relationships. Prerequisite links are directed and should form an acyclic graph; semantic links may be bidirectional or cyclic.

The pilot has **12 editorial spreads and 16 canonical concept nodes**. Some spreads compare two distinct concepts, so do not count a spread as a single concept. The architecture file contains the node list and dependency hypotheses.

## 6. Product and production choices

- Formats: Quick Decode (~1 landscape page), Visual Concept Board (~1 landscape page), Concept Spread (~2 landscape pages), Deep Dive (~4 landscape pages), Concept Cluster (~4–8 landscape pages); lengths are flexible.
- Example environment: Everyday Bank, with Maya (customer), Arjun (operations), Sara (analyst), Ravi (data engineer) and Alex (AI engineer). Use other industries when appropriate.
- Reusable transaction: `TXN-1042`, Customer `C-208`, ₹25,000 INR, Delhi, 10:35 AM, Completed.
- Visuals: use editable vector tools/live text for exact labels, charts, architecture and technical diagrams; generated artwork only for suitable creative illustrations. Build sketch-note pages in layers rather than relying on generated text.
- Page design: landscape A-series proportion as working canvas; each page should have a clear reading path. A two-page spread must not put critical information in the gutter.
- No final artwork before the concept and visual brief are stable. Printer, binding and trim feasibility must be checked before templates are locked.

## 7. Current status — 23 December 2026

**Pilot graph validated; Concept 01 researched and manuscript-drafted; textual page blueprint v0.2 created and awaiting human approval (provisional score 91/100).** The pilot has 16 canonical concept nodes, 34 supporting concepts and 50 essential/helpful prerequisite links; the prerequisite graph passed an acyclic check. `pilot/FND-SP-01-data-vs-information.md` contains the migrated Concept 01 research dossier, source register, manuscript draft v0.1, visual teaching brief and complete two-page textual blueprints v0.1 and v0.2. `PILOT_PLAN.md` is now the pilot-wide register and workflow document. No image generation is currently authorised.

**Agreed workflow:** research → manuscript → textual page blueprint → explicit human approval → one separate image per page → page-level visual QA → two-page PDF → final spread QA → reader/print test. The pilot images use separate 16:9 landscape PNG canvases. This is not the final physical book trim; print ratio, resolution, binding and printer feasibility remain open.

The README is the authoritative roadmap. Do not infer progress beyond its statuses.

## 8. Next actions

1. Review both Concept 01 page blueprints together in `pilot/FND-SP-01-data-vs-information.md`.
2. Request revisions or explicitly approve blueprint v0.2; do not generate images before approval.
3. After approval, generate Page 01 and Page 02 separately using the reusable instructions in `PROJECT_BIBLE.md`.
4. Review each PNG line-by-line against its approved blueprint; fix text, diagram, legibility and consistency defects.
5. Assemble only approved PNGs into a two-page PDF and run final spread QA.
6. Test reader comprehension and actual-size print feasibility before treating the format as a reusable template.
7. Only after Concept 01 passes, proceed to Concept 02: Metadata.
8. Update `README.md` status and relevant project files after each accepted milestone.

## 9. Editorial guardrails to preserve

- Data is not necessarily meaningless; context and interpretation matter.
- Metadata is broader than schema; schema describes structure and constraints.
- SQL is a language, not a database.
- ETL and ELT differ in transformation placement/timing; real systems may combine both.
- Data Mesh is a sociotechnical approach, not a product or database.
- Data quality is fitness for a stated use, not an absolute score.
- Correlation does not by itself establish causation.
- Overfitting, data leakage and distribution shift are distinct problems.
- A vector is not automatically an embedding; geometric similarity is not guaranteed human semantic equivalence.
- Attention is a mechanism; Transformer is an architecture.
- RAG uses retrieval and generation; vector search is one possible retrieval method, not a requirement in every design.
- Agent definitions vary; distinguish agentic behaviour from fixed workflows and simple tool calls.
- MCP is a protocol/interface topic, not another name for agents or tool use.
- Keep prediction, decision, action and outcome distinct.

## 10. How a collaborator or assistant should proceed

1. Read `README.md` first and continue from its current active phase.
2. Read the relevant sections of `PROJECT_BIBLE.md`, `KNOWLEDGE_ARCHITECTURE.md` and `PILOT_PLAN.md` before making changes.
3. Preserve the concept-first, connected and timeless teaching principles.
4. Distinguish established decisions from working hypotheses and open questions.
5. Do not re-open settled decisions without evidence from the pilot.
6. Keep five root-level governance/architecture Markdown files and one topic file per editorial spread under `pilot/`; avoid unnecessary files and directories.
7. Do not claim a graph, source dossier or pilot is validated until its stated exit criteria are met.


## 11. Portable instructions for a different AI agent

The agent must not rely on prior chat history. Read `README.md` first, then consult `PROJECT_BIBLE.md`, `KNOWLEDGE_ARCHITECTURE.md` and `PILOT_PLAN.md`. The project files contain the governing decisions, the knowledge graph and the current page blueprint.

- Keep five governance/architecture Markdown files at the root and one topic file per editorial spread under `pilot/`; retain version history inside each topic file.
- `PROJECT_BIBLE.md` Section 15 is the production contract: source-of-truth hierarchy, blueprint fields, approval gates, image prompt template, page QA and spread QA. Follow it exactly.
- `pilot/FND-SP-01-data-vs-information.md` is the source of truth for Concept 01; it retains the complete research/manuscript history and both blueprint versions. Blueprint v0.2 is current and awaits explicit human approval; v0.1 remains the review baseline. Version 0.2 has a provisional 91/100 review score but awaits explicit human approval. Image generation remains on hold.
- Never silently modify approved wording or invent facts while generating images.
- Generate one 16:9 PNG per page only after explicit human approval. 16:9 is the pilot image canvas, not the physical print trim.
- Do not assemble a PDF until every page image is individually approved. Preserve the PNGs as source assets.
- Keep research claims source-backed and flag disagreements or uncertainty. Never fabricate references.
- Update README status only when the relevant exit criteria are actually met.
- State clearly whether changes were made to local files, the ChatGPT Library or remote GitHub. Never claim a GitHub push without a successful authenticated Git operation.

## 12. AI-assisted operating system and working rules

The repository is intended to be a lightweight, model-agnostic publishing system. The author owns conceptual direction, first-principles understanding, teaching choices and approvals. AI performs repeatable research preparation, drafting, dependency analysis, blueprint preparation, independent critique, visual-production support, QA and repository housekeeping.

- Read PROJECT_BIBLE.md Section 16 for AI roles, task contracts, first-principles teaching test, 16:9 visual output contract and minimum useful automation.
- Read KNOWLEDGE_ARCHITECTURE.md Section 18 before changing concept IDs, prerequisites, relationships or production readiness.
- Start each new spread from templates/TOPIC_TEMPLATE.md. Create a topic file only when work begins; never create empty placeholders.
- Keep one canonical concept ID per concept; a spread may teach multiple concept nodes.
- Distinguish essential from helpful prerequisites. Validate the prerequisite graph as a DAG and review downstream impacts after any edge change.
- The author must explicitly approve the current blueprint version before image generation. Scores and AI recommendations do not replace approval.
- Produce one separate 16:9 landscape image per page for the digital visual master. This is not a locked print trim. Meiosis Publications is a visual-learning reference only; create original layouts and artwork.
- Prefer editable/vector layout for exact labels, text, formulas, numbers, arrows and technical diagrams. AI artwork must not be treated as the technical source of truth.
- Keep the workflow lean: one spread at a time, one concise decision packet per human review, and automate recurring checks before introducing agent orchestration.



---

## 13. Production System v2.0 — current authoritative instructions

**Effective date:** 25 December 2026. This section supersedes earlier spread-first, companion-page or generic infographic instructions.

### Editorial model
- Preserve the nine domains, canonical concept IDs and validated prerequisite graph.
- Contents hierarchy: Domain → canonical concept → page/part.
- One canonical concept per page, one learning outcome and one memory statement.
- One page by default. Multiple pages only for genuine complexity; label Concept — Part I / Part II and retain the same concept ID.
- Supporting concepts may be referenced but not taught as equal primary lessons on the page.

### Mandatory visual identity
Original adult-oriented hand-drawn sketch notes / illustrated field guide: organic pencil/fineliner/marker lines, explanatory illustrations, hand-lettered headings and annotations, warm paper, restrained pastels, dark ink and generous whitespace. Reject corporate infographics, dashboards, slide layouts, repeated rounded cards, rigid grids, decorative doodle clutter and childish clip art. Exact technical text, labels, numbers, code, formulas and diagram semantics must be editable or proofread.

### Pilot
FND-04 Data and FND-05 Information remain distinct concepts and receive separate pages. FND-09 Context and Meaning remains an essential foundation for Information and may be introduced as supporting context; it is not a third primary page. FND-06 Metadata is a forward reference only. The v0.3 two-page specification and its 24 December 2026 approval remain historical. v0.4 is a new draft, not yet author-approved; image generation is HOLD until explicit approval. Do not reuse the old three-question infographic as the page layout.

### Next action
After v0.4 approval, generate one candidate for FND-SP-01-P01 (Data) using the second ChatGPT account. Submit original image, exact prompt, page ID and editable source here for review. Do not generate Page 02 until Page 01 passes review and the author confirms the visual direction.

### Repository discipline
Read README first. The topic file remains the single source of truth for research, manuscript, all page blueprints, reviews, approvals and asset records. Keep versions inline; no separate per-page/per-version Markdown files. Work on a branch and use a pull request; do not change main directly.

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

## 4. Repository structure — keep five Markdown files

- `README.md` — end-to-end roadmap, current status and next action.
- `PROJECT_BIBLE.md` — product, audience, editorial standards, visual identity and quality rules.
- `KNOWLEDGE_ARCHITECTURE.md` — nine domains, concept types, graph relationships, navigation and pilot nodes.
- `PILOT_PLAN.md` — 12-spread pilot, research dossier, writing and validation workflow.
- `CONTEXT_HANDOFF.md` — this portable summary.

Do not add a new Markdown file for each conversation or concept by default. Update these five core files. Add separate working assets only when the pilot needs them.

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

**Pilot graph validated; first concept researched and drafted; landscape visual direction adopted as the working baseline.** Product direction, editorial/visual constitution, nine-domain coverage map, graph rules and pilot scope are documented. The 16 pilot nodes and 34 supporting concepts have been reviewed; 50 prerequisite links are labelled essential/helpful and the prerequisite subgraph is acyclic. `PILOT_PLAN.md` now contains the Data vs Information research dossier, source register, manuscript draft v0.1 and visual teaching brief. The draft still needs editorial and reader review; the other 11 spreads remain unresearched.

The README is the authoritative roadmap. Do not infer progress beyond the statuses recorded there.

## 8. Next actions

1. Review the Data vs Information research dossier and manuscript v0.1 in `PILOT_PLAN.md`.
2. Refine the example, wording and caveats; do not remove the context-dependent nature of the distinction.
3. Finalise the visual teaching brief and test the spread with a beginner reader.
4. Prototype Data vs Information as an A-series landscape visual board and two-page spread; check legibility, gutter, page density and physical handling.
5. Confirm a feasible printer/binding route before locking the trim size; then refine the page template.
6. Proceed to Concept 02: Metadata, using the same research and manuscript template.
5. Update `README.md` status and the graph only when actual progress or a justified dependency change occurs.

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
6. Keep the repository to five core Markdown files; update existing files.
7. Do not claim a graph, source dossier or pilot is validated until its stated exit criteria are met.

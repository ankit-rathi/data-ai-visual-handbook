# The Visual Handbook of Data & AI

**From Data To Decisions**  
*Understand the language. Visualise the concepts. Decode the technology.*

> Working title and subtitle are provisional. This repository is the working source of truth for the book's direction, knowledge structure and production plan.

## What we are building

An illustrated, concept-first visual handbook that helps beginners, students, professionals, managers and technology enthusiasts understand the ideas behind Data and AI—and decode the terminology used to discuss them.

The product combines:

- The accessibility and browseability of a visual dictionary.
- The conceptual depth of a textbook.
- The practical utility of a professional reference handbook.

A reader should be able to open almost any page and understand a topic. They should also be able to follow prerequisites and cross-references to build a connected understanding.

## The principles that guide every decision

1. **Concepts build on concepts.** The book is a connected knowledge system, not a pile of isolated definitions.
2. **Concept before jargon.** Explain the problem and underlying idea before its acronym, technical label or buzzword.
3. **Timeless first, current second.** Teach durable principles, then connect them to current tools, technologies and industry language.
4. **Mechanism, not just meaning.** Explain how something works and why it exists.
5. **Progressive depth.** Make the central idea accessible without making the technical explanation superficial.
6. **Visuals teach.** Every visual must clarify, compare, organise or aid memory.
7. **Be intellectually honest.** Distinguish facts, assumptions, trade-offs, evolving practice and marketing claims.

The conceptual backbone is:

**Reality → Representation → Evidence → Intelligence → Decision → Action → Outcome → Learning**

## Repository map — five core files plus topic-based pilot records

| File | Purpose | Update it when… |
|---|---|---|
| [`README.md`](README.md) | Master roadmap, status, next action and repository navigation | Any milestone changes status or the working focus moves |
| [`PROJECT_BIBLE.md`](PROJECT_BIBLE.md) | Product vision, audience, editorial rules, visual identity, production and QA standards | A product, design or editorial decision changes |
| [`KNOWLEDGE_ARCHITECTURE.md`](KNOWLEDGE_ARCHITECTURE.md) | Nine domains, concept model, relationships, terminology, learning paths and graph rules | A concept is added, merged, split, moved or redefined |
| [`PILOT_PLAN.md`](PILOT_PLAN.md) | Pilot-wide scope, topic register, workflow, milestones and acceptance criteria | Pilot-wide progress or a test changes |
| `pilot/*.md` | One source-of-truth file per editorial spread: research, manuscript, page blueprints, review and approval history | Work on an individual topic progresses |
| [`templates/TOPIC_TEMPLATE.md`](templates/TOPIC_TEMPLATE.md) | Reusable starting structure for a new spread; copy only when topic work begins | The topic workflow or required fields change |
| [`CONTEXT_HANDOFF.md`](CONTEXT_HANDOFF.md) | Portable project context for a new conversation or collaborator | The project state or key decisions change materially |

**Repository rule:** keep exactly five governance/architecture Markdown files at the root. Store one Markdown source-of-truth file per editorial spread in `pilot/`. Do not create a file for every discussion or version; preserve topic version history in its topic file. Add asset directories only when production requires them.


## AI-assisted operating system

The repository is designed to keep author effort focused on intellectual work and approval while AI handles repeatable preparation and quality checks. The model-agnostic operating contract is in [PROJECT_BIBLE.md, Section 16](PROJECT_BIBLE.md); dependency and graph rules are in [KNOWLEDGE_ARCHITECTURE.md, Section 18](KNOWLEDGE_ARCHITECTURE.md). Start each new spread from [templates/TOPIC_TEMPLATE.md](templates/TOPIC_TEMPLATE.md).

**Working rule:** one spread at a time; one canonical topic record; explicit prerequisite review; first-principles explanation before jargon; human blueprint approval before image generation; one separate 16:9 landscape visual image per page. The 16:9 canvas is for digital artwork, not a locked physical trim. Meiosis Publications informs the visual-learning ambition, not the book's original layouts or artwork.

## Current project status

**Overall status: PILOT GRAPH VALIDATED — PRODUCTION SYSTEM v2.0 DRAFTED; CONCEPT 01 BLUEPRINT v0.4 AWAITING AUTHOR APPROVAL.**

The product direction, editorial constitution, nine-domain coverage map and pilot scope are defined. The pilot graph contains 16 canonical pilot concepts and 34 supporting concepts; 50 directed prerequisite links are classified as essential or helpful and the prerequisite graph passed an acyclic check. Concept 01, Data vs Information, has a migrated research dossier, manuscript draft v0.1, visual teaching brief and two-page textual blueprints v0.1 and v0.2 in its dedicated topic file. The agreed production method is blueprint-first: research and write, specify each page in text, approve the blueprint, generate one sketch-note image per page, review each image against the approved text, then assemble the approved images into a PDF. The v0.3 approval remains historical; v0.4 is a new draft and image generation is on hold pending author approval. The current visual asset prototype uses 16:9 image canvases; this is a digital/master-artwork choice, not a locked physical book trim. Landscape print dimensions, page adaptation, binding and printer feasibility remain open until a physical dummy is tested.

### Status key

- <code>[DONE]</code> Completed to the agreed working standard.
- <code>[IN PROGRESS]</code> Work has started but acceptance criteria are not yet met.
- <code>[NEXT]</code> The next active work package.
- <code>[NOT STARTED]</code> Not yet begun.
- <code>[HOLD]</code> Deliberately deferred until a dependency is met.

### Format decision — working baseline

**Landscape is the preferred direction.** Meiosis Publications' official product pages describe chapterwise mind maps on one A3/poster-style page; current examples show landscape visual boards. The listed product dimensions vary (including 36 × 27 cm and 45 × 32 cm), so use the A-series landscape proportion as a design reference rather than assuming every product has one identical trim. A3/A4 landscape is about 1.414:1; this is notably less panoramic than a 16:9 slide. See the [Meiosis NEET mind-map sample](https://meiosispublications.com/products/neet-ug-mind-maps-biology-class-11) and [CBSE Class 10 mind-map format](https://meiosispublications.com/products/cbse-class-10-mathematics-mind-maps).

For the current digital pilot, each visual page is a separate 16:9 PNG image. This is an image-generation/master-artwork canvas choice, not a claim that the final physical book page should be 16:9. The final physical trim is **not yet locked**. The preferred hardcover plus large landscape page may require custom/short-run printing. KDP's published hardcover sizes are portrait-oriented, and IngramSpark's listed hardcover range is a production constraint; verify a specific printer and binding before investing in final layouts. See [KDP trim-size guidance](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6) and [IngramSpark trim sizes](https://www.ingramspark.com/plan-your-book/print/trim-sizes).

## End-to-end project roadmap

Update the status in this table as work progresses. A phase is not complete because it has been discussed; it is complete when its exit condition is met.

| # | Phase and key work | Current status | Exit condition / deliverable |
|---:|---|---|---|
| 0 | **Project setup:** establish the five root governance files and topic-based pilot structure | [DONE] | Five root core files plus the `pilot/` topic-file pattern are present and navigable |
| 1 | **Product direction:** define audience, promise, format and positioning | [DONE — WORKING] | One agreed product proposition; title, trim and page count remain provisional |
| 2 | **Editorial and visual constitution:** define concept-first rules, writing voice, visual identity and QA | [DONE — WORKING] | `PROJECT_BIBLE.md` contains the model-agnostic production protocol and quality gates |
| 3 | **Knowledge architecture:** define nine domains, concept types, relationship language and navigation | [DONE — V1.0 BASELINE] | `KNOWLEDGE_ARCHITECTURE.md` provides the coverage map and graph rules |
| 4 | **Pilot graph validation:** review pilot nodes, supporting nodes, aliases and dependencies | [DONE — V1.1] | 50 prerequisite links classified (17 essential, 33 helpful); topological sort passed with no cycles |
| 5 | **Pilot research:** build evidence-backed dossiers for the 12 pilot spreads | [IN PROGRESS — 1/12] | Concept 01 dossier drafted with source register; editorial source/claim review remains |
| 6 | **Pilot manuscript:** write and edit the 12 concept spreads | [IN PROGRESS — 1/12 DRAFT] | Concept 01 manuscript v0.1 exists; final editorial approval and reader test pending |
| 7 | **Textual page blueprints:** specify each page before visual generation | [IN PROGRESS — CONCEPT 01 BLUEPRINT v0.2; AWAITING APPROVAL] | Two page blueprints reviewed together, scored ≥85/100, no critical error, and explicitly approved |
| 8 | **Visual sketch-note generation and QA:** generate one approved page image at a time | [HOLD — AWAITING BLUEPRINT APPROVAL] | Each PNG matches approved text, passes page-level QA and is accepted; rejected pages are revised before PDF assembly |
| 9 | **Spread assembly and reader testing:** combine approved images and test comprehension | [NOT STARTED] | Two-page PDF, beginner/practitioner feedback and documented revisions |
| 10 | **Landscape print feasibility:** test trim, resolution, paper, colour, binding and printer options | [NOT STARTED] | Actual-size physical dummy and viable print route; 16:9 digital canvas is not assumed to be print trim |
| 11 | **Reusable page system:** validate Quick Decode, Visual Concept Board, Concept Spread and Deep Dive | [NOT STARTED] | Reusable templates and model-agnostic instructions pass print-size and editorial tests |
| 12 | **Pilot decision:** score, revise and approve the approach for scale | [NOT STARTED] | Scorecard ≥85/100, no serious unresolved technical error, reader test passed |
| 13 | **Full knowledge inventory:** expand and prioritise concepts across all nine domains | [NOT STARTED] | Prioritised concept inventory, coverage gaps and learning/reference routes approved |
| 14 | **Full manuscript and visuals:** research, blueprint, approve, illustrate and cross-review entries | [NOT STARTED] | Selected entries pass research, blueprint, image and cross-reference gates |
| 15 | **Book production:** copyedit, proofread, rights check, preflight and print proofs | [NOT STARTED] | Print-ready files and physical proof approved |
| 16 | **Publishing and launch:** metadata, distribution, pricing and launch | [NOT STARTED] | Book published and launch materials ready |
| 17 | **Maintenance and extensions:** review fast-moving entries and consider companion products | [HOLD — POST-LAUNCH] | Review cadence established; extensions proceed only after handbook validation |

### Current working focus — Concept 01 visual prototype and QA

The active deliverable is `Data vs Information` in [`pilot/FND-SP-01-data-vs-information.md`](pilot/FND-SP-01-data-vs-information.md). Blueprint v0.3 was approved by the author on 24 December 2026. It includes the refined Page 01 title, explicit `FND-09 Context and Meaning` foundation, a concise context-versus-evidence distinction and corrected currency wording. Versions v0.1 and v0.2 remain preserved; the v0.2 score of 91/100 is not carried forward. **No v0.4 visual prototypes are authorised yet.** Each page must pass page-level QA and the two-page teaching experience must pass spread-level review before acceptance. The 16:9 image canvas is the agreed pilot artwork format; final physical book trim remains uncommitted and must be tested separately.

## Suggested working rhythm

For each phase:

1. Read the relevant section in the repository before making changes.
2. Define the smallest useful deliverable for the current phase.
3. Complete and review that deliverable before expanding scope.
4. Update this roadmap's status and the relevant source file.
5. Record unresolved questions explicitly; do not silently turn assumptions into decisions.

Keep work concept-led: **research → explain → visualise → lay out → test**. Do not create final artwork before the concept and its visual brief are stable.

## Immediate next actions

- [x] Establish the five root governance files and topic-based pilot structure.
- [x] Validate the 16 pilot concept nodes, 34 supporting nodes and 50 prerequisite links; no prerequisite cycle found.
- [x] Complete the initial Concept 01 research dossier, manuscript v0.1 and visual teaching brief.
- [x] Agree the blueprint-first, image-second production workflow and model-agnostic handoff requirements.
- [x] Draft both pages of `Data vs Information — Textual Page Blueprint v0.2` and migrate the complete topic dossier/history to `pilot/FND-SP-01-data-vs-information.md`.
- [x] Apply the new operating model to Concept 01: audit dependencies, first-principles teaching, evidence boundaries and production gates; record findings in the topic file.
- [x] Prepare blueprint v0.3 with the limited refinements identified in the operating-system audit; preserve v0.1 and v0.2.
- [x] Review and explicitly approve both v0.3 page blueprints together (author approval recorded 24 December 2026).
- [ ] Generate Page 01 as one separate 16:9 PNG; review against page-level quality gates.
- [ ] Generate Page 02 as one separate 16:9 PNG; review against page-level quality gates.
- [ ] Assemble the two approved PNGs into a two-page PDF and run a final spread review.
- [ ] Test actual-size printing and reader comprehension; resolve print ratio, trim and binding feasibility.
- [ ] Only after Concept 01 is approved, proceed to Concept 02: Metadata using the same workflow.

## Author and brand

**Author:** Ankit Rathi  
**Brand:** From Data To Decisions

The visual identity must be original. Educational sketch-note and mind-map publications may inspire accessibility and visual energy, but their layouts, trade dress and artwork must not be copied.

---

## Production System v2.0 — navigation and page rules

- Knowledge architecture remains unchanged: nine domains, concept IDs and prerequisite graph.
- Contents hierarchy: Domain → canonical concept → page/part. List each concept once.
- Page rule: one canonical concept, one learning outcome and one memory statement per page.
- Visual rule: original adult-oriented hand-drawn sketch notes. Reject corporate infographic, dashboard, slide and repeated-card defaults.
- Pilot change: Data (FND-04) and Information (FND-05) receive separate pages; Context and Meaning (FND-09) remains supporting context; Metadata (FND-06) remains a bridge.
- Next milestone: author approval of v0.4, then generate only FND-SP-01-P01 (Data) from the second account and submit the candidate image and prompt for review.

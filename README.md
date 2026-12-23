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

## Repository map — five files, one source of truth

| File | Purpose | Update it when… |
|---|---|---|
| [`README.md`](README.md) | Master roadmap, status, next action and repository navigation | Any milestone changes status or the working focus moves |
| [`PROJECT_BIBLE.md`](PROJECT_BIBLE.md) | Product vision, audience, editorial rules, visual identity, production and QA standards | A product, design or editorial decision changes |
| [`KNOWLEDGE_ARCHITECTURE.md`](KNOWLEDGE_ARCHITECTURE.md) | Nine domains, concept model, relationships, terminology, learning paths and graph rules | A concept is added, merged, split, moved or redefined |
| [`PILOT_PLAN.md`](PILOT_PLAN.md) | Pilot topics, research/writing template, prototype workflow and acceptance criteria | Pilot work progresses or a test changes |
| [`CONTEXT_HANDOFF.md`](CONTEXT_HANDOFF.md) | Portable project context for a new conversation or collaborator | The project state or key decisions change materially |

**Repository rule:** keep these five Markdown files as the core project set. Update the relevant file rather than creating a new document for every discussion. Add supporting assets later only when the pilot genuinely requires them.

## Current project status

**Overall status: PILOT GRAPH VALIDATED — FIRST CONCEPT RESEARCHED AND DRAFTED.**

The product direction, editorial constitution, nine-domain coverage map and pilot scope are defined. The pilot graph now contains 16 canonical pilot concepts and 34 supporting concepts. Its 50 directed prerequisite links have been classified as essential or helpful and passed an acyclic check. The first spread, Data vs Information, has a source-backed research dossier and manuscript draft v0.1. It still needs editorial review and reader testing; the other 11 spreads have not yet been researched or drafted.

### Status key

- <code>[DONE]</code> Completed to the agreed working standard.
- <code>[IN PROGRESS]</code> Work has started but acceptance criteria are not yet met.
- <code>[NEXT]</code> The next active work package.
- <code>[NOT STARTED]</code> Not yet begun.
- <code>[HOLD]</code> Deliberately deferred until a dependency is met.

## End-to-end project roadmap

Update the status in this table as work progresses. A phase is not complete because it has been discussed; it is complete when its exit condition is met.

| # | Phase and key work | Current status | Exit condition / deliverable |
|---:|---|---|---|
| 0 | **Project setup:** establish the five-file repository and working conventions | [DONE] | Files are present, navigable and internally consistent |
| 1 | **Product direction:** define audience, promise, format and positioning | [DONE — WORKING] | One agreed product proposition; title and page count remain provisional |
| 2 | **Editorial and visual constitution:** define concept-first rules, writing voice, visual grammar and QA | [DONE — WORKING] | `PROJECT_BIBLE.md` is the reference for writing, design and quality |
| 3 | **Knowledge architecture:** define the nine domains, concept types, relationship language and navigation | [DONE — V1.0 BASELINE] | `KNOWLEDGE_ARCHITECTURE.md` provides a usable coverage map and graph rules |
| 4 | **Pilot graph validation:** review all 16 pilot concept nodes, supporting nodes, aliases and dependencies | [DONE — V1.1] | 50 prerequisite links classified (17 essential, 33 helpful); topological sort passed with no cycles; four missing support concepts added |
| 5 | **Pilot research:** build evidence-backed research dossiers for the 12 pilot spreads | [IN PROGRESS — 1/12] | Data vs Information dossier and source register complete for first draft; 11 spreads remain |
| 6 | **Pilot manuscript:** write, edit and cross-link the 12 concept spreads | [IN PROGRESS — 1/12 DRAFT] | Data vs Information manuscript v0.1 drafted; editorial approval and reader testing pending |
| 7 | **Visual planning:** create a teaching brief for each spread and select the right diagram or illustration | [NOT STARTED] | Every visual has a learning objective, visual hierarchy, labels and misconception check |
| 8 | **Visual system and page templates:** test Quick Decode, Concept Spread and Deep Dive layouts | [NOT STARTED] | Reusable templates, type sizes, colours and diagram rules work at actual print size |
| 9 | **Pilot production:** assemble the prototype pages and prepare print/digital review exports | [NOT STARTED] | Complete prototype with consistent text, diagrams, cross-references and page navigation |
| 10 | **Reader testing:** test with a beginner and a practitioner; observe comprehension and findability | [NOT STARTED] | Feedback captured; key comprehension failures and layout issues resolved |
| 11 | **Pilot decision:** score, revise and approve the approach for scale | [NOT STARTED] | Scorecard target met (85/100 or higher) with no serious unresolved technical error; revised scope and estimate approved |
| 12 | **Full knowledge inventory:** expand and prioritise the graph across all nine domains | [NOT STARTED] | A prioritised concept inventory, coverage gaps and learning/reference routes are approved |
| 13 | **Full manuscript and visuals:** research, write, illustrate and cross-review the complete handbook | [NOT STARTED] | All selected entries pass research, editorial, graph and visual QA |
| 14 | **Book production:** copyedit, proofread, check rights, preflight files and produce print proofs | [NOT STARTED] | Print-ready files and physical proof approved |
| 15 | **Publishing and launch:** finalise metadata, distribution, pricing, launch and reader support | [NOT STARTED] | Book is published and launch materials are ready |
| 16 | **Maintenance and extensions:** review fast-moving entries and consider companion products | [HOLD — POST-LAUNCH] | Review cadence established; extensions only proceed after handbook validation |

### Current working focus — Phases 5 and 6

**The graph is validated. Continue with the first concept, not with another round of book redesign.** Data vs Information now has a research dossier and manuscript draft v0.1 in `PILOT_PLAN.md`. Review the definition, example and caveats; then refine the two-page manuscript and prepare its visual brief. Once this spread is stable enough to learn from, proceed to Metadata. Keep the graph and README updated only when a real dependency or status changes. The current pilot does not directly test every domain: Computing is represented mainly through supporting concepts, and Trust/Risk needs fuller sampling during the later full knowledge inventory.

## Suggested working rhythm

For each phase:

1. Read the relevant section in the repository before making changes.
2. Define the smallest useful deliverable for the current phase.
3. Complete and review that deliverable before expanding scope.
4. Update this roadmap's status and the relevant source file.
5. Record unresolved questions explicitly; do not silently turn assumptions into decisions.

Keep work concept-led: **research → explain → visualise → lay out → test**. Do not create final artwork before the concept and its visual brief are stable.

## Immediate next actions

- [x] Review the 16 pilot nodes and supporting nodes in `KNOWLEDGE_ARCHITECTURE.md`.
- [x] Classify essential vs helpful prerequisites and add four missing support concepts.
- [x] Check the prerequisite graph for cycles; no cycle found.
- [x] Complete the Data vs Information research dossier and first manuscript draft.
- [ ] Review and refine the Data vs Information manuscript; agree the visual teaching brief.
- [ ] Research and draft Metadata as Concept 02.

## Author and brand

**Author:** Ankit Rathi  
**Brand:** From Data To Decisions

The visual identity must be original. Educational sketch-note and mind-map publications may inspire accessibility and visual energy, but their layouts, trade dress and artwork must not be copied.

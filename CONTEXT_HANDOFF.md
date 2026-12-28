# Project handoff

This repository is the working source of truth for **The Visual Handbook of Data & AI** by Ankit Rathi, under **From Data To Decisions**.

## Read in this order

1. [README.md](README.md) — project orientation and current published-page index.
2. [KNOWLEDGE_ARCHITECTURE.md](KNOWLEDGE_ARCHITECTURE.md) — the only canonical Table of Contents and learning map.
3. [PROJECT_BIBLE.md](PROJECT_BIBLE.md) — teaching principles and shared visual identity.
4. [VISUAL_PRODUCTION_PLAN.md](VISUAL_PRODUCTION_PLAN.md) — editorial/illustration tracks and book-wide release gates.
5. The relevant approved or draft blueprint in `topics/`.
6. [Reusable visual-note prompt](templates/VISUAL_NOTE_PROMPT.md), only when the relevant topic and production gates permit image work.

## Part-level pages and development cadence

- Every Part has an opening overview and a closing recap. These are separate from concept pages and do not receive FND IDs or concept PNGs.
- Use `templates/PART_OVERVIEW_TEMPLATE.md` and `templates/PART_RECAP_TEMPLATE.md`; track progress in `parts/README.md`.
- Follow [BOOK_DEVELOPMENT_ROADMAP.md](BOOK_DEVELOPMENT_ROADMAP.md) for editorial passes and interleaved image evaluation.
- At suitable pass boundaries, randomly sample one or two topics only from the author-approved evaluation pool. Never generate from unapproved teaching text, visual briefs or series labels.
- Evaluation images remain outside `assets/` until the author accepts and uploads them.

## Non-negotiable project rules

- Preserve the nine-part learning architecture, exact topic IDs and canonical sequence unless a genuine learning problem justifies a documented change.
- One worthwhile concept receives one concept-led 16:9 visual note and one companion reader page. The visual note teaches the central mental model; the companion page adds necessary explanation, nuance and qualifications.
- `topics/` contains editorial blueprints; `pages/` contains reader-facing pages and clearly marked placeholders; `assets/` contains author-approved visual-note PNGs. Keep these responsibilities distinct.
- Follow the Project Bible for the warm-paper, hand-drawn pencil/fineliner, restrained-pastel identity. Composition varies with the concept; do not force a template, quota or filler.
- The approved topic blueprint is the source of truth for teaching scope, examples, boundaries and visual intent. Do not invent missing content.
- A correctly named PNG manually uploaded to `assets/` is author-approved. Preserve earlier versions; never overwrite approved artwork.
- Do not create a published reader page until its approved artwork is present. Existing editorial placeholders must remain clearly labelled as unpublished.
- Keep `KNOWLEDGE_ARCHITECTURE.md` as the sole complete TOC. README is project orientation and a concise index of published pages.
- Editorial authoring and isolated visual evaluation can proceed in parallel. Topic-level approval does not release book-wide image production; follow the gates in `VISUAL_PRODUCTION_PLAN.md`.
- Commit directly to `main`. Fetch current content before editing and verify the resulting commit and branch head.

## Current repository snapshot

Pass 2 — Part 1 completion review has been accepted by the author. FND-09–12 are now author-approved for teaching text and visual briefs; image generation remains subject to the separate visual-validation cadence. Pass 3 — [Part 2 reader synthesis](pilot/PASS_3_PART_2_READER_SYNTHESIS.md) is author-approved. The forward-looking pass sequence is maintained in [BOOK_DEVELOPMENT_ROADMAP.md](BOOK_DEVELOPMENT_ROADMAP.md).

The inventory below was refreshed from the current main-branch tree on 28 December 2026.

| Area | Current inventory |
|---|---:|
| Topic blueprints | 95 (FND-01–93, plus FND-111 and FND-112) |
| Reader-page Markdown files | 23 |
| Published reader pages | 14 |
| Editorial placeholders | 9 (FND-09–17) |
| Assets folder | 25 files: 24 PNGs, including the three newly uploaded FND-44/FND-54/FND-64 v01 evaluation images, earlier topic versions and a separate cover exploration, plus this index |
| Core project documents | 8 (including the development roadmap and book-page production system) |
| Book-page register | 1 |
| Templates | 5 (including Part overview and recap templates) |
| Part-level pages and index | 13 (Parts 1–6 overview/recap pairs plus index) |
| Pilot/review records | 29 |

The architecture contains **132 candidate concepts**. The current topic-blueprint set is not yet complete: FND-01–93, FND-111 and FND-112 have blueprints. Pass 8 FND-68–75 and the Part 5 overview/recap are author-approved. Pass 9 FND-76–83 remain drafts awaiting author review; FND-84 is individually author-approved. Pass 10 FND-85–93 and the Part 6 overview/recap are drafts awaiting author review. FND-94–110 and FND-113–132 remain to be authored. Do not mistake the 132-concept architecture for 132 completed blueprints or pages.

### Published reader pages and selected artwork

- FND-01 — Reality, Events and Observations: `reality-events-and-observations-v03.png`
- FND-02 — Observation and Measurement: `observation-and-measurement-v01.png`
- FND-03 — Entities, Attributes and Relationships: `entities-attributes-and-relationships-v02.png`
- FND-04 — Data: `data-v01.png`
- FND-05 — Information: `information-v02.png`
- FND-06 — Context and Meaning: `context-and-meaning-v02.png`
- FND-07 — Knowledge: `knowledge-v02.png`
- FND-08 — Data Types, Values and Units: `data-types-values-and-units-v02.png`
- FND-18 — Algorithms: `algorithms-v01.png`
- FND-25 — Containers and Serverless Computing: `containers-and-serverless-computing-v01.png`
- FND-28 — Databases and Database Management Systems: `databases-and-database-management-systems-v01.png`
- FND-37 — Streaming, Events and Change Data Capture: `streaming-events-and-change-data-capture-v01.png`
- FND-44 — Data Architecture: `data-architecture-v01.png`
- FND-112 — Human-Centred AI Applications and Interaction: `human-centred-ai-applications-and-interaction-v01.png`

Earlier approved image versions remain in `assets/` as history. The nine FND-09–17 page files are editorial placeholders, not published pages.

### Editorial and production status

- Part 1 blueprints FND-01–18 exist. The opening eight have published pages; FND-09–17 remain placeholders; FND-18 has an approved visual and published page.
- Part 2 FND-19–26 teaching texts and visual briefs are author-approved following Pass 7. FND-25 has a published page; the other concepts do not yet have approved visual assets/pages.
- Part 3 FND-27–43 teaching texts and visual briefs are author-approved following Pass 8 and its all-17-topic coherence review. FND-28 and FND-37 have published pages and approved visuals.
- FND-111 and FND-112 teaching texts and visual briefs are author-approved. FND-112 has approved artwork and a published page; FND-111 does not yet have an image/page.
- FND-44–57 teaching texts and visual briefs are author-approved following Passes 5–6. Part 4 overview/recap are author-approved. The Part 4 series label is author-confirmed as `ORGANISING DATA • FND-XX`. FND-44 v01 is author-approved and its reader page is published; FND-54 v01 is author-approved but its reader page is deferred pending the targeted v02 correction.
- FND-58–67 are Pass 7 Part 5A author-approved for editorial content and visual direction; the Part 5 series label is author-confirmed as `LEARNING FROM DATA • FND-XX`. FND-64 v01 is author-approved; its reader page is deferred until the gradient/descent direction is corrected in v02.
- FND-68–75 and the Part 5 overview/recap are Pass 8 author-approved.
- FND-76–83 remain Pass 9 Part 6A editorial drafts awaiting author review. FND-84 has been individually author-approved; Pass 9 as a whole remains open. The Part 6 series label is author-confirmed as `MACHINE LEARNING • FND-XX` and has been propagated to the FND-76–83 topic headers.
- Pass 10 FND-85–93 and the Part 6 overview/recap are drafted and await author review. Pass 10 was prepared against the current Pass 9 drafts at the author's direction; final Part 6 integration must reconcile the two batches after review.
- Book-wide production release remains **pending**. Evaluation-pilot eligibility is not permission for scaled production.

## Active work and next review

VCA-03 is complete. Passes 1–8 are accepted by the author; Pass 9 and Pass 10 are prepared and await their respective author reviews. The visual-note RCA and deferred v02 rework are recorded in [VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). The next active work is recorded in [BOOK_DEVELOPMENT_ROADMAP.md](BOOK_DEVELOPMENT_ROADMAP.md).

Read the relevant pass record and current canonical files before continuing. Older pilot documents are historical unless explicitly identified as current by the Visual Production Plan and later pass records.

### Current next steps

- Review Pass 9 (FND-76–84) and Pass 10 (FND-85–93) as a connected Part 6 sequence, keeping their author approvals distinct.
- Review the draft Part 6 overview and recap after the full concept sequence is coherent.
- When image generation is available, resume FND-54 and FND-64 v02 revisions; FND-44 v02 remains optional. Follow the [RCA/rework register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md).
- Continue evaluation-only image sampling only from author-approved topics with confirmed labels; book-wide production remains blocked. Part 9's label remains unconfirmed.
- Keep cover approval and final print-format decisions separate from topic visual-note production.


## Whole-publication page system

Read [BOOK_PAGE_PRODUCTION_SYSTEM.md](BOOK_PAGE_PRODUCTION_SYSTEM.md) and [book-pages/README.md](book-pages/README.md) before creating or revising any non-concept publication page. The system covers cover/spine/back cover, title and copyright matter, preface, book overview, how-to-use, publication TOC, all Part and concept pages, whole-book concluding recap and justified back matter. Use [templates/BOOK_PAGE_TEMPLATE.md](templates/BOOK_PAGE_TEMPLATE.md) for non-concept page records. Every page needs purpose, content blueprint, visual/layout brief, identity treatment, relevant production specification and explicit approval/readiness state. Do not force cover or editorial pages into the concept-note template.

Passes 2–14 must continue to include each Part's overview and recap and check book-level implications. Pass 15 now includes the full publication inventory and front/back matter, final TOC, whole-book synthesis, cover package and final proof integration. Draft publication-level material earlier only when its dependencies are stable; reconcile it against the completed book before final approval.


## Latest accepted direction and current pass

The author has accepted work through Pass 8. Part 1–5 overview/recap pairs are author-approved. Pass 5 FND-44–50 and Pass 6 FND-51–57 are author-approved. Pass 7 FND-58–67 is author-approved for editorial content and visual direction; see [PASS_7_PART_5A_COMPLETION.md](pilot/PASS_7_PART_5A_COMPLETION.md). Pass 8 FND-68–75 and the Part 5 overview/recap are author-approved; see [PASS_8_PART_5B_COMPLETION.md](pilot/PASS_8_PART_5B_COMPLETION.md). Pass 9 FND-76–83 remains under author review; FND-84 is individually approved. See [PASS_9_PART_6A_COMPLETION.md](pilot/PASS_9_PART_6A_COMPLETION.md). The author-selected five-topic evaluation set is recorded in [EVALUATION_PILOT_FND-44-54-64-74-84.md](pilot/EVALUATION_PILOT_FND-44-54-64-74-84.md); editorial approvals and exact Part 4–6 series labels are complete for those five; evaluation-only image generation is authorised. Book-wide production remains blocked. VCA-03 is complete at [VISION_COHERENCE_AUDIT_03.md](pilot/VISION_COHERENCE_AUDIT_03.md).

A recurring Vision & Coherence Audit is part of the roadmap. VCA-01 and VCA-02 are complete at [VISION_COHERENCE_AUDIT_01.md](pilot/VISION_COHERENCE_AUDIT_01.md) and [VISION_COHERENCE_AUDIT_02.md](pilot/VISION_COHERENCE_AUDIT_02.md). Future checkpoints are scheduled after Passes 9, 12 and 14, before the full Pass 15 integration. The explicit governing principle is simplicity with sufficient depth: remove what does not help, but retain whatever a beginner needs to understand the concept accurately. The visual note establishes the central mental model; the companion explanation deepens it without redundant reteaching.

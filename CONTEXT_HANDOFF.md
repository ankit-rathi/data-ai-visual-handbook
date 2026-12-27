# Project handoff

This repository is the working source of truth for **The Visual Handbook of Data & AI** by Ankit Rathi, under **From Data To Decisions**.

## Read in this order

1. [README.md](README.md) — project orientation and current published-page index.
2. [KNOWLEDGE_ARCHITECTURE.md](KNOWLEDGE_ARCHITECTURE.md) — the only canonical Table of Contents and learning map.
3. [PROJECT_BIBLE.md](PROJECT_BIBLE.md) — teaching principles and shared visual identity.
4. [VISUAL_PRODUCTION_PLAN.md](VISUAL_PRODUCTION_PLAN.md) — editorial/illustration tracks and book-wide release gates.
5. The relevant approved or draft blueprint in `topics/`.
6. [Reusable visual-note prompt](templates/VISUAL_NOTE_PROMPT.md), only when the relevant topic and production gates permit image work.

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

The latest repository inventory contains **111 tracked files**:

| Area | Current inventory |
|---|---:|
| Topic blueprints | 45 (FND-01–43, FND-111, FND-112) |
| Reader-page Markdown files | 22 |
| Published reader pages | 13 |
| Editorial placeholders | 9 (FND-09–17) |
| Assets folder | 22 files: 21 PNGs, including earlier topic versions and a separate cover exploration, plus this index |
| Core project documents | 6 |
| Templates | 2 |
| Pilot/review records | 14 |

The architecture contains **132 candidate concepts**. The current topic-blueprint set is not yet complete: FND-44–110 and FND-113–132 remain to be authored. Do not mistake the 132-concept architecture for 132 completed blueprints or pages.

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
- FND-112 — Human-Centred AI Applications and Interaction: `human-centred-ai-applications-and-interaction-v01.png`

Earlier approved image versions remain in `assets/` as history. The nine FND-09–17 page files are editorial placeholders, not published pages.

### Editorial and production status

- Part 1 blueprints FND-01–18 exist. The opening eight have published pages; FND-09–17 remain placeholders; FND-18 has an approved visual and published page.
- Part 2 FND-19–26 teaching texts and visual briefs are author-approved following Pass 7. FND-25 has a published page; the other concepts do not yet have approved visual assets/pages.
- Part 3 FND-27–43 teaching texts and visual briefs are author-approved following Pass 8 and its all-17-topic coherence review. FND-28 and FND-37 have published pages and approved visuals.
- FND-111 and FND-112 teaching texts and visual briefs are author-approved. FND-112 has approved artwork and a published page; FND-111 does not yet have an image/page.
- FND-44–110 and FND-113–132 remain future editorial work.
- Book-wide production release remains **pending**. Evaluation-pilot eligibility is not permission for scaled production.

## Active work and next review

Repository-wide audit status: Passes 1–5 are complete. They cover inventory/governance, learning architecture, all 45 existing topic blueprints, all 22 reader-page files, and the visual production system. Pass 6 is reconciling historical pilot and decision records with the current approved state. Pass 7 will perform final cross-repository integration and release-readiness verification.

Read the relevant pass record and current canonical files before continuing. Older pilot documents are historical unless explicitly identified as current by the Visual Production Plan and later pass records.

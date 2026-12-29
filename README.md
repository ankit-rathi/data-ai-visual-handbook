# The Visual Handbook of Data & AI

**From Data To Decisions**

A first-principles visual journey from data to modern AI.

## Read the book

[**Open the complete learning map and Table of Contents**](KNOWLEDGE_ARCHITECTURE.md)

The learning architecture is the single canonical sequence for all nine Parts and 132 candidate concepts. Permanent concept IDs use the book-wide `DNAI-NNN` format; Part/series labels remain separate. It defines what belongs in the book, how ideas build on one another and where related concepts differ.

Published reader pages combine an author-approved visual note with a supporting explanation. Start with the [published pages](#published-reader-pages) or explore the [Part overviews and recaps](parts/README.md).

### Published reader pages

The following 12 reader pages are published with author-approved artwork.

1. [DNAI-001 — Reality, Events and Observations](pages/001_reality-events-and-observations.md)
2. [DNAI-002 — Observation and Measurement](pages/002_observation-and-measurement.md)
3. [DNAI-003 — Entities, Attributes and Relationships](pages/003_entities-attributes-and-relationships.md)
4. [DNAI-004 — Data](pages/004_data.md)
5. [DNAI-005 — Information](pages/005_information.md)
6. [DNAI-006 — Context and Meaning](pages/006_context-and-meaning.md)
7. [DNAI-007 — Knowledge](pages/007_knowledge.md)
8. [DNAI-008 — Data Types, Values and Units](pages/008_data-types-values-and-units.md)
9. [DNAI-025 — Containers and Serverless Computing](pages/025_containers-and-serverless-computing.md)
10. [DNAI-028 — Databases and Database Management Systems](pages/028_databases-and-database-management-systems.md)
11. [DNAI-037 — Streaming, Events and Change Data Capture](pages/037_streaming-events-and-change-data-capture.md)
12. [DNAI-044 — Data Architecture](pages/044_data-architecture.md)

### Editorial placeholders

The following nine files reserve positions in the reading sequence. None is published yet. Their artwork states differ: DNAI-009–011 have author-approved evaluation visuals embedded for isolated review; DNAI-012 has an unapproved candidate retained in the asset register but not embedded; DNAI-013–017 have no uploaded topic visual currently registered. All nine still need publication-ready companion explanations and explicit artwork selection before publication.

- [DNAI-009 — Representation, Formats and Encoding](pages/009_representation-formats-and-encoding.md)
- [DNAI-010 — Structured, Semi-Structured and Unstructured Data](pages/010_structured-semi-structured-and-unstructured-data.md)
- [DNAI-011 — Metadata](pages/011_metadata.md)
- [DNAI-012 — Schemas, Semantics and Vocabularies](pages/012_schemas-semantics-and-vocabularies.md)
- [DNAI-013 — Bits, Bytes and Binary](pages/013_bits-bytes-and-binary.md)
- [DNAI-014 — Computer Hardware](pages/014_computer-hardware.md)
- [DNAI-015 — Memory and Storage](pages/015_memory-and-storage.md)
- [DNAI-016 — Operating Systems and Processes](pages/016_operating-systems-and-processes.md)
- [DNAI-017 — Programming Languages](pages/017_programming-languages.md)

### Blocked reader pages

These two pages retain their blocked publication status because the corresponding v01 artwork files contain the opposite concept. Both original image files remain preserved and unselected.

- [DNAI-018 — Algorithms](pages/018_algorithms.md)
- [DNAI-112 — Human-Centred AI Applications and Interaction](pages/112_human-centred-ai-applications-and-interaction.md)

## Current development

As of 28 December 2026, Passes 1–11 are author-approved. Pass 12 (DNAI-103–110, with previously approved DNAI-111 integrated) is drafted and awaiting author review. The Part 7 overview and recap are also drafts awaiting review; VCA-04 across Parts 1–7 is complete. See the [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) for the authoritative status and next actions.

Book-wide visual production has **not** been released. The targeted DNAI-054 and DNAI-064 image corrections, and the optional DNAI-044 refinement, remain recorded in the [Visual Note RCA and Rework Register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md).

## Identifier migration

The book-wide identifier standard is `DNAI-NNN`. The non-image migration is now applied across all 112 topic blueprints, all 23 reader pages, navigation, templates and historical Markdown records. Existing image filenames and binary artwork are unchanged; their embedded visible labels still use the legacy FND form and are deferred to a separate artwork-label pass. See `pilot/IDENTIFIER_MIGRATION_01.md` for the migration record and remaining work.

## Project guide

Each document has one main responsibility. Read only the documents relevant to the work at hand.

| Document | Use it for |
|---|---|
| [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md) | The canonical Table of Contents, learning sequence, concept boundaries and Part hand-offs |
| [Project Bible](PROJECT_BIBLE.md) | Enduring teaching principles, shared visual identity and quality standards |
| [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) | Current editorial progress, next passes, author checkpoints and recurring audits |
| [Visual Production Plan](VISUAL_PRODUCTION_PLAN.md) | Image evaluation, generation, visual quality gates, versioning and production release |
| [Book Page Production System](BOOK_PAGE_PRODUCTION_SYSTEM.md) | Requirements for non-concept publication pages and complete-publication integration |
| [Book Page Register](book-pages/README.md) | Inventory and status of cover, front matter and back matter |
| [Part-page index](parts/README.md) | Part overview/recap pages and their status |
| [Context Handoff](CONTEXT_HANDOFF.md) | Concise operating instructions for continuing repository work |
| [Reusable templates](templates/) | Topic, visual-note, Part-page and publication-page templates |

## How the learning material fits together

- **Topic blueprints** in `topics/` define teaching scope, prerequisites, examples, boundaries and visual intent. They are the editorial source of truth for each concept.
- **Visual notes** in `assets/` establish the central mental model and its most useful visual relationships.
- **Reader pages** in `pages/` add explanation, examples, qualifications, limitations and connections without merely repeating the image.
- **Part pages** in `parts/` orient the reader before a Part and synthesise learning after it.

The image and companion text are one learning unit. Keep each as simple as possible, but never remove a relationship, explanation or qualification that a beginner needs for accurate understanding.

## Repository layout

```text
topics/       Concept teaching blueprints and visual briefs
pages/        Published reader pages and clearly marked placeholders
parts/        Part-level overview and recap pages
assets/       Author-approved visual-note images and retained versions
templates/    Reusable authoring and production templates
book-pages/   Non-concept publication-page register
pilot/        Historical review, approval, evaluation and decision records
```

The `pilot/` directory preserves the evidence and decisions from earlier work. It is an archive, not a second current-status dashboard; use the Roadmap for current progress.

## Working principles

- Follow first principles and the canonical learning sequence; do not add concepts merely to increase page count.
- Give each worthwhile concept one clear teaching responsibility and one home.
- Preserve learning depth while removing repetition, jargon, filler and unnecessary process.
- Keep visual notes concept-led; do not impose fixed word counts, panel counts or visual density.
- Approve teaching text and visual direction before image generation.
- Preserve all approved artwork and earlier versions. A correctly named PNG manually uploaded to `assets/` is author-approved.
- Commit repository changes directly to `main`, then verify the resulting commit and links.

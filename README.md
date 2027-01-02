# The Visual Handbook of Data & AI

**From Data To Decisions**

A first-principles visual journey from data to modern AI.

## Read the book

[**Open the complete learning map and Table of Contents**](KNOWLEDGE_ARCHITECTURE.md)

The learning architecture is the canonical reading sequence for all nine Parts and 132 planned concepts. Permanent `DNAI-NNN` keys identify concepts independently of Part membership, reading order and page number. It defines what belongs in the book, how ideas build on one another and where related concepts differ.

Published reader pages combine an author-approved visual note with a supporting explanation. Start with the [published pages](#published-reader-pages) or explore the [Part overviews and recaps](parts/README.md). Each published page has consistent previous-page, Table of Contents and next-page navigation. The page-to-page links move through available published reader pages; the full concept sequence remains in the canonical learning map.

## Part 1 Reading Sequence

Part 1 is assembled as a self-contained, navigable reading sequence. Read it in this order:

1. [The Nine-Part Journey](book-pages/001-nine-part-series-map.md) — where Part 1 sits in the complete book.
2. [Part 1 — Understanding the World and Data](book-pages/002-part-1-coverage-map.md) — the four learning movements and twelve-concept scope.
3. [Reality, Events and Observations](pages/001_reality-events-and-observations.md)
4. [Observation and Measurement](pages/002_observation-and-measurement.md)
5. [Entities, Attributes and Relationships](pages/003_entities-attributes-and-relationships.md)
6. [Data](pages/004_data.md)
7. [Information](pages/005_information.md)
8. [Context and Meaning](pages/006_context-and-meaning.md)
9. [Knowledge](pages/007_knowledge.md)
10. [Data Types, Values and Units](pages/008_data-types-values-and-units.md)
11. [Representation, Formats and Encoding](pages/009_representation-formats-and-encoding.md)
12. [Structured, Semi-Structured and Unstructured Data](pages/010_structured-semi-structured-and-unstructured-data.md)
13. [Metadata](pages/011_metadata.md)
14. [Schemas, Semantics and Vocabularies](pages/012_schemas-semantics-and-vocabularies.md)
15. [Part 1 Recap — From the World to Meaningful Data](book-pages/015-part-1-recap.md) — revisits the Part 1 coverage map as a synthesis aid.
16. [Part 2 Preview — Understanding Computers and Software](book-pages/016-part-2-preview.md) — closes Part 1 and opens the next question.

The recap deliberately reuses the approved Part 1 coverage-map artwork; it is a new reading purpose, not a duplicate illustration. Every page links to its previous page, this sequence and its next page. The Part 1 publication build is assembled, while editorial approval of the newly drafted front/recap/preview narration and final production proofing remain separate gates.

### Published reader pages

The following 19 reader pages are published with author-approved artwork. Their selected image versions and retained history are tracked in the [visual asset register](assets/README.md).

1. [Reality, Events and Observations](pages/001_reality-events-and-observations.md)
2. [Observation and Measurement](pages/002_observation-and-measurement.md)
3. [Entities, Attributes and Relationships](pages/003_entities-attributes-and-relationships.md)
4. [Data](pages/004_data.md)
5. [Information](pages/005_information.md)
6. [Context and Meaning](pages/006_context-and-meaning.md)
7. [Knowledge](pages/007_knowledge.md)
8. [Data Types, Values and Units](pages/008_data-types-values-and-units.md)
9. [Representation, Formats and Encoding](pages/009_representation-formats-and-encoding.md)
10. [Structured, Semi-Structured and Unstructured Data](pages/010_structured-semi-structured-and-unstructured-data.md)
11. [Metadata](pages/011_metadata.md)
12. [Schemas, Semantics and Vocabularies](pages/012_schemas-semantics-and-vocabularies.md)
13. [Bits, Bytes and Binary](pages/013_bits-bytes-and-binary.md)
14. [Computer Hardware](pages/014_computer-hardware.md)
15. [Memory and Storage](pages/015_memory-and-storage.md)
16. [Containers and Serverless Computing](pages/025_containers-and-serverless-computing.md)
17. [Databases and Database Management Systems](pages/028_databases-and-database-management-systems.md)
18. [Streaming, Events and Change Data Capture](pages/037_streaming-events-and-change-data-capture.md)
19. [Data Architecture](pages/044_data-architecture.md)

### Editorial placeholders

The following two files reserve positions in the reading sequence and remain unpublished. DNAI-016 and DNAI-017 do not yet have selected production artwork.

- [Operating Systems and Processes](pages/016_operating-systems-and-processes.md)
- [Programming Languages](pages/017_programming-languages.md)

### Blocked reader pages

These two pages retain their blocked publication status because the corresponding v01 artwork files contain the opposite concept. Both original image files remain preserved and unselected.

- [Algorithms](pages/018_algorithms.md)
- [Human-Centred AI Applications and Interaction](pages/112_human-centred-ai-applications-and-interaction.md)

## Repository integrity and current status

The repository is governed by a single live [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md); `pilot/` preserves historical audits and decision evidence, not current status. See [Repository Integrity Checks](REPOSITORY_INTEGRITY_CHECKS.md) for automated checks and their limits.

## Automated repository integrity

Run [Repository Integrity Checks](REPOSITORY_INTEGRITY_CHECKS.md) locally with `python scripts/check_repository_integrity.py`. The same standard-library validator runs through GitHub Actions on pushes to `main` and pull requests. It checks topic/page identity, selected-artwork references, local reader links, navigation and basic PNG format/dimensions. It does not certify visual quality or teaching accuracy.

## Current development

As of 31 December 2026, editorial development status is maintained in the [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md). Part 1 now has a complete 16-step reader sequence and cross-page navigation assembled in the repository; its four new Part-level narration pages remain editorial drafts, and final layout/print proofing and role-based audits remain open. DNAI-013 remains published with v02 selected; the earlier v01 is preserved. The DNAI-012 v02 upload remains an evaluation candidate and has not replaced the selected, author-approved v01. All nine Part overview/recap pairs and all 132 topic blueprints are present; consult the Roadmap and [Part-page index](parts/README.md) for current approval and production status. See the [Part 1 Pass 02 audit](pilot/PART_1_PASS_02_EXHAUSTIVE_CONTENT_AND_REPOSITORY_AUDIT.md) for the standalone POC readiness findings.

Book-wide visual production has **not** been released. The targeted DNAI-054 and DNAI-064 image corrections, and the optional DNAI-044 refinement, remain recorded in the [Visual Note RCA and Rework Register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md).

## Visual production reference kit

Use the [Visual Acceptance and Drift-Control Rubric](VISUAL_ACCEPTANCE_RUBRIC.md) to assess every candidate against the locked master and, when supplied, approved neighbours. It defines blocking failures, weighted scoring, acceptance outcomes and the evidence record.

DNAI-002 — Observation and Measurement is the locked primary visual master. Every new generation session must use the [Cross-account Visual Generation Session Kit](VISUAL_GENERATION_SESSION_KIT.md) to attach the actual master PNG. Approved neighbouring images are optional continuity aids, not routine prerequisites. See the [Visual Reference Standard](VISUAL_REFERENCE_STANDARD.md) for the governing policy and [Foundational Reference Set](assets/FOUNDATIONAL_REFERENCE_SET.md) for the seven approved exemplars.

## Identifier migration

The permanent internal concept key is `DNAI-NNN`; it is not a sequence number and is never displayed on concept artwork under the current brand-only identity. The earlier identifier migration updated repository text while preserving image binaries. Historical embedded labels remain untouched unless a future concept-specific image revision is justified. See `pilot/IDENTIFIER_MIGRATION_01.md` for the historical migration record.

## Project guide

Each document has one main responsibility. Read only the documents relevant to the work at hand.

| Document | Use it for |
|---|---|
| [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md) | The canonical Table of Contents, learning sequence, concept boundaries and Part hand-offs |
| [Project Bible](PROJECT_BIBLE.md) | Enduring teaching principles, shared visual identity and quality standards |
| [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) | Current editorial progress, next passes, author checkpoints and recurring audits |
| [Visual Production Plan](VISUAL_PRODUCTION_PLAN.md) | Image evaluation, generation, visual quality gates, versioning and production release |
| [Visual Reference Standard](VISUAL_REFERENCE_STANDARD.md) / [Foundational Reference Set](assets/FOUNDATIONAL_REFERENCE_SET.md) | Cross-account image-reference procedure, seven-image corpus and visual acceptance gate |
| [Book Page Production System](BOOK_PAGE_PRODUCTION_SYSTEM.md) | Requirements for non-concept publication pages and complete-publication integration |
| [Companion Narration Standard](COMPANION_NARRATION_STANDARD.md) | Reusable writing, length, beginner-comprehension and artwork-complementarity rules for concept reader pages |
| [Book Page Register](book-pages/README.md) | Inventory and status of cover, front matter and back matter |
| [Part-page index](parts/README.md) | Part overview/recap pages and their status |
| [Context Handoff](CONTEXT_HANDOFF.md) | Concise operating instructions for continuing repository work |
| [Reusable templates](templates/) | Topic, visual-note, Part-page and publication-page templates |

## How the learning material fits together

- **Learning order and concept membership:** `KNOWLEDGE_ARCHITECTURE.md`.
- **Concept teaching scope and visual intent:** each canonical file in `topics/`.
- **Published concept-facing copy and page status:** each reader page in `pages/`; selected artwork is referenced there and governed by `assets/README.md`.
- **Selected artwork and retained versions:** `assets/` plus its register; candidate artwork remains outside this directory until author approval.
- **Part opening and synthesis copy:** `parts/`.
- **Non-concept publication-page inventory/status:** `book-pages/README.md`; approved page source files will live in `book-pages/` by page family when produced.
- **Current progress:** `BOOK_DEVELOPMENT_ROADMAP.md`; **historical evidence:** `pilot/`.

A draft or historical pass report is not the canonical publication source. Once narration or a publication-page draft is explicitly approved and integrated, its current reader-facing copy must be maintained in the appropriate canonical page file. Do not maintain competing approved copies.

The image and companion text are one learning unit. Keep each as simple as possible, but never remove a relationship, explanation or qualification that a beginner needs for accurate understanding.

## Repository layout

```text
topics/       Concept teaching blueprints and visual briefs
pages/        Published reader pages and clearly marked placeholders
parts/        Part-level overview and recap pages
assets/       Selected visual-note images, retained versions and a separate legacy archive
templates/    Reusable authoring and production templates
VISUAL_REFERENCE_STANDARD.md  Cross-account visual-reference lock and acceptance controls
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
- Preserve existing artwork and earlier versions; never overwrite a historical image. New and replacement concept artwork must show only the exact `FROM DATA TO DECISIONS` brand and concept title—no concept ID, Part/series label, sequence number or page number. When a replacement image is uploaded, update the topic blueprint, asset register and reader-page image reference together.
- Commit repository changes directly to `main`, then verify the resulting commit and links.

## Part 1 artwork production

The remaining Part 1 publication artwork and recommended cross-account generation order are documented in [Part 1 Artwork Generation Plan](PART_1_ARTWORK_GENERATION_PLAN.md). Use the [reusable Part 1 artwork generation prompt](templates/PART_1_ARTWORK_GENERATION_PROMPT.md) from another account; attach the actual DNAI-002 master PNG as described in the plan.

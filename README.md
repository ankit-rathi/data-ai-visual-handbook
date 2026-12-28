# The Visual Handbook of Data & AI

**From Data To Decisions**

A first-principles visual journey from data to modern AI.

## Read the book

The [learning architecture](KNOWLEDGE_ARCHITECTURE.md) is the **single complete Table of Contents and learning map**. It defines all nine parts, the 132 candidate concepts, their intended order and their boundaries. Use it for the full reading sequence; this README is project orientation, not a second or partial contents list.

Published reader pages live in `pages/`. Each published page embeds its author-approved visual note, provides a companion explanation and links to the canonical learning map and adjacent concepts. Editorial placeholders are clearly marked and are not presented as finished book pages. Topic blueprints in `topics/` remain the source of truth for teaching scope and approval decisions.

### Part-level learning pages

Each Part will have an opening overview and a closing recap. These pages orient and synthesise the learning journey; they are separate from the one-page-per-concept visual notes. See the [Part-page index](parts/README.md). The Part 1–6 overview/recap pairs are author-approved. Part 6 was approved after an integrated review of FND-76–93 on 28 December 2026.

### Published reader pages

These pages currently contain an approved visual note and its companion explanation, listed in learning-architecture order.

1. [FND-01 — Reality, Events and Observations](pages/001_reality-events-and-observations.md)
2. [FND-02 — Observation and Measurement](pages/002_observation-and-measurement.md)
3. [FND-03 — Entities, Attributes and Relationships](pages/003_entities-attributes-and-relationships.md)
4. [FND-04 — Data](pages/004_data.md)
5. [FND-05 — Information](pages/005_information.md)
6. [FND-06 — Context and Meaning](pages/006_context-and-meaning.md)
7. [FND-07 — Knowledge](pages/007_knowledge.md)
8. [FND-08 — Data Types, Values and Units](pages/008_data-types-values-and-units.md)
9. [FND-18 — Algorithms](pages/018_algorithms.md)
10. [FND-25 — Containers and Serverless Computing](pages/025_containers-and-serverless-computing.md)
11. [FND-28 — Databases and Database Management Systems](pages/028_databases-and-database-management-systems.md)
12. [FND-37 — Streaming, Events and Change Data Capture](pages/037_streaming-events-and-change-data-capture.md)
13. [FND-44 — Data Architecture](pages/044_data-architecture.md)
14. [FND-112 — Human-Centred AI Applications and Interaction](pages/112_human-centred-ai-applications-and-interaction.md)

### Editorial placeholders

These files reserve navigation positions but are **not yet published reader pages**. They will receive their companion explanations and approved visuals only after their editorial and illustration gates are complete.

- [FND-09 — Representation, Formats and Encoding](pages/009_representation-formats-and-encoding.md)
- [FND-10 — Structured, Semi-Structured and Unstructured Data](pages/010_structured-semi-structured-and-unstructured-data.md)
- [FND-11 — Metadata](pages/011_metadata.md)
- [FND-12 — Schemas, Semantics and Vocabularies](pages/012_schemas-semantics-and-vocabularies.md)
- [FND-13 — Bits, Bytes and Binary](pages/013_bits-bytes-and-binary.md)
- [FND-14 — Computer Hardware](pages/014_computer-hardware.md)
- [FND-15 — Memory and Storage](pages/015_memory-and-storage.md)
- [FND-16 — Operating Systems and Processes](pages/016_operating-systems-and-processes.md)
- [FND-17 — Programming Languages](pages/017_programming-languages.md)

## Development roadmap

The book is being developed in controlled editorial passes, with intermittent visual validation and recurring Vision & Coherence Audits. See the [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) for the sequence, author checkpoints, audit cadence and image quality gates.

## How a topic becomes a book page

Editorial development and isolated visual evaluation can proceed in parallel. A topic may enter an evaluation pilot once its teaching text, visual brief and series label are approved. Book-wide production remains gated separately. **Image generation is not an editorial discovery tool.**

1. **Author the learning journey.** Select concepts from [the learning architecture](KNOWLEDGE_ARCHITECTURE.md), the single canonical Table of Contents. Confirm prerequisites, purpose, boundaries and sequence.
2. **Complete teaching blueprints.** Use [the topic blueprint template](templates/TOPIC_TEMPLATE.md). Review each concept for understanding, connections, a meaningful example/process, why it matters and its important limits. Approve teaching text before moving to its visual brief.
3. **Complete and audit visual briefs.** Define the central mental model, primary example, reading path, essential labels, takeaway and omissions. Check adjacent topics and the full series for overlap, repeated metaphors and terminology drift.
4. **Freeze the shared visual identity.** Confirm series labels and reusable visual standards before image production. Record the identity and prompt versions so later changes can be traced.
5. **Run isolated evaluation pilots when a topic is ready.** A topic with approved teaching text, visual brief and exact series label may be generated and reviewed while editorial work continues. Inspect the candidate at full resolution, normal page size and thumbnail, and compare it with relevant neighbouring concepts. A pilot does not release book-wide production.
6. **Pass the book-wide production-readiness gate.** Audit teaching texts, briefs, labels and visual instructions together. Resolve global issues once and propagate corrections to all affected briefs before authorising production batches.
7. **Produce in controlled batches.** After the shared standard and book-wide gate are accepted, use the approved [visual-note prompt](templates/VISUAL_NOTE_PROMPT.md) and versioned briefs. Continue sequential text authoring in parallel.
8. **Publish and connect.** When the author uploads a correctly versioned PNG to `assets/`, treat it as author-approved artwork. Update the blueprint status, create or update its reader page in `pages/`, preserve earlier versions and verify the Table of Contents, previous and next navigation.

The detailed gates and change-control rules are in [the Visual Production Plan](VISUAL_PRODUCTION_PLAN.md). Individual topic approval does not bypass the book-wide production gate.

**The quality test:** Does every element earn its place by making the concept clearer? Keep the simplest explanation that remains accurate and complete for the page's purpose. Complexity is not a virtue; neither is oversimplification.

## Visual production standards

The [Project Bible](PROJECT_BIBLE.md) defines the shared teaching and visual standards. The [Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md) turns an approved blueprint into an image-generation instruction. The [Visual Note RCA and Deferred Rework Register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md) records the FND-44/54/64 review and the targeted fixes to resume when image generation is available. The [Visual Note Audit and Revision Plan](pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md) preserves the completed first-eight audit and revision history.

## Project guide

### Repository-wide audits

- [Pass 1 — Repository inventory and governance audit](pilot/PASS_1_REPOSITORY_AUDIT.md)
- [Pass 2 — Learning architecture audit](pilot/PASS_2_LEARNING_ARCHITECTURE_AUDIT.md)
- [Pass 3A — Foundations and computing blueprint audit](pilot/PASS_3A_FOUNDATIONS_AND_COMPUTING_BLUEPRINT_AUDIT.md)
- [Pass 3B — Part 2 and Part 3 blueprint audit](pilot/PASS_3B_PART_2_AND_PART_3_BLUEPRINT_AUDIT.md)
- [Pass 3C — FND-111/112 blueprint audit](pilot/PASS_3C_FND_111_112_BLUEPRINT_AUDIT.md)
- [Pass 4A — Published reader-page audit](pilot/PASS_4A_PUBLISHED_READER_PAGE_AUDIT.md)
- [Pass 4B — Placeholder and navigation audit](pilot/PASS_4B_PLACEHOLDER_AND_NAVIGATION_AUDIT.md)
- [Pass 5 — Visual production system audit](pilot/PASS_5_VISUAL_PRODUCTION_SYSTEM_AUDIT.md)
- [Pass 6 — Pilot and decision-record audit](pilot/PASS_6_PILOT_AND_DECISION_RECORD_AUDIT.md)
- [Pass 7 — Final repository integration audit](pilot/PASS_7_REPOSITORY_INTEGRATION_AUDIT.md)
- [Pass 6 — Paired review and author approval checkpoint](pilot/PASS_6_PAIRED_REVIEW_AND_SEQUENTIAL_AUTHORING.md)

- [Project rules and shared visual standards](PROJECT_BIBLE.md)
- [Book-wide visual production plan and readiness gates](VISUAL_PRODUCTION_PLAN.md)
- [Pass 2 — Part 1 completion review](pilot/PASS_2_PART_1_COMPLETION_REVIEW.md)
- [Pass 3 — Part 2 reader synthesis](pilot/PASS_3_PART_2_READER_SYNTHESIS.md)
- [Pass 7 — Part 2 completion batch](pilot/PASS_7_PART_2_COMPLETION.md)
- [Pass 8 — Part 3 editorial completion](pilot/PASS_8_PART_3_COMPLETION.md)
- [Pass 5 — Part 4A blueprints (author-approved)](pilot/PASS_5_PART_4A_BLUEPRINTS.md)
- [Pass 6 — Part 4B and closure (author-approved)](pilot/PASS_6_PART_4B_COMPLETION.md)
- [Pass 7 — Part 5A blueprints (author-approved)](pilot/PASS_7_PART_5A_COMPLETION.md)
- [Pass 8 — Part 5B blueprints and Part 5 closure (author-approved)](pilot/PASS_8_PART_5B_COMPLETION.md)
- [Pass 9 — Part 6A Machine Learning blueprints (drafts)](pilot/PASS_9_PART_6A_COMPLETION.md)
- [Pass 10 — Part 6B Machine Learning blueprints (author-approved)](pilot/PASS_10_PART_6B_COMPLETION.md)
- [Part 6 integrated review and approval](pilot/PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md)
- [Pass 11 — Part 7A Generative AI blueprints (drafts)](pilot/PASS_11_PART_7A_COMPLETION.md)
- [Visual Note RCA and deferred rework register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md)
- [VCA-03 — Vision & Coherence Audit](pilot/VISION_COHERENCE_AUDIT_03.md)
- [Vision & Coherence Audit 02](pilot/VISION_COHERENCE_AUDIT_02.md)
- [Historical editorial Pass 5 — Blueprint integration and readiness](pilot/PASS_5_BLUEPRINT_INTEGRATION_AND_READINESS_AUDIT.md)
- [Original Data/Information pilot record](pilot/FND-SP-01-data-vs-information.md)
- [Topic architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Original Data/Information pilot plan (historical)](PILOT_PLAN.md)
- [Topic blueprint template](templates/TOPIC_TEMPLATE.md)
- [Aligned visual-note prompt](templates/VISUAL_NOTE_PROMPT.md)
- [AI handoff](CONTEXT_HANDOFF.md)

## Current status

- **FND-01–08:** all eight have author-approved visual notes and companion explanations. The pages now embed the latest approved versions available in `assets/`: FND-01 v03, FND-02 v01, FND-03 v02, FND-04 v01, FND-05 v02, FND-06 v02, FND-07 v02 and FND-08 v02. Earlier approved versions remain preserved.
- **FND-09–17:** editorial placeholder files only; no published reader pages or approved visual notes yet. Their blueprints remain the source of truth for the next editorial and illustration gates.
- **FND-18:** Algorithms teaching text and visual brief are author-approved. `assets/algorithms-v01.png` is uploaded and linked from its reader page. The image currently carries the earlier series label `FOUNDATIONS • FND-18`; retain this version and correct the label only in a future approved revision. The confirmed label is `COMPUTERS & SOFTWARE • FND-18`.
- **FND-19–24 and FND-26:** teaching texts and visual briefs are author-approved after the integrated Part 2 review. The current proposed fresh representative pilot set is FND-38, FND-19 and FND-111; author confirmation and release are still required before image generation.
- **FND-25:** teaching text and visual brief approved; v01 image uploaded and author-approved; published reader page available. Book-wide production release remains pending.
- **FND-27–43:** Part 3 editorial completion and the final all-17-topic coherence review are complete. FND-28 and FND-37 retain their author-approved v01 images and published reader pages. Other approved topics remain eligible for isolated evaluation pilots; book-wide production release remains pending.
- **FND-44–57:** teaching texts and visual briefs are author-approved. Part 4 overview/recap are author-approved; the Part 4 label `ORGANISING DATA • FND-XX` is confirmed. FND-44 v01 is author-approved and its companion page is published. FND-54 v01 is author-approved, but its reader page is deferred until the targeted v02 clarifies signals versus lineage context.
- **FND-58–67:** Pass 7 teaching text and visual direction are author-approved; Part 5 series label `LEARNING FROM DATA • FND-XX` is confirmed. FND-64 v01 is author-approved, but its reader page is deferred until a targeted v02 corrects the gradient/descent direction.
- **FND-68–75:** Pass 8 topic blueprints and Part 5 overview/recap are author-approved.
- **FND-76–93:** Passes 9–10 teaching texts and visual briefs are author-approved after integrated review; Part 6 overview/recap are author-approved. See the [integrated Part 6 review](pilot/PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md). The Part 6 label `MACHINE LEARNING • FND-XX` is confirmed.
- **FND-94–102:** Pass 11 Part 7A topic blueprints and visual briefs are drafts awaiting author review. The Part 7 label `GENERATIVE AI • FND-XX` is confirmed.
- **FND-111:** teaching text and visual brief are author-approved. Its confirmed label is `GENERATIVE AI • FND-111`; no image has been uploaded yet.
- **FND-112:** teaching text and visual brief are author-approved. Its v01 image is uploaded and linked from its published reader page. Its confirmed label is `AGENTS & AI APPLICATIONS • FND-112`.

## Repository layout

```text
topics/       Teaching blueprints
pages/        Published concept reader pages and clearly marked placeholders
parts/        Part-level overview and recap pages
assets/       Approved visual-note images
pilot/        Pilot decisions and review history
templates/    Reusable authoring templates
```

The [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) defines the editorial passes and interleaved visual sampling. Keep the root focused on the book map and essential project guidance. Commit directly to `main`.


## Whole-book page production

The project now governs every publication page—not only concept notes—through the [Book-Wide Page Production System](BOOK_PAGE_PRODUCTION_SYSTEM.md). The [Book Page Register](book-pages/README.md) tracks cover and publication identity, opening matter, the complete main body and back matter. Use the [non-concept page blueprint template](templates/BOOK_PAGE_TEMPLATE.md) for preface, book overview, how-to-use, TOC, concluding recap, glossary, references, author and cover-related pages. Optional elements are included only when they earn their place.


### Vision and coherence checkpoints

The first [Vision & Coherence Audit](pilot/VISION_COHERENCE_AUDIT_01.md) is complete. It formalises the recurring check that the whole repository and book remain aligned with the first-principles, simplicity-with-sufficient-depth and visual-note/companion-page principles. See the [Pass 4 Part 3 synthesis record](pilot/PASS_4_PART_3_READER_SYNTHESIS.md) for the latest work.

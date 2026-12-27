# The Visual Handbook of Data & AI

**From Data To Decisions**

A first-principles visual journey from data to modern AI.

## Read the book

The [learning architecture](KNOWLEDGE_ARCHITECTURE.md) is the **single complete Table of Contents and learning map**. It defines all nine parts, the 132 candidate concepts, their intended order and their boundaries. Use it for the full reading sequence; this README is project orientation, not a second or partial contents list.

Reader-facing concept pages live in `pages/`. Each page embeds its approved visual note from `assets/` and links to the Table of Contents, previous concept and next concept. Topic blueprints in `topics/` are the source of truth for teaching content.

### Available reader pages

The following pages currently exist, listed in the same sequence as the learning architecture.

1. [FND-01 — Reality, Events and Observations](pages/001_reality-events-and-observations.md)
2. [FND-02 — Observation and Measurement](pages/002_observation-and-measurement.md)
3. [FND-03 — Entities, Attributes and Relationships](pages/003_entities-attributes-and-relationships.md)
4. [FND-04 — Data](pages/004_data.md)
5. [FND-05 — Information](pages/005_information.md)
6. [FND-06 — Context and Meaning](pages/006_context-and-meaning.md)
7. [FND-07 — Knowledge](pages/007_knowledge.md)
8. [FND-08 — Data Types, Values and Units](pages/008_data-types-values-and-units.md)
9. [FND-09 — Representation, Formats and Encoding](pages/009_representation-formats-and-encoding.md)
10. [FND-10 — Structured, Semi-Structured and Unstructured Data](pages/010_structured-semi-structured-and-unstructured-data.md)
11. [FND-11 — Metadata](pages/011_metadata.md)
12. [FND-12 — Schemas, Semantics and Vocabularies](pages/012_schemas-semantics-and-vocabularies.md)
13. [FND-13 — Bits, Bytes and Binary](pages/013_bits-bytes-and-binary.md)
14. [FND-14 — Computer Hardware](pages/014_computer-hardware.md)
15. [FND-15 — Memory and Storage](pages/015_memory-and-storage.md)
16. [FND-16 — Operating Systems and Processes](pages/016_operating-systems-and-processes.md)
17. [FND-17 — Programming Languages](pages/017_programming-languages.md)
18. [FND-18 — Algorithms](pages/018_algorithms.md)
19. [FND-25 — Containers and Serverless Computing](pages/025_containers-and-serverless-computing.md)
20. [FND-28 — Databases and Database Management Systems](pages/028_databases-and-database-management-systems.md)
21. [FND-37 — Streaming, Events and Change Data Capture](pages/037_streaming-events-and-change-data-capture.md)

### Available visual notes

These concepts have uploaded, author-approved visual notes and reader-facing pages. Open the reader page to view the image with its explanation and learning-sequence navigation.

- [FND-18 — Algorithms](pages/018_algorithms.md)
- [FND-25 — Containers and Serverless Computing](pages/025_containers-and-serverless-computing.md)
- [FND-28 — Databases and Database Management Systems](pages/028_databases-and-database-management-systems.md)
- [FND-37 — Streaming, Events and Change Data Capture](pages/037_streaming-events-and-change-data-capture.md)
- [FND-112 — Human-Centred AI Applications and Interaction](pages/112_human-centred-ai-applications-and-interaction.md)

## How a topic becomes a book page

Editorial development and isolated visual evaluation can proceed in parallel. A topic may enter an evaluation pilot once its teaching text, visual brief and series label are approved. Book-wide production remains gated separately. **Image generation is not an editorial discovery tool.**

1. **Author the learning journey.** Select concepts from [the learning architecture](KNOWLEDGE_ARCHITECTURE.md), the single canonical Table of Contents. Confirm prerequisites, purpose, boundaries and sequence.
2. **Complete teaching blueprints.** Use [the topic blueprint template](templates/TOPIC_TEMPLATE.md). Review each concept for understanding, connections, a meaningful example/process, why it matters and its important limits. Approve teaching text before moving to its visual brief.
3. **Complete and audit visual briefs.** Define the central mental model, primary example, reading path, essential labels, takeaway and omissions. Check adjacent topics and the full series for overlap, repeated metaphors and terminology drift.
4. **Freeze the shared visual identity.** Confirm series labels and reusable visual standards before image production. Record the identity and prompt versions so later changes can be traced.
5. **Run isolated evaluation pilots when a topic is ready.** A topic with approved teaching text, visual brief and exact series label may be generated and reviewed while editorial work continues. Inspect the candidate at full resolution, normal page size and thumbnail, and compare it with relevant neighbouring concepts. A pilot does not release book-wide production.
6. **Pass the book-wide production-readiness gate.** Audit teaching texts, briefs, labels and visual instructions together. Resolve global issues once and propagate corrections to all affected briefs before authorising production batches.
7. **Produce in controlled batches.** After the shared standard and book-wide gate are accepted, use the approved [visual-note prompt](templates/VISUAL_NOTE_PROMPT.md) and versioned briefs. Continue sequential text authoring in parallel.
8. **Publish and connect.** When the author uploads a correctly versioned PNG to `assets/`, treat it as author-approved artwork. Update the blueprint status, create or update its reader page in `pages/`, preserve earlier versions and verify TOC, previous and next links.

The detailed gates and change-control rules are in [the Visual Production Plan](VISUAL_PRODUCTION_PLAN.md). Individual topic approval does not bypass the book-wide production gate.

**The quality test:** Does every element earn its place by making the concept clearer? Keep the simplest explanation that remains accurate and complete for the page's purpose. Complexity is not a virtue; neither is oversimplification.

## Visual production standards

The [Project Bible](PROJECT_BIBLE.md) defines the shared teaching and visual standards. The [Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md) turns an approved blueprint into an image-generation instruction. The [Visual Note Audit and Revision Plan](pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md) records the first-eight audit and revision decisions.

## Project guide

- [Project rules and shared visual standards](PROJECT_BIBLE.md)
- [Book-wide visual production plan and readiness gates](VISUAL_PRODUCTION_PLAN.md)
- [Pass 7 — Part 2 completion batch](pilot/PASS_7_PART_2_COMPLETION.md)
- [Pass 8 — Part 3 editorial completion draft](pilot/PASS_8_PART_3_COMPLETION.md)
- [Topic architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Pilot plan](PILOT_PLAN.md)
- [Topic blueprint template](templates/TOPIC_TEMPLATE.md)
- [Aligned visual-note prompt](templates/VISUAL_NOTE_PROMPT.md)
- [AI handoff](CONTEXT_HANDOFF.md)

## Current status

- FND-01 to FND-08: approved original visual notes are preserved. Text briefs for FND-01 v03, FND-03 v02, FND-07 v02 and FND-08 v02 are approved for image generation.
- FND-09 to FND-12: topic blueprints and reader pages exist; visual notes await text/visual-plan approval and generation.
- FND-13 to FND-17: topic blueprints and reader pages exist; visual notes await their individual teaching and visual-brief approval gates. The Part 2 series label is confirmed as `COMPUTERS & SOFTWARE • FND-XX`.
- FND-18: Algorithms teaching text and visual brief are author-approved. `assets/algorithms-v01.png` is uploaded and linked from its reader page. The image currently carries the incorrect series label `FOUNDATIONS • FND-18`; retain this version and correct the label in a future revision. The approved label is `COMPUTERS & SOFTWARE • FND-18`.
- FND-19 to FND-24 and FND-26: teaching texts and visual briefs are author-approved after the integrated Pass 7 review. FND-19 and FND-23 are selected as the next isolated evaluation-pilot candidates; the remaining topics are approved for later representative selection.
- FND-25: Teaching text and visual brief approved; v01 image uploaded and author-approved; reader page created. Book-wide production release remains pending.
- FND-27 to FND-31: Pass 8 Group A integrated review complete. FND-27, FND-29, FND-30 and FND-31 teaching texts and visual briefs are approved for isolated evaluation pilots; FND-28 retains its approved v01 image and reader page. No images have yet been generated for FND-27, FND-29, FND-30 or FND-31.
- FND-32 to FND-38: Pass 8 Group B integrated review is complete. FND-32, FND-33, FND-34, FND-35, FND-36 and FND-38 teaching texts and visual briefs are approved for isolated evaluation pilots; FND-32 and FND-38 are selected as the next candidates. FND-37 retains its approved teaching/visual brief, uploaded v01 image and reader page.
- FND-39 to FND-43: Pass 8 Group C integrated review is complete. All five teaching texts and visual briefs are approved for isolated evaluation pilots; FND-40 and FND-43 are selected as the next candidates. The Part 3 series label is confirmed as `WORKING WITH DATA • FND-XX` and is propagated across all 17 Part 3 blueprints. Final all-17-topic coherence review passed on 27 December 2026; Part 3 editorially closed. Part 4 (FND-44 onward) is the next editorial sequence. Book-wide production release remains pending.
- FND-111: teaching text and visual brief are author-approved. Its confirmed label is `GENERATIVE AI • FND-111`; no image has been uploaded yet.
- FND-112: teaching text and visual brief are author-approved. `assets/human-centred-ai-applications-and-interaction-v01.png` is uploaded and linked from its reader page. Its confirmed label is `AGENTS & AI APPLICATIONS • FND-112`.

## Repository layout

```text
topics/       Teaching blueprints
pages/        Reader-facing concept pages
assets/       Approved visual-note images
pilot/        Pilot decisions and review history
templates/    Reusable authoring templates
```

Keep the root focused on the book map and essential project guidance. Commit directly to `main`.

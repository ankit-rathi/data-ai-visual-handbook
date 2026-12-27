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

## How a topic becomes a book page

Work in two tracks: complete the editorial system first, then release image production only after the book-wide standards have been validated. **Image generation is not an editorial discovery tool.**

1. **Author the learning journey.** Select concepts from [the learning architecture](KNOWLEDGE_ARCHITECTURE.md), the single canonical Table of Contents. Confirm prerequisites, purpose, boundaries and sequence.
2. **Complete teaching blueprints.** Use [the topic blueprint template](templates/TOPIC_TEMPLATE.md). Review each concept for understanding, connections, a meaningful example/process, why it matters and its important limits. Approve teaching text before moving to its visual brief.
3. **Complete and audit visual briefs.** Define the central mental model, primary example, reading path, essential labels, takeaway and omissions. Check adjacent topics and the full series for overlap, repeated metaphors and terminology drift.
4. **Freeze the shared visual identity.** Confirm series labels and reusable visual standards before image production. Record the identity and prompt versions so later changes can be traced.
5. **Pass the book-wide readiness gate.** Audit teaching texts, briefs, labels and visual instructions together. Resolve global issues once and propagate corrections to all affected briefs before spending image generations.
6. **Validate a representative pilot.** Generate a small set of concepts with different visual demands. Inspect each at full resolution, normal page size and thumbnail, and compare the set with adjacent concepts. Refine and author-approve the shared standard.
7. **Produce in controlled batches.** Only after the pilot and standard are accepted, use the approved [visual-note prompt](templates/VISUAL_NOTE_PROMPT.md) and versioned briefs. Continue sequential text authoring in parallel.
8. **Publish and connect.** After author approval, upload the correctly versioned PNG to the assets folder, update the blueprint status, create or update its reader page in pages, preserve earlier versions and verify TOC, previous and next links.

The detailed gates and change-control rules are in [the Visual Production Plan](VISUAL_PRODUCTION_PLAN.md). Individual topic approval does not bypass the book-wide production gate.

**The quality test:** Does every element earn its place by making the concept clearer? Keep the simplest explanation that remains accurate and complete for the page's purpose. Complexity is not a virtue; neither is oversimplification.

## Visual production standards

The [Project Bible](PROJECT_BIBLE.md) defines the shared teaching and visual standards. The [Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md) turns an approved blueprint into an image-generation instruction. The [Visual Note Audit and Revision Plan](pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md) records the first-eight audit and revision decisions.

## Project guide

- [Project rules and shared visual standards](PROJECT_BIBLE.md)
- [Book-wide visual production plan and readiness gates](VISUAL_PRODUCTION_PLAN.md)
- [Pass 7 — Part 2 completion batch](pilot/PASS_7_PART_2_COMPLETION.md)
- [Topic architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Pilot plan](PILOT_PLAN.md)
- [Topic blueprint template](templates/TOPIC_TEMPLATE.md)
- [Aligned visual-note prompt](templates/VISUAL_NOTE_PROMPT.md)
- [AI handoff](CONTEXT_HANDOFF.md)

## Current status

- FND-01 to FND-08: approved original visual notes are preserved. Text briefs for FND-01 v03, FND-03 v02, FND-07 v02 and FND-08 v02 are approved for image generation.
- FND-09 to FND-12: topic blueprints and reader pages exist; visual notes await text/visual-plan approval and generation.
- FND-13 to FND-17: topic blueprints and reader pages exist; visual notes await their individual teaching and visual-brief approval gates. The Part 2 series label is confirmed as `COMPUTERS & SOFTWARE • FND-XX`.
- FND-18: Algorithms teaching text and visual brief are author-approved. The confirmed visual label is `COMPUTERS & SOFTWARE • FND-18`; image generation is authorised but the image has not yet been generated.
- FND-19 to FND-26: Part 2 completion blueprints and visual briefs are drafted in Pass 7 for integrated author review. They are not approved; no images or reader pages have been created. Review the complete batch before beginning FND-27.
- FND-111 and FND-112: paired teaching text and their visual briefs are author-approved. Confirmed labels are `GENERATIVE AI • FND-111` (Part 7) and `AGENTS & AI APPLICATIONS • FND-112` (Part 8). Image generation is authorised for both; neither image has yet been generated.

## Repository layout

```text
topics/       Teaching blueprints
pages/        Reader-facing concept pages
assets/       Approved visual-note images
pilot/        Pilot decisions and review history
templates/    Reusable authoring templates
```

Keep the root focused on the book map and essential project guidance. Commit directly to `main`.

# The Visual Handbook of Data & AI

**From Data To Decisions**

A first-principles visual journey from data to modern AI.

## Read the book

The [learning architecture](KNOWLEDGE_ARCHITECTURE.md) is the complete Table of Contents and learning map. Reader-facing pages live in `pages/`; each page embeds its approved visual note from `assets/` and links to the previous and next concepts.

### Part 1 — Understanding the world and data
1. [Reality, events and observations](pages/reality-events-and-observations.md)
2. [Observation and measurement](pages/observation-and-measurement.md)
3. [Entities, attributes and relationships](pages/entities-attributes-and-relationships.md)
4. [Data](pages/data.md)
5. [Information](pages/information.md)
6. [Context and meaning](pages/context-and-meaning.md)
7. [Knowledge](pages/knowledge.md)
8. [Data types, values and units](pages/data-types-values-and-units.md)
9. [Representation, formats and encoding](pages/representation-formats-and-encoding.md)
10. [Structured, semi-structured and unstructured data](pages/structured-semi-structured-and-unstructured-data.md)
11. [Metadata](pages/metadata.md)
12. [Schemas, semantics and vocabularies](pages/schemas-semantics-and-vocabularies.md)

### Part 2 — Understanding computers and software
13. [Bits, bytes and binary](pages/bits-bytes-and-binary.md)
14. [Computer hardware](pages/computer-hardware.md)
15. [Memory and storage](pages/memory-and-storage.md)
16. [Operating systems and processes](pages/operating-systems-and-processes.md)
17. [Programming languages](pages/programming-languages.md)
18. [Algorithms](pages/algorithms.md)

### Part 3 — Working with data
26. [Files and object storage](pages/files-and-object-storage.md)
27. [Databases and database management systems](pages/databases-and-database-management-systems.md)
28. [Relational data, tables, keys and constraints](pages/relational-data-tables-keys-and-constraints.md)
29. [Non-relational databases](pages/non-relational-databases.md)
30. [Data modelling](pages/data-modelling.md)
31. [SQL and queries](pages/sql-and-queries.md)
32. [Data ingestion](pages/data-ingestion.md)
33. [Data transformation](pages/data-transformation.md)
34. [ETL and ELT](pages/etl-and-elt.md)
35. [Batch processing](pages/batch-processing.md)
36. [Streaming, events and change data capture](pages/streaming-events-and-change-data-capture.md)
37. [Data pipelines and orchestration](pages/data-pipelines-and-orchestration.md)
38. [Warehouses, data lakes and lakehouses](pages/warehouses-data-lakes-and-lakehouses.md)
39. [Data formats, partitioning and compression](pages/data-formats-partitioning-and-compression.md)
40. [Distributed processing and query engines](pages/distributed-processing-and-query-engines.md)
41. [Testing, deployment and operating data systems](pages/testing-deployment-and-operating-data-systems.md)

*Parts 3–9 remain in the learning architecture and will be linked here as their reader pages are authored.*

## How a topic becomes a book page

Work in this order. **Do the thinking and review in text before generating an image.**

1. **Choose the concept.** Select the next topic from [the learning architecture](KNOWLEDGE_ARCHITECTURE.md). Confirm its place, prerequisites and purpose.
2. **Draft the topic blueprint.** Use [the topic blueprint template](templates/TOPIC_TEMPLATE.md) to define the central idea, beginner explanation, example, limits and what belongs elsewhere.
3. **Check the whole learning journey.** Compare the draft with the architecture and relevant existing, previous and next blueprints. Identify missing coverage, overlap, repeated examples and concepts being taught too early. Refine the architecture only when a genuine gap or boundary problem is found.
4. **Simplify and approve the teaching.** Keep one clear teaching responsibility for the page. Remove material that does not help explain it; move useful nuance to the reader page. Check that a beginner can understand the idea without making it inaccurate. The author approves the text.
5. **Approve the visual brief.** Decide what the image must communicate, its main visual and reading path, essential wording and what to leave out. Check it beside adjacent topics. Do not generate exploratory images to solve a writing problem.
6. **Generate and inspect.** Use the [visual-note prompt](templates/VISUAL_NOTE_PROMPT.md) with the approved blueprint and brief. Generate one candidate. Inspect full resolution, normal page size and thumbnail; check accuracy, spelling, legibility, balance and coherence with neighbouring pages. Revise only meaningful issues.
7. **Publish and connect.** After author approval, upload the correctly versioned PNG to `assets/`, update the blueprint status, create or update its reader page in `pages/`, add navigation and update this README when needed. Preserve earlier approved versions.

**The quality test:** Does every element earn its place by making the concept clearer? Keep the simplest explanation that remains accurate and complete for the page's purpose. Complexity is not a virtue; neither is oversimplification.

## Visual production standards

The [Project Bible](PROJECT_BIBLE.md) defines the shared teaching and visual standards. The [Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md) turns an approved blueprint into an image-generation instruction. The [Visual Note Audit and Revision Plan](pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md) records the first-eight audit and revision decisions.

## Project guide

- [Project rules and shared visual standards](PROJECT_BIBLE.md)
- [Topic architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Pilot plan](PILOT_PLAN.md)
- [Topic blueprint template](templates/TOPIC_TEMPLATE.md)
- [Aligned visual-note prompt](templates/VISUAL_NOTE_PROMPT.md)
- [AI handoff](CONTEXT_HANDOFF.md)

## Current status

- FND-01 to FND-08: approved original visual notes are preserved. Text briefs for FND-01 v03, FND-03 v02, FND-07 v02 and FND-08 v02 are approved for image generation.
- FND-09 to FND-12: topic blueprints and reader pages exist; visual notes await text/visual-plan approval and generation.
- FND-13 to FND-17: topic blueprints and reader pages exist; visual notes await author review and generation. Resolve the Part 2 visual header convention before generating these images.
- FND-18 onward: remaining concepts are listed in the learning architecture; create blueprints and reader pages in sequence after checking adjacent topics.

## Repository layout

```text
topics/       Teaching blueprints
pages/        Reader-facing concept pages
assets/       Approved visual-note images
pilot/        Pilot decisions and review history
templates/    Reusable authoring templates
```

Keep the root focused on the book map and essential project guidance. Commit directly to `main`.

# The Visual Handbook of Data & AI

**From Data To Decisions**

A first-principles visual journey from data to modern AI.

## Read the book

The [learning architecture](KNOWLEDGE_ARCHITECTURE.md) is the complete Table of Contents and learning map. Reader-facing pages live in `pages/`; each page embeds its approved visual note from `assets/` and links to the previous and next concept.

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

## Visual production and review

The visual production standard is maintained in [Project Bible](PROJECT_BIBLE.md) and [Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md). The first-eight-concept audit, preferred-version decisions and step-by-step revision workflow are recorded in [Visual Note Audit and Revision Plan](pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md).

Current audit direction: retain FND-02 and FND-04; prefer FND-01 v02, FND-05 v02 and FND-06 v02; simplify FND-03; regenerate FND-07 and FND-08. Existing uploaded assets remain author-approved; the audit does not delete or overwrite variants.

## Project guide

- [Project rules and shared visual standards](PROJECT_BIBLE.md)
- [Topic architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Pilot plan](PILOT_PLAN.md)
- [Topic blueprint template](templates/TOPIC_TEMPLATE.md)
- [Aligned visual-note prompt](templates/VISUAL_NOTE_PROMPT.md)
- [AI handoff](CONTEXT_HANDOFF.md)

## Current status

- FND-01 to FND-08: author-approved visual notes are in `assets/` and displayed through their reader pages.
- FND-09 to FND-12: topic blueprints and reader pages exist; visual notes await manual upload.
- FND-13 to FND-17: topic blueprints and reader pages now exist; visual notes await author review and later generation.
- FND-18 onward: remaining concepts are listed in the learning architecture; reader pages and blueprints will be authored in sequence.

## Repository layout

```text
topics/       Teaching blueprints
pages/        Reader-facing concept pages
assets/       Approved visual-note images
pilot/        Pilot decisions and review history
templates/    Reusable authoring templates
```

Keep the root focused on the book map and essential project guidance. Commit directly to `main`.

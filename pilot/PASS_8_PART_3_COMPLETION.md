# Pass 8 — Part 3 Editorial Completion Draft: FND-27 to FND-43

**Date:** 27 December 2026  
**Status:** Complete first-draft teaching and visual-brief set prepared for integrated author review. FND-28 and FND-37 were subsequently approved for isolated evaluation pilots; their v01 artwork has been uploaded and author-approved. All other FND-27–FND-43 topics remain pending integrated review.  
**Scope:** Part 3 — Working with Data; 17 concepts, in the canonical order in `KNOWLEDGE_ARCHITECTURE.md`.

## Editorial intent

Part 3 moves from the computing foundations in Part 2 into the practical lifecycle of data: storing it, managing it, modelling it, querying it, receiving and transforming it, processing it, organising analytical platforms, testing it and operating data systems.

The sequence should help a beginner see data work as a connected system rather than a catalogue of tools. Each topic has one primary teaching responsibility; the visual note should establish its central mental model and the companion page should carry fuller explanation and qualifications.

## Work prepared

All 17 topic blueprints are in `topics/`. Each includes a purpose, teaching responsibility, core explanation, example, limits, boundaries, draft visual brief, companion-page intent and explicit approval status.

| ID | Concept | Primary teaching responsibility |
|---|---|---|
| FND-27 | Files and Object Storage | Named files and object-based storage as distinct ways to store and access content |
| FND-28 | Databases and Database Management Systems | Organised data versus the software that manages it |
| FND-29 | Data Modelling | Representing domain concepts, properties and relationships for a purpose |
| FND-30 | Relational Data, Tables, Keys and Constraints | Tables, row identity, relationships and integrity rules |
| FND-31 | Non-Relational Databases | Document, key-value, wide-column and graph models by access pattern |
| FND-32 | SQL and Queries | Declarative requests, filtering, joins, grouping and result sets |
| FND-33 | Data Ingestion | Bringing data from sources into a target system |
| FND-34 | Data Transformation | Changing data into a form suited to a defined use |
| FND-35 | ETL and ELT | Where transformation occurs relative to loading |
| FND-36 | Batch Processing | Processing a bounded group of records together |
| FND-37 | Streaming, Events and Change Data Capture | Continuous event flows and captured source changes |
| FND-38 | Data Pipelines and Orchestration | Connected data tasks versus coordination of their execution |
| FND-39 | Warehouses, Data Lakes and Lakehouses | Analytical data architecture patterns and their trade-offs |
| FND-40 | Data Formats, Partitioning and Compression | Representation, data layout and storage/transfer efficiency |
| FND-41 | Distributed Processing and Query Engines | Parallel work, query planning, coordination and result combination |
| FND-42 | Testing Data Systems | Testing data, transformations and pipelines against explicit expectations |
| FND-43 | Deploying and Operating Data Systems | Release, runtime operation, monitoring, incident response and controlled change |

## Integrated sequence and boundary audit

The draft sequence is coherent at a high level:

1. **Storage and database foundations (FND-27–31):** files/objects → DBMS → domain modelling → relational structures → non-relational alternatives.
2. **Query and data movement (FND-32–35):** SQL → ingestion → transformation → ETL/ELT.
3. **Processing and coordination (FND-36–38):** batch → streaming/events/CDC → pipelines/orchestration.
4. **Analytical platform and execution (FND-39–41):** warehouse/lake/lakehouse → formats/layout → distributed processing/query engines.
5. **Confidence and operation (FND-42–43):** test expected behaviour → deploy and operate the system.

### Review carefully

- **FND-27 vs FND-28:** files and objects are storage units/access models; databases add managed organisation, querying, integrity and concurrent updates.
- **FND-29 vs FND-30:** modelling describes the domain; relational structures implement one kind of model using tables, keys and constraints.
- **FND-30 vs FND-31:** relational is one database model; non-relational families are alternatives for different data shapes and access patterns, not a universal replacement.
- **FND-33 vs FND-34 vs FND-35:** ingestion brings data in; transformation changes it; ETL/ELT describes where transformation sits in a load pattern.
- **FND-36 vs FND-37:** batch groups bounded work; streaming handles event flows over time. CDC is a source-change capture mechanism, not a synonym for all streaming.
- **FND-38 vs FND-43:** orchestration coordinates pipeline tasks; deployment and operations manage the production system and its ongoing service.
- **FND-39 vs FND-40 vs FND-41:** architecture pattern, physical/logical data layout, and execution engine are different layers.
- **FND-42 vs FND-43:** tests check defined expectations; operations observe and manage a running service. A green job is not proof of correct data.

## Cross-part hand-off

FND-26 introduces identity, authentication and authorisation. FND-27 applies the need for controlled access to stored files and objects. FND-43 closes Part 3 with dependable operation and prepares for Part 4's broader data architecture, domains, ownership and platform organisation.

**Important dependency:** FND-19–FND-26 remain an unapproved Part 2 draft batch. Part 3 is prepared as a downstream editorial draft only. Its prerequisites and the FND-26 → FND-27 hand-off must be revalidated after the author reviews and accepts Pass 7. This pass does not approve or bypass Part 2.

## Visual identity issue — blocking before image work

The Project Bible now confirms the Part 3 series label as `WORKING WITH DATA • FND-XX`. FND-28 and FND-37 use the exact labels in their approved briefs and uploaded artwork. The confirmed label must be propagated to the remaining Part 3 blueprints as they are reviewed; no topic should render a guessed or inconsistent label.

FND-28 and FND-37 have individual evaluation-pilot approval and author-approved v01 artwork. This does not approve the remaining Part 3 topics or release book-wide production.

## Book-wide consistency and production considerations

- Keep `KNOWLEDGE_ARCHITECTURE.md` as the sole canonical TOC; this pass makes no architecture or numbering change.
- Preserve the distinction between conceptual teaching and vendor/tool implementation.
- Use the same familiar data examples only where they create continuity; do not turn every page into the same garden or retail illustration.
- Visual compositions should vary: storage contrast, entity model, table relationships, query flow, source-to-target movement, process comparison, event stream, dependency graph, architecture landscape, partition layout, parallel execution, test checkpoints and operational lifecycle.
- The visual identity remains concept-led and flexible. No fixed panel count, word quota or diagram quota is introduced.
- Reader-facing pages are not created in this pass. Create them after the author approves the teaching batch.

## Approval state

- FND-28 and FND-37 teaching texts and visual briefs: approved for isolated evaluation pilots; v01 artwork uploaded and author-approved; reader pages created.
- FND-27, FND-29–FND-36 and FND-38–FND-43: draft; author approval pending.
- Part 3 series label: confirmed in Project Bible as `WORKING WITH DATA • FND-XX`; propagate and verify it in remaining blueprints during review.
- Architecture changes: none proposed in this pass.
- Images: FND-28 and FND-37 v01 uploaded and author-approved; no other images authorised.
- Reader pages: created for FND-28 and FND-37 only; others remain pending individual approval.
- Part 2 Pass 7: still awaiting integrated author review; it remains the immediate upstream dependency.

## Recommended review order

1. Review Pass 7 (FND-19–FND-26) and confirm the Part 2 → Part 3 hand-off.
2. Review Part 3 group A, FND-27–FND-31 (storage and database foundations).
3. Review group B, FND-32–FND-38 (query, movement and processing).
4. Review group C, FND-39–FND-43 (analytical platforms, testing and operations).
5. Review all 17 together for depth, redundancy, missing prerequisites, example continuity and sequence.
6. Confirm the Part 3 series label before approving any visual briefs.

**Next action:** author review of this draft batch. Do not begin Part 4 blueprints until Part 3's teaching sequence and hand-off have been accepted.

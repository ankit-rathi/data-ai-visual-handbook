# Pass 8 — Part 3 Editorial Completion: FND-27 to FND-43

**Date:** 27 December 2026  
**Status:** Pass 8 integrated editorial review of all three Part 3 groups (FND-27–FND-43) is complete. Group A and Group B approvals are recorded below. Group C FND-39–FND-43 teaching texts and visual briefs are author-approved for isolated evaluation pilots. FND-28 and FND-37 retain their previously approved v01 artwork and reader pages. The final all-17-topic coherence review is complete and accepted; book-wide production release remains pending.  
**Scope:** Part 3 — Working with Data; 17 concepts, in the canonical order in `KNOWLEDGE_ARCHITECTURE.md`.

## Editorial intent

Part 3 moves from the computing foundations in Part 2 into the practical lifecycle of data: storing it, managing it, modelling it, querying it, receiving and transforming it, processing it, organising analytical platforms, testing it and operating data systems.

The sequence should help a beginner see data work as a connected system rather than a catalogue of tools. Each topic has one primary teaching responsibility; the visual note should establish its central mental model and the companion page should carry fuller explanation and qualifications.

## Work prepared

All 17 topic blueprints are in `topics/`. Each includes a purpose, teaching responsibility, core explanation, example, limits, boundaries, approved visual brief, companion-page intent and explicit approval status.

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

The sequence is coherent at a high level:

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

**Upstream dependency resolved:** Pass 7 (FND-19–FND-26) has been completed and approved. The FND-26 → FND-27 hand-off has therefore been accepted: identity and access concepts precede applying access controls to stored files and objects.

## Visual identity and pilot status

The Project Bible confirms the Part 3 series label as `WORKING WITH DATA • FND-XX`, propagated to all 17 Part 3 blueprints. Group A's four newly approved visual briefs use their exact topic labels. FND-28 and FND-37 retain their uploaded, author-approved v01 artwork and reader pages. Group A approvals authorise isolated evaluation pilots only; they do not release book-wide production.

## Book-wide consistency and production considerations

- Keep `KNOWLEDGE_ARCHITECTURE.md` as the sole canonical TOC; this pass makes no architecture or numbering change.
- Preserve the distinction between conceptual teaching and vendor/tool implementation.
- Use the same familiar data examples only where they create continuity; do not turn every page into the same garden or retail illustration.
- Visual compositions should vary: storage contrast, entity model, table relationships, query flow, source-to-target movement, process comparison, event stream, dependency graph, architecture landscape, partition layout, parallel execution, test checkpoints and operational lifecycle.
- The visual identity remains concept-led and flexible. No fixed panel count, word quota or diagram quota is introduced.
- Reader-facing pages are not created in this pass. Create them after the author approves the teaching batch.

## Approval state

- **Group A — FND-27–FND-31:** integrated editorial review complete. FND-27, FND-29, FND-30 and FND-31 teaching texts and visual briefs author-approved for isolated evaluation pilots. FND-28 retains its previously approved teaching/visual brief, uploaded v01 image and reader page.
- **Group B — FND-32–FND-38:** integrated editorial review complete. FND-32, FND-33, FND-34, FND-35, FND-36 and FND-38 teaching texts and visual briefs are author-approved for isolated evaluation pilots. FND-37 retains its previously approved teaching/visual brief, uploaded v01 image and reader page. FND-36's erroneous forward prerequisite on FND-38 was removed; batch processing does not depend on orchestration.
- **Group C — FND-39–FND-43:** integrated editorial review complete. All five teaching texts and visual briefs are author-approved for isolated evaluation pilots. FND-40 and FND-43 were selected as Group C visual-evaluation candidates at the time of Pass 8; the current book-wide representative pilot proposal is maintained in `VISUAL_PRODUCTION_PLAN.md`.
- Part 3 series label: confirmed in Project Bible as `WORKING WITH DATA • FND-XX` and propagated to all 17 Part 3 blueprints.
- Architecture changes: none proposed; canonical sequence and numbering unchanged.
- Images: FND-28 and FND-37 v01 uploaded and author-approved. FND-27, FND-29, FND-30 and FND-31 are authorised for evaluation-pilot generation. FND-32, FND-33, FND-34, FND-35, FND-36 and FND-38 are also authorised; FND-32 and FND-38 were selected as the Group B candidates. FND-39, FND-40, FND-41, FND-42 and FND-43 are now authorised for isolated evaluation-pilot generation; FND-40 and FND-43 are selected as the Group C candidates. Candidate images remain outside assets until author review and acceptance.
- Reader pages: created for FND-28 and FND-37 only. Create the other pages after their images are uploaded and author-approved.
- Part 2 Pass 7: complete; upstream dependency resolved.

## Integrated review order and next action

1. ~~Pass 7 — Part 2 hand-off~~ Complete.
2. ~~Pass 8 Group A — FND-27–FND-31~~ Complete.
3. ~~Pass 8 Group B — FND-32–FND-38~~ Complete. FND-32 and FND-38 selected as the next visual-evaluation candidates.
4. ~~Pass 8 Group C — FND-39–FND-43~~ Complete.
5. ~~Final Part 3 coherence review~~ Complete; the final all-17-topic review and accepted outcome are recorded below.


## Pass 8 Group B — integrated review completion

**Review date:** 27 December 2026  
**Decision:** Approved for isolated visual-evaluation pilots; no architecture or numbering change.

The Group B learning progression is accepted:

- **FND-32 — SQL and Queries:** declarative requests over relational data; filtering, joining and result sets.
- **FND-33 — Data Ingestion:** receiving and landing data from sources, with arrival context distinct from trust/readiness.
- **FND-34 — Data Transformation:** explicit rules that change data for a defined use, including the assumptions and meaning changes those rules can introduce.
- **FND-35 — ETL and ELT:** where transformation occurs relative to loading; a pattern comparison, not a product choice or universal hierarchy.
- **FND-36 — Batch Processing:** bounded groups processed together; not inherently slow or necessarily daily.
- **FND-37 — Streaming, Events and Change Data Capture:** existing approval and v01 artwork/page preserved without reopening.
- **FND-38 — Data Pipelines and Orchestration:** connected tasks and the coordination of dependencies, timing and failure handling.

### Integrated boundary decisions

- SQL is the query language responsibility; it does not become a DBMS administration or query-engine internals lesson.
- Ingestion brings data into a target; transformation changes it for a purpose; ETL/ELT compares the placement of that transformation around loading.
- Batch and streaming are processing patterns. Neither defines the full pipeline or orchestration architecture.
- CDC remains one source of change events, not a synonym for streaming as a whole.
- Pipeline tasks perform work; orchestration coordinates their execution. Production deployment and ongoing system operation remain FND-43.
- FND-36's prerequisite list was corrected to remove FND-38. Batch processing can be scheduled or triggered without requiring the orchestration concept to have been taught first.

### Visual evaluation candidates selected at the time of this group review

- **FND-32 — SQL and Queries:** query/result visual over two related tables; tests legible relational structure and concise annotated flow.
- **FND-38 — Data Pipelines and Orchestration:** dependency graph with a controlled failure/retry path; tests a system/process composition distinct from FND-32.

The two candidates were selected to test different visual demands at the time of the Group B review. This group-level selection is historical; the current proposed representative pilot set is FND-38, FND-19 and FND-111 as recorded in `VISUAL_PRODUCTION_PLAN.md`. Do not generate candidates or upload them to `assets/` without following the current plan and author release.

### Approval state

FND-32, FND-33, FND-34, FND-35, FND-36 and FND-38 teaching texts and visual briefs are author-approved for isolated evaluation pilots. FND-37's existing approval, v01 image and reader page remain intact. Book-wide production release remains pending.


## Pass 8 Group C — integrated review completion

**Review date:** 27 December 2026  
**Decision:** Approved for isolated visual-evaluation pilots; no architecture or numbering change.

The Group C learning progression is accepted:

- **FND-39 — Warehouses, Data Lakes and Lakehouses:** analytical storage/management patterns with overlapping capabilities and different emphases.
- **FND-40 — Data Formats, Partitioning and Compression:** three distinct but interacting choices affecting representation, access and storage/transfer size.
- **FND-41 — Distributed Processing and Query Engines:** query planning and parallel execution across workers, including coordination and data-movement costs.
- **FND-42 — Testing Data Systems:** evidence that explicit expectations hold for defined cases at data, transformation and pipeline levels.
- **FND-43 — Deploying and Operating Data Systems:** release of a tested version and continuing responsibility for dependable live service, incident response and controlled change.

### Integrated boundary decisions

- FND-39 concerns analytical storage/management patterns; FND-40 concerns representation and physical layout; FND-41 concerns execution. These are related layers, not competing definitions of a data platform.
- Format, partitioning and compression are distinct choices, not sequential mandatory stages. Row/column orientation is not the same distinction as text/binary.
- SQL (FND-32) expresses a request; the query engine plans and executes it. Not every query engine is distributed, and distributed processing is broader than query engines.
- FND-42 tests explicit expectations and cases. FND-43 releases and operates the live service. Passing tests and green job status are not proof of all data correctness.
- FND-43 distinguishes system-health signals from data/service outcomes and prepares for Part 4's quality, observability, ownership and architecture topics without duplicating them.
- No changes to the canonical concept order, numbering or Part 3 scope were warranted.

### Visual evaluation candidates

- **FND-40 — Data Formats, Partitioning and Compression:** tests whether three related but distinct layout choices can be taught without falsely turning them into a single pipeline.
- **FND-43 — Deploying and Operating Data Systems:** tests a lifecycle composition with separate service-health and data-outcome signals.

The two candidates were selected to test different visual demands at the time of the Group C review. This group-level selection is historical; the current proposed representative pilot set is FND-38, FND-19 and FND-111 as recorded in `VISUAL_PRODUCTION_PLAN.md`. Do not generate candidates or upload them to `assets/` without following the current plan and author release.

### Approval state

FND-39, FND-40, FND-41, FND-42 and FND-43 teaching texts and visual briefs are author-approved for isolated evaluation pilots. Images are not yet generated; book-wide production release remains pending. The final all-17-topic Part 3 coherence review was subsequently completed and passed in the section below.


## Final all-17-topic coherence review — 27 December 2026

**Decision: Part 3 editorial coherence gate passed.** The complete FND-27–FND-43 sequence was reviewed as one learning journey against the canonical architecture, Project Bible, Visual Production Plan, adjacent FND-26 hand-off and FND-44 transition. No concept additions, removals, renumbering or reordering are required.

### Integrated findings

- **Learning progression:** The sequence moves coherently from storage and database foundations (27–31), through querying and data movement (32–35), processing patterns and coordination (36–38), analytical storage and execution (39–41), then testing and production operation (42–43).
- **Prerequisites and hand-offs:** All stated prerequisites point to earlier concepts. The FND-26 → FND-27 access-control hand-off is appropriate; FND-43 closes the implementation-focused part and opens the organisational architecture questions in FND-44.
- **Boundaries:** The important distinctions remain intact: files/objects vs managed databases; domain modelling vs relational implementation; relational vs non-relational models; ingestion vs transformation vs ETL/ELT; bounded batch vs continuous event flow; CDC vs streaming; pipeline tasks vs orchestration; architecture pattern vs data layout vs execution; testing vs production operation.
- **No material duplication:** Repeated retail, library and operational examples are used to clarify different responsibilities rather than repeat the same lesson. Companion pages remain the place for nuance beyond the central visual.
- **Technical accuracy:** The reviewed explanations appropriately qualify system-dependent guarantees, ordering, retries, data correctness, scalability, compression and architectural overlap. No universal product or performance claims are introduced.
- **Visual identity:** All Part 3 blueprints use the confirmed `WORKING WITH DATA • FND-XX` convention. The visual briefs remain concept-led and flexible; no density, word-count or composition quotas were added.
- **Existing published work:** FND-28 and FND-37 author-approved artwork and reader pages remain preserved. No reader pages are created for unillustrated pilot topics.

### Editorial watchpoints (non-blocking for this gate)

1. FND-36 and FND-38 use concise process-led core explanations. During companion-page drafting, expand the bounded-batch lifecycle and the distinction between pipeline work and orchestration control with a little more explanatory connective tissue; do not add new scope.
2. FND-43 mentions ownership, access and backup/recovery as operational responsibilities. Keep these as brief operational context; leave organisational ownership/stewardship to Part 4 and security/privacy treatment to Part 9.
3. FND-39–FND-41 should retain the three-layer distinction when illustrated: analytical architecture pattern, physical/logical data layout, and execution engine. Avoid collapsing these into one generic “data platform” diagram.

These are companion-page and visual-execution cautions, not reasons to reopen the approved teaching scopes or delay isolated evaluation pilots.

### Cross-part status reconciliation

The Pass 7 completion record confirms FND-26 teaching text and visual brief were author-approved. Its topic blueprint carried an outdated draft-status line. That metadata has been reconciled to the already-approved Pass 7 decision; no FND-26 teaching content or Part 2 architecture was changed.

### Gate outcome

- Part 3 editorial coherence: **Passed**.
- FND-27–FND-43 topic-level isolated evaluation-pilot approvals: **preserved**.
- FND-28 and FND-37 author-approved artwork and reader pages: **preserved**.
- Book-wide visual identity freeze and production release: **not granted**; remain governed by the separate Visual Production Plan.
- Next editorial gate: begin Part 4 (FND-44 onward), retaining the watchpoints above and continuing isolated visual pilots in parallel.

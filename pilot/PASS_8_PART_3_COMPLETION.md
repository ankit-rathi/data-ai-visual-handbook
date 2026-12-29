# Pass 8 — Part 3 Editorial Completion: DNAI-027 to DNAI-043

**Date:** 27 December 2026  
**Status:** Pass 8 integrated editorial review of all three Part 3 groups (DNAI-027–DNAI-043) is complete. Group A and Group B approvals are recorded below. Group C DNAI-039–DNAI-043 teaching texts and visual briefs are author-approved for isolated evaluation pilots. DNAI-028 and DNAI-037 retain their previously approved v01 artwork and reader pages. The final all-17-topic coherence review is complete and accepted; book-wide production release remains pending.  
**Scope:** Part 3 — Working with Data; 17 concepts, in the canonical order in `KNOWLEDGE_ARCHITECTURE.md`.

## Editorial intent

Part 3 moves from the computing foundations in Part 2 into the practical lifecycle of data: storing it, managing it, modelling it, querying it, receiving and transforming it, processing it, organising analytical platforms, testing it and operating data systems.

The sequence should help a beginner see data work as a connected system rather than a catalogue of tools. Each topic has one primary teaching responsibility; the visual note should establish its central mental model and the companion page should carry fuller explanation and qualifications.

## Work prepared

All 17 topic blueprints are in `topics/`. Each includes a purpose, teaching responsibility, core explanation, example, limits, boundaries, approved visual brief, companion-page intent and explicit approval status.

| ID | Concept | Primary teaching responsibility |
|---|---|---|
| DNAI-027 | Files and Object Storage | Named files and object-based storage as distinct ways to store and access content |
| DNAI-028 | Databases and Database Management Systems | Organised data versus the software that manages it |
| DNAI-029 | Data Modelling | Representing domain concepts, properties and relationships for a purpose |
| DNAI-030 | Relational Data, Tables, Keys and Constraints | Tables, row identity, relationships and integrity rules |
| DNAI-031 | Non-Relational Databases | Document, key-value, wide-column and graph models by access pattern |
| DNAI-032 | SQL and Queries | Declarative requests, filtering, joins, grouping and result sets |
| DNAI-033 | Data Ingestion | Bringing data from sources into a target system |
| DNAI-034 | Data Transformation | Changing data into a form suited to a defined use |
| DNAI-035 | ETL and ELT | Where transformation occurs relative to loading |
| DNAI-036 | Batch Processing | Processing a bounded group of records together |
| DNAI-037 | Streaming, Events and Change Data Capture | Continuous event flows and captured source changes |
| DNAI-038 | Data Pipelines and Orchestration | Connected data tasks versus coordination of their execution |
| DNAI-039 | Warehouses, Data Lakes and Lakehouses | Analytical data architecture patterns and their trade-offs |
| DNAI-040 | Data Formats, Partitioning and Compression | Representation, data layout and storage/transfer efficiency |
| DNAI-041 | Distributed Processing and Query Engines | Parallel work, query planning, coordination and result combination |
| DNAI-042 | Testing Data Systems | Testing data, transformations and pipelines against explicit expectations |
| DNAI-043 | Deploying and Operating Data Systems | Release, runtime operation, monitoring, incident response and controlled change |

## Integrated sequence and boundary audit

The sequence is coherent at a high level:

1. **Storage and database foundations (DNAI-027–31):** files/objects → DBMS → domain modelling → relational structures → non-relational alternatives.
2. **Query and data movement (DNAI-032–35):** SQL → ingestion → transformation → ETL/ELT.
3. **Processing and coordination (DNAI-036–38):** batch → streaming/events/CDC → pipelines/orchestration.
4. **Analytical platform and execution (DNAI-039–41):** warehouse/lake/lakehouse → formats/layout → distributed processing/query engines.
5. **Confidence and operation (DNAI-042–43):** test expected behaviour → deploy and operate the system.

### Review carefully

- **DNAI-027 vs DNAI-028:** files and objects are storage units/access models; databases add managed organisation, querying, integrity and concurrent updates.
- **DNAI-029 vs DNAI-030:** modelling describes the domain; relational structures implement one kind of model using tables, keys and constraints.
- **DNAI-030 vs DNAI-031:** relational is one database model; non-relational families are alternatives for different data shapes and access patterns, not a universal replacement.
- **DNAI-033 vs DNAI-034 vs DNAI-035:** ingestion brings data in; transformation changes it; ETL/ELT describes where transformation sits in a load pattern.
- **DNAI-036 vs DNAI-037:** batch groups bounded work; streaming handles event flows over time. CDC is a source-change capture mechanism, not a synonym for all streaming.
- **DNAI-038 vs DNAI-043:** orchestration coordinates pipeline tasks; deployment and operations manage the production system and its ongoing service.
- **DNAI-039 vs DNAI-040 vs DNAI-041:** architecture pattern, physical/logical data layout, and execution engine are different layers.
- **DNAI-042 vs DNAI-043:** tests check defined expectations; operations observe and manage a running service. A green job is not proof of correct data.

## Cross-part hand-off

DNAI-026 introduces identity, authentication and authorisation. DNAI-027 applies the need for controlled access to stored files and objects. DNAI-043 closes Part 3 with dependable operation and prepares for Part 4's broader data architecture, domains, ownership and platform organisation.

**Upstream dependency resolved:** Pass 7 (DNAI-019–DNAI-026) has been completed and approved. The DNAI-026 → DNAI-027 hand-off has therefore been accepted: identity and access concepts precede applying access controls to stored files and objects.

## Visual identity and pilot status

The Project Bible confirms the Part 3 series label as `WORKING WITH DATA • DNAI-XXX`, propagated to all 17 Part 3 blueprints. Group A's four newly approved visual briefs use their exact topic labels. DNAI-028 and DNAI-037 retain their uploaded, author-approved v01 artwork and reader pages. Group A approvals authorise isolated evaluation pilots only; they do not release book-wide production.

## Book-wide consistency and production considerations

- Keep `KNOWLEDGE_ARCHITECTURE.md` as the sole canonical TOC; this pass makes no architecture or numbering change.
- Preserve the distinction between conceptual teaching and vendor/tool implementation.
- Use the same familiar data examples only where they create continuity; do not turn every page into the same garden or retail illustration.
- Visual compositions should vary: storage contrast, entity model, table relationships, query flow, source-to-target movement, process comparison, event stream, dependency graph, architecture landscape, partition layout, parallel execution, test checkpoints and operational lifecycle.
- The visual identity remains concept-led and flexible. No fixed panel count, word quota or diagram quota is introduced.
- Reader-facing pages are not created in this pass. Create them after the author approves the teaching batch.

## Approval state

- **Group A — DNAI-027–DNAI-031:** integrated editorial review complete. DNAI-027, DNAI-029, DNAI-030 and DNAI-031 teaching texts and visual briefs author-approved for isolated evaluation pilots. DNAI-028 retains its previously approved teaching/visual brief, uploaded v01 image and reader page.
- **Group B — DNAI-032–DNAI-038:** integrated editorial review complete. DNAI-032, DNAI-033, DNAI-034, DNAI-035, DNAI-036 and DNAI-038 teaching texts and visual briefs are author-approved for isolated evaluation pilots. DNAI-037 retains its previously approved teaching/visual brief, uploaded v01 image and reader page. DNAI-036's erroneous forward prerequisite on DNAI-038 was removed; batch processing does not depend on orchestration.
- **Group C — DNAI-039–DNAI-043:** integrated editorial review complete. All five teaching texts and visual briefs are author-approved for isolated evaluation pilots. DNAI-040 and DNAI-043 were selected as Group C visual-evaluation candidates at the time of Pass 8; the current book-wide representative pilot proposal is maintained in `VISUAL_PRODUCTION_PLAN.md`.
- Part 3 series label: confirmed in Project Bible as `WORKING WITH DATA • DNAI-XXX` and propagated to all 17 Part 3 blueprints.
- Architecture changes: none proposed; canonical sequence and numbering unchanged.
- Images: DNAI-028 and DNAI-037 v01 uploaded and author-approved. DNAI-027, DNAI-029, DNAI-030 and DNAI-031 are authorised for evaluation-pilot generation. DNAI-032, DNAI-033, DNAI-034, DNAI-035, DNAI-036 and DNAI-038 are also authorised; DNAI-032 and DNAI-038 were selected as the Group B candidates. DNAI-039, DNAI-040, DNAI-041, DNAI-042 and DNAI-043 are now authorised for isolated evaluation-pilot generation; DNAI-040 and DNAI-043 are selected as the Group C candidates. Candidate images remain outside assets until author review and acceptance.
- Reader pages: created for DNAI-028 and DNAI-037 only. Create the other pages after their images are uploaded and author-approved.
- Part 2 Pass 7: complete; upstream dependency resolved.

## Integrated review order and next action

1. ~~Pass 7 — Part 2 hand-off~~ Complete.
2. ~~Pass 8 Group A — DNAI-027–DNAI-031~~ Complete.
3. ~~Pass 8 Group B — DNAI-032–DNAI-038~~ Complete. DNAI-032 and DNAI-038 selected as the next visual-evaluation candidates.
4. ~~Pass 8 Group C — DNAI-039–DNAI-043~~ Complete.
5. ~~Final Part 3 coherence review~~ Complete; the final all-17-topic review and accepted outcome are recorded below.


## Pass 8 Group B — integrated review completion

**Review date:** 27 December 2026  
**Decision:** Approved for isolated visual-evaluation pilots; no architecture or numbering change.

The Group B learning progression is accepted:

- **DNAI-032 — SQL and Queries:** declarative requests over relational data; filtering, joining and result sets.
- **DNAI-033 — Data Ingestion:** receiving and landing data from sources, with arrival context distinct from trust/readiness.
- **DNAI-034 — Data Transformation:** explicit rules that change data for a defined use, including the assumptions and meaning changes those rules can introduce.
- **DNAI-035 — ETL and ELT:** where transformation occurs relative to loading; a pattern comparison, not a product choice or universal hierarchy.
- **DNAI-036 — Batch Processing:** bounded groups processed together; not inherently slow or necessarily daily.
- **DNAI-037 — Streaming, Events and Change Data Capture:** existing approval and v01 artwork/page preserved without reopening.
- **DNAI-038 — Data Pipelines and Orchestration:** connected tasks and the coordination of dependencies, timing and failure handling.

### Integrated boundary decisions

- SQL is the query language responsibility; it does not become a DBMS administration or query-engine internals lesson.
- Ingestion brings data into a target; transformation changes it for a purpose; ETL/ELT compares the placement of that transformation around loading.
- Batch and streaming are processing patterns. Neither defines the full pipeline or orchestration architecture.
- CDC remains one source of change events, not a synonym for streaming as a whole.
- Pipeline tasks perform work; orchestration coordinates their execution. Production deployment and ongoing system operation remain DNAI-043.
- DNAI-036's prerequisite list was corrected to remove DNAI-038. Batch processing can be scheduled or triggered without requiring the orchestration concept to have been taught first.

### Visual evaluation candidates selected at the time of this group review

- **DNAI-032 — SQL and Queries:** query/result visual over two related tables; tests legible relational structure and concise annotated flow.
- **DNAI-038 — Data Pipelines and Orchestration:** dependency graph with a controlled failure/retry path; tests a system/process composition distinct from DNAI-032.

The two candidates were selected to test different visual demands at the time of the Group B review. This group-level selection is historical; the current proposed representative pilot set is DNAI-038, DNAI-019 and DNAI-111 as recorded in `VISUAL_PRODUCTION_PLAN.md`. Do not generate candidates or upload them to `assets/` without following the current plan and author release.

### Approval state

DNAI-032, DNAI-033, DNAI-034, DNAI-035, DNAI-036 and DNAI-038 teaching texts and visual briefs are author-approved for isolated evaluation pilots. DNAI-037's existing approval, v01 image and reader page remain intact. Book-wide production release remains pending.


## Pass 8 Group C — integrated review completion

**Review date:** 27 December 2026  
**Decision:** Approved for isolated visual-evaluation pilots; no architecture or numbering change.

The Group C learning progression is accepted:

- **DNAI-039 — Warehouses, Data Lakes and Lakehouses:** analytical storage/management patterns with overlapping capabilities and different emphases.
- **DNAI-040 — Data Formats, Partitioning and Compression:** three distinct but interacting choices affecting representation, access and storage/transfer size.
- **DNAI-041 — Distributed Processing and Query Engines:** query planning and parallel execution across workers, including coordination and data-movement costs.
- **DNAI-042 — Testing Data Systems:** evidence that explicit expectations hold for defined cases at data, transformation and pipeline levels.
- **DNAI-043 — Deploying and Operating Data Systems:** release of a tested version and continuing responsibility for dependable live service, incident response and controlled change.

### Integrated boundary decisions

- DNAI-039 concerns analytical storage/management patterns; DNAI-040 concerns representation and physical layout; DNAI-041 concerns execution. These are related layers, not competing definitions of a data platform.
- Format, partitioning and compression are distinct choices, not sequential mandatory stages. Row/column orientation is not the same distinction as text/binary.
- SQL (DNAI-032) expresses a request; the query engine plans and executes it. Not every query engine is distributed, and distributed processing is broader than query engines.
- DNAI-042 tests explicit expectations and cases. DNAI-043 releases and operates the live service. Passing tests and green job status are not proof of all data correctness.
- DNAI-043 distinguishes system-health signals from data/service outcomes and prepares for Part 4's quality, observability, ownership and architecture topics without duplicating them.
- No changes to the canonical concept order, numbering or Part 3 scope were warranted.

### Visual evaluation candidates

- **DNAI-040 — Data Formats, Partitioning and Compression:** tests whether three related but distinct layout choices can be taught without falsely turning them into a single pipeline.
- **DNAI-043 — Deploying and Operating Data Systems:** tests a lifecycle composition with separate service-health and data-outcome signals.

The two candidates were selected to test different visual demands at the time of the Group C review. This group-level selection is historical; the current proposed representative pilot set is DNAI-038, DNAI-019 and DNAI-111 as recorded in `VISUAL_PRODUCTION_PLAN.md`. Do not generate candidates or upload them to `assets/` without following the current plan and author release.

### Approval state

DNAI-039, DNAI-040, DNAI-041, DNAI-042 and DNAI-043 teaching texts and visual briefs are author-approved for isolated evaluation pilots. Images are not yet generated; book-wide production release remains pending. The final all-17-topic Part 3 coherence review was subsequently completed and passed in the section below.


## Final all-17-topic coherence review — 27 December 2026

**Decision: Part 3 editorial coherence gate passed.** The complete DNAI-027–DNAI-043 sequence was reviewed as one learning journey against the canonical architecture, Project Bible, Visual Production Plan, adjacent DNAI-026 hand-off and DNAI-044 transition. No concept additions, removals, renumbering or reordering are required.

### Integrated findings

- **Learning progression:** The sequence moves coherently from storage and database foundations (27–31), through querying and data movement (32–35), processing patterns and coordination (36–38), analytical storage and execution (39–41), then testing and production operation (42–43).
- **Prerequisites and hand-offs:** All stated prerequisites point to earlier concepts. The DNAI-026 → DNAI-027 access-control hand-off is appropriate; DNAI-043 closes the implementation-focused part and opens the organisational architecture questions in DNAI-044.
- **Boundaries:** The important distinctions remain intact: files/objects vs managed databases; domain modelling vs relational implementation; relational vs non-relational models; ingestion vs transformation vs ETL/ELT; bounded batch vs continuous event flow; CDC vs streaming; pipeline tasks vs orchestration; architecture pattern vs data layout vs execution; testing vs production operation.
- **No material duplication:** Repeated retail, library and operational examples are used to clarify different responsibilities rather than repeat the same lesson. Companion pages remain the place for nuance beyond the central visual.
- **Technical accuracy:** The reviewed explanations appropriately qualify system-dependent guarantees, ordering, retries, data correctness, scalability, compression and architectural overlap. No universal product or performance claims are introduced.
- **Visual identity:** All Part 3 blueprints use the confirmed `WORKING WITH DATA • DNAI-XXX` convention. The visual briefs remain concept-led and flexible; no density, word-count or composition quotas were added.
- **Existing published work:** DNAI-028 and DNAI-037 author-approved artwork and reader pages remain preserved. No reader pages are created for unillustrated pilot topics.

### Editorial watchpoints (non-blocking for this gate)

1. DNAI-036 and DNAI-038 use concise process-led core explanations. During companion-page drafting, expand the bounded-batch lifecycle and the distinction between pipeline work and orchestration control with a little more explanatory connective tissue; do not add new scope.
2. DNAI-043 mentions ownership, access and backup/recovery as operational responsibilities. Keep these as brief operational context; leave organisational ownership/stewardship to Part 4 and security/privacy treatment to Part 9.
3. DNAI-039–DNAI-041 should retain the three-layer distinction when illustrated: analytical architecture pattern, physical/logical data layout, and execution engine. Avoid collapsing these into one generic “data platform” diagram.

These are companion-page and visual-execution cautions, not reasons to reopen the approved teaching scopes or delay isolated evaluation pilots.

### Cross-part status reconciliation

The Pass 7 completion record confirms DNAI-026 teaching text and visual brief were author-approved. Its topic blueprint carried an outdated draft-status line. That metadata has been reconciled to the already-approved Pass 7 decision; no DNAI-026 teaching content or Part 2 architecture was changed.

### Gate outcome

- Part 3 editorial coherence: **Passed**.
- DNAI-027–DNAI-043 topic-level isolated evaluation-pilot approvals: **preserved**.
- DNAI-028 and DNAI-037 author-approved artwork and reader pages: **preserved**.
- Book-wide visual identity freeze and production release: **not granted**; remain governed by the separate Visual Production Plan.
- Next editorial gate: begin Part 4 (DNAI-044 onward), retaining the watchpoints above and continuing isolated visual pilots in parallel.

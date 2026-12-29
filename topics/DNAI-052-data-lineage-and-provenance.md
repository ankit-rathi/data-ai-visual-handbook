# DNAI-052 — Data Lineage and Provenance

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-052 — Data Lineage and Provenance
- **Part / position:** Part 4; ninth concept.
- **Slug:** data-lineage-and-provenance
- **Required visual header label:** Part 4 series label not yet confirmed in PROJECT_BIBLE.md. Do not invent.
- **Prerequisites:** DNAI-033 Data Ingestion; DNAI-034 Data Transformation; DNAI-038 Data Pipelines and Orchestration; DNAI-051 Data Catalogues and Business Glossaries.
- **Previous and next concepts:** DNAI-051 → DNAI-052 → DNAI-053 Data Quality and Validation.

## 2. Teaching responsibility
- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** People need to understand where data originated, what happened to it and which downstream assets or decisions depend on it. This is essential for trust, impact analysis and investigation.
- **One-sentence central idea:** Data lineage describes the path and transformations data follows, while provenance records evidence about its origin, history and circumstances of creation or use.
- **Beginner-friendly explanation / canonical definition:** Lineage traces data through systems and processing steps: from source, through ingestion and transformations, into tables, products, reports or models. It can be shown at different levels—from system-to-system flows down to field-level transformations. Provenance is evidence about where a particular data asset or value came from and the context in which it was produced, collected or changed. The terms overlap in practice and are sometimes used differently, but the useful distinction is that lineage emphasises the path and relationships; provenance emphasises origin and supporting history or evidence.
- **Why it matters:** When a number looks wrong, a source changes or a report is challenged, lineage helps identify affected transformations and consumers. Provenance helps establish where information came from and whether it is suitable to rely on.
- **One useful example:** A revenue metric in a report is traced back through a curated table and transformation to source transactions. The lineage shows which pipeline and fields contributed; provenance records the source system, extraction period and relevant processing context.
- **Essential limits or common confusion:** A lineage diagram does not prove data is accurate. Automated lineage may be incomplete, especially across manual steps, external systems or undocumented transformations. Provenance is not the same as a legal chain of custody, though evidence requirements may overlap in regulated settings.
- **What the reader should remember:** Lineage shows the data journey; provenance records its origin and history.

### Conceptual completeness check
- Understand: describe a data journey and distinguish path from origin evidence.
- Connect: relate pipelines, transformations, catalogue entries and consumers.
- See it work: trace a reported value back to source data.
- Why it matters: explain impact analysis, debugging and trust.
- Know its limits: understand that traceability is not proof of correctness.

## 3. Boundaries and coherence
- **This page teaches:** Source-to-consumer lineage; transformation relationships; technical and business lineage at a high level; provenance evidence; impact analysis and traceability limitations.
- **It does not teach:** Full reproducibility engineering; model/prompt/code provenance across AI systems; audit frameworks; quality testing; observability signals.
- **Earlier ideas it relies on:** Ingestion, transformation, pipelines and catalogues.
- **Later ideas it prepares for:** Quality investigation, observability and governance.
- **Related topics and distinction:** DNAI-043 explains operating data systems; DNAI-052 explains the path and origin of data flowing through them. DNAI-128 later addresses broader evidence for reproducing data or AI results, including model, prompt, code and decision context. Keep this page centred on data-flow traceability.
- **Sequence hand-off:** Knowing where data came from helps investigate it; the next concept asks whether it is fit for its intended use.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** A value in a downstream report can be traced backwards through transformations to its source, with origin evidence attached.
- **Main visual or example:** One metric flowing from source transactions through two transformations to a report, with a backward trace arrow.
- **Natural reading path:** Source → ingestion → transformation → curated data → report; then trace backwards to investigate.
- **Essential labels:** SOURCE; INGEST; TRANSFORM; DATA PRODUCT / TABLE; REPORT; LINEAGE; PROVENANCE / ORIGIN EVIDENCE.
- **Takeaway:** Lineage explains the journey; provenance helps establish where the data came from.
- **What must be shown:** A connected path with at least one transformation and a clear origin.
- **What must not be implied:** A complete diagram guarantees correctness; all lineage is automatically captured; provenance and lineage are identical in every context.
- **What to omit:** Complex lineage graphs, tool logos, code and AI model lineage.
- **Density intention:** A short, readable data journey with one backward investigation path.

## 5. Companion reader page
Explain lineage granularity, upstream/downstream dependencies, impact analysis, provenance evidence and common gaps. Include a short example of tracing a changed source field to affected reports. Distinguish traceability from validation and reproducibility. Link DNAI-038, DNAI-043, DNAI-051, DNAI-053, DNAI-054 and DNAI-128.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

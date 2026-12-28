# FND-54 — Data Observability

## 1. Identity and place in the book
- **Topic ID and exact title:** FND-54 — Data Observability
- **Part / position:** Part 4; eleventh concept.
- **Slug:** data-observability
- **Required visual header label:** `ORGANISING DATA • FND-54`.
- **Prerequisites:** FND-36 Batch Processing; FND-37 Streaming, Events and Change Data Capture; FND-38 Data Pipelines and Orchestration; FND-43 Deploying and Operating Data Systems; FND-53 Data Quality and Validation.
- **Previous and next concepts:** FND-53 → FND-54 → FND-55 Master Data and Reference Data.

## 2. Teaching responsibility
- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** A system can pass tests at one point and still fail later because data stops arriving, volumes change, schemas drift or dependencies break. Readers need to understand ongoing visibility into data behaviour.
- **One-sentence central idea:** Data observability uses operational signals to understand the health and behaviour of data pipelines and products, detect unexpected changes and support investigation.
- **Beginner-friendly explanation / canonical definition:** Data observability is the ability to understand what is happening inside data systems by examining signals over time. Useful signals commonly include freshness (is data arriving when expected?), volume (is the amount plausible?), schema (has structure changed?), distribution (have values or patterns shifted?) and lineage/dependencies (what upstream or downstream assets may be affected?). Monitoring collects and displays signals; observability combines signals and context to help explain what changed and where to investigate. It supports detection and diagnosis, but people still need clear expectations, ownership and response processes.
- **Why it matters:** A report may be wrong because a pipeline failed, data arrived late, a source changed or a distribution shifted. Observability helps detect such conditions and reduce the time to identify affected assets and consumers.
- **One useful example:** A daily customer dataset normally contains around the same order of records by a known delivery time. One morning it arrives late and contains far fewer records. Freshness and volume signals trigger an alert; lineage helps identify the upstream source and downstream reports to inspect.
- **Essential limits or common confusion:** Observability does not automatically fix issues or prove data is correct. A dashboard full of metrics is not useful without meaningful expectations, context, ownership and response. Quality checks and observability overlap but differ: checks test stated rules; observability watches behaviour and signals over time.
- **What the reader should remember:** Quality checks ask whether data meets expectations; observability helps notice and investigate changes in system behaviour.

### Conceptual completeness check
- Understand: explain what signals reveal about a running data system.
- Connect: relate pipelines, products, quality, lineage and operations.
- See it work: detect late and unexpectedly small data using freshness and volume.
- Why it matters: understand earlier detection and faster impact assessment.
- Know its limits: recognise that signals need context and a response owner.

## 3. Boundaries and coherence
- **This page teaches:** Ongoing signals, expectations and baselines; freshness, volume, schema, distribution and lineage/dependency context; alerting, investigation and ownership.
- **It does not teach:** General application observability in full; a vendor tool taxonomy; detailed incident management; statistical process control; ML model monitoring and drift in depth.
- **Earlier ideas it relies on:** Processing modes, pipelines, operations and quality validation.
- **Later ideas it prepares for:** Master/reference data, lifecycle management and stewardship.
- **Related topics and distinction:** FND-53 tests data against defined expectations; FND-54 watches operational behaviour and helps investigate changes. FND-43 covers operating data systems broadly; this page focuses on data-specific signals. FND-87 addresses model drift in ML systems.
- **Sequence hand-off:** Once readers can assess the behaviour of data flows, they turn to the shared entities and codes that must remain consistent across systems.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** A healthy data flow has expected behaviour; changes in freshness, volume or structure provide signals that something may need investigation.
- **Main visual or example:** A daily data pipeline with a normal baseline and a day when data arrives late and volume drops.
- **Natural reading path:** Expected behaviour → incoming signals → unexpected change → alert/investigation → affected dependencies.
- **Essential labels:** FRESHNESS; VOLUME; SCHEMA; DISTRIBUTION; LINEAGE; INVESTIGATE.
- **Takeaway:** Observability helps notice what changed and where to look.
- **What must be shown:** Signals are interpreted against expectations and context.
- **What must not be implied:** Every anomaly is a defect; an alert explains root cause; observability guarantees correctness.
- **What to omit:** Monitoring product dashboards, exhaustive signal taxonomies and generic infrastructure metrics.
- **Density intention:** One normal-versus-abnormal data-flow timeline with a few signals; prioritise causal understanding over metric count.

## 5. Companion reader page
Explain monitoring versus observability, baselines and thresholds, signal combinations, alert quality, impact analysis and response ownership. Include examples where a signal is unusual but not necessarily wrong, and where several weak signals together reveal a problem. Link FND-38, FND-43, FND-52, FND-53, FND-55 and FND-87.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Author-approved — `../assets/data-observability-v01.png` (v01)
- Reader page: Deferred until the targeted v02 clarifies the signal versus diagnostic-context distinction.
- Author review date: 27 December 2026

## 7. Production record
Evaluation artwork uploaded; reader-page publication deferred. The Part 4 label is confirmed; FND-54 v01 has been manually uploaded and is author-approved. Targeted v02 is planned to distinguish behavioural signals from lineage/dependency context; see the RCA register. This evaluation artwork does not release book-wide production.

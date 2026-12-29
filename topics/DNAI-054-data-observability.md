# DNAI-054 — Data Observability

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-054 — Data Observability
- **Part / position:** Part 4; eleventh concept.
- **Slug:** data-observability
- **Required visual header label:** `ORGANISING DATA • DNAI-054`.
- **Prerequisites:** DNAI-036 Batch Processing; DNAI-037 Streaming, Events and Change Data Capture; DNAI-038 Data Pipelines and Orchestration; DNAI-043 Deploying and Operating Data Systems; DNAI-053 Data Quality and Validation.
- **Previous and next concepts:** DNAI-053 → DNAI-054 → DNAI-055 Master Data and Reference Data.

## 2. Teaching responsibility
- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** A system can pass tests at one point and still fail later because data stops arriving, volumes change, schemas drift or dependencies break. Readers need to understand ongoing visibility into data behaviour.
- **One-sentence central idea:** Data observability uses operational signals to understand the health and behaviour of data pipelines and products, detect unexpected changes and support investigation.
- **Beginner-friendly explanation / canonical definition:** Data observability is the ability to understand what is happening inside data systems by examining signals over time. Operational signals commonly include freshness (is data arriving when expected?), volume (is the amount plausible?), schema (has structure changed?) and distribution (have values or patterns shifted?). Lineage and dependency maps are not the same kind of operational signal: they provide structural context that helps investigators trace upstream causes and downstream impact. Monitoring collects and displays signals; observability combines signals with expectations and context to help explain what changed and where to investigate. It supports detection and diagnosis, but people still need clear expectations, ownership and response processes.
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
- **This page teaches:** Ongoing operational signals, expectations and baselines; freshness, volume, schema and distribution; lineage/dependency maps as diagnostic context for investigation and impact analysis; alerting and response ownership.
- **It does not teach:** General application observability in full; a vendor tool taxonomy; detailed incident management; statistical process control; ML model monitoring and drift in depth.
- **Earlier ideas it relies on:** Processing modes, pipelines, operations and quality validation.
- **Later ideas it prepares for:** Master/reference data, lifecycle management and stewardship.
- **Related topics and distinction:** DNAI-053 tests data against defined expectations; DNAI-054 watches operational behaviour and helps investigate changes. DNAI-043 covers operating data systems broadly; this page focuses on data-specific signals. DNAI-087 addresses model drift in ML systems.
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

## ARP-02 targeted v02 correction brief

**Disposition:** Preserve the author-approved v01 unchanged. A targeted v02 is required before reader-page publication. The correction is semantic: separate operational observations from structural context used to investigate them. Do not redesign the teaching concept or turn the page into a tool dashboard.

**Central distinction to communicate:**
- **Operational signals (what is happening):** freshness, volume, schema and distribution. These are observed over time and compared with expectations or baselines.
- **Diagnostic context (where to investigate / what may be affected):** lineage and dependency relationships. These help trace upstream sources and downstream consumers after a signal indicates something worth investigating.

**Required visual story:** Show a daily data flow with an expected delivery time and typical volume. On an abnormal day, show late arrival and unusually low volume as the observed signals. An alert should point to investigation, not claim to identify the root cause. Then show lineage/dependencies separately as a map or contextual layer that helps identify a possible upstream source and affected downstream report(s).

**Natural reading path:** expected behaviour/baseline → observed operational signals → unexpected change → alert or investigation prompt → consult lineage/dependency context → inspect likely source and affected consumers.

**Required labels:** `EXPECTED / BASELINE`; `FRESHNESS`; `VOLUME`; optionally `SCHEMA` or `DISTRIBUTION` only if they add genuine clarity; `ALERT / INVESTIGATE`; `LINEAGE / DEPENDENCIES`; `UPSTREAM SOURCE`; `DOWNSTREAM CONSUMERS`.

**Non-negotiable accuracy rules:**
- Do not list lineage as an operational measurement equivalent to freshness, volume, schema or distribution.
- Do not imply that lineage itself is an anomaly signal or that it detects a failure.
- An unusual signal is a reason to investigate, not proof of a defect.
- An alert indicates a condition against an expectation; it does not establish root cause.
- Lineage can support impact analysis and hypothesis formation; it does not by itself prove causation.
- Observability does not guarantee correctness or automatically repair the system.
- Retain the need for expectations, context, ownership and a response process.

**Must not add:** Vendor dashboards, exhaustive telemetry taxonomies, generic infrastructure monitoring, detailed incident-management workflow or ML model drift. Keep DNAI-053 quality checks distinct: checks test stated rules; observability watches behaviour and helps investigate change over time.

**Exact identity and takeaway:** `ORGANISING DATA • DNAI-054`; title `Data Observability`; takeaway remains “Observability helps notice what changed and where to look.”

**Acceptance checks:** A beginner can distinguish measured behaviour from dependency context at a glance; the alert is not drawn as root-cause diagnosis; baseline comparison is visible; lineage is used after detection to investigate and assess impact; the image remains one coherent visual story, not a checklist. Preserve v01 and target `data-observability-v02.png` as a new candidate outside `assets/` until accepted.

## 5. Companion reader page
Explain monitoring versus observability, baselines and thresholds, signal combinations, alert quality, impact analysis and response ownership. Include examples where a signal is unusual but not necessarily wrong, and where several weak signals together reveal a problem. Link DNAI-038, DNAI-043, DNAI-052, DNAI-053, DNAI-055 and DNAI-087.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Author-approved — `../assets/data-observability-v01.png` (v01)
- Reader page: Deferred until the targeted v02 clarifies the signal versus diagnostic-context distinction.
- Author review date: 27 December 2026

## 7. Production record
Evaluation artwork uploaded; reader-page publication deferred. The Part 4 label is confirmed; DNAI-054 v01 has been manually uploaded and is author-approved. ARP-02 has specified the targeted v02 correction: operational signals (freshness, volume, schema, distribution) must be visually distinct from lineage/dependency context used for diagnosis and impact analysis. Preserve v01; the next candidate target is `data-observability-v02.png`. This evaluation artwork does not release book-wide production.

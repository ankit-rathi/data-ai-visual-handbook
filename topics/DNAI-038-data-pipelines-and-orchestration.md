# DNAI-038 — Data Pipelines and Orchestration

**Part:** 3 — Working with Data  
**Position:** Concept 38  
**Prerequisites:** DNAI-033 — Data Ingestion; DNAI-034 — Data Transformation; DNAI-036 — Batch Processing; DNAI-037 — Streaming, Events and Change Data Capture  
**Previous concept:** DNAI-037 — Streaming, Events and Change Data Capture  
**Next concept:** DNAI-039 — Warehouses, Data Lakes and Lakehouses  
**Required visual header label:** `WORKING WITH DATA • DNAI-038`  
**Planned image:** `assets/data-pipelines-and-orchestration-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

A data pipeline connects steps that move and transform data; orchestration coordinates when those steps run, what depends on what and how failures are handled.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** Real data work involves multiple dependent operations, not one isolated query or script.
- **One-sentence central idea:** A data pipeline connects steps that move and transform data; orchestration coordinates when those steps run, what depends on what and how failures are handled.
- **Beginner-friendly explanation:** Show source, ingestion, transformation, validation and delivery as connected tasks. Orchestration manages dependencies, schedules, triggers, retries, status and alerts; it coordinates work rather than necessarily performing every transformation itself. Distinguish pipeline logic from orchestration control. Batch and event-driven patterns can both be orchestrated.
- **Why it matters:** Real data work involves multiple dependent operations, not one isolated query or script.

## Core teaching

Show source, ingestion, transformation, validation and delivery as connected tasks. Orchestration manages dependencies, schedules, triggers, retries, status and alerts; it coordinates work rather than necessarily performing every transformation itself. Distinguish pipeline logic from orchestration control. Batch and event-driven patterns can both be orchestrated.

### Worked example

A daily pipeline waits for sales files, validates them, transforms records, updates a reporting table and notifies an owner if a step fails.

### What to understand beyond the definition

A green workflow status does not prove data is correct or useful. Retries can duplicate side effects unless tasks are designed safely. Not every event flow is a centrally scheduled DAG.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- A data pipeline connects steps that move and transform data; orchestration coordinates when those steps run, what depends on what and how failures are handled.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** DNAI-039 — Warehouses, Data Lakes and Lakehouses. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-037 — Streaming, Events and Change Data Capture: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-039 — Warehouses, Data Lakes and Lakehouses: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — approved for evaluation pilot

**One idea the image should teach:** A pipeline connects data tasks; orchestration coordinates dependencies, timing and failure response.

**Main visual:** A compact dependency graph for daily sales: receive files → validate arrival → transform records → update reporting table. Show a coordinating layer controlling schedule/trigger and dependencies, plus one failed task with retry/alert. Distinguish task work from orchestration control. Note retries can repeat side effects unless tasks are designed safely.

**Natural reading path:** One dominant concept-led flow/comparison; use arrows and labels to make the relationship unambiguous.

**Essential labels:** Include the exact topic ID, full title and Part 3 label: WORKING WITH DATA • DNAI-038. Use only labels needed to explain the example.

**Takeaway:** The pipeline connects the work; orchestration coordinates when and how dependent work runs.

**What must not be implied:** The orchestrator does not necessarily perform transformations; a successful workflow status does not prove data correctness; retries can repeat side effects.

**What to omit:** Vendor-specific products, advanced implementation internals and neighbouring concepts' central lessons.

**Density intention:** Keep the main relationship readable at normal page size. The companion page carries qualifications and secondary examples.

## Companion reader page

The reader page should deepen the visual with:
- A fuller explanation of the concept and its terminology.
- The worked example, including assumptions and relevant steps.
- Practical trade-offs, limitations and common misunderstandings.
- A clear distinction from the previous and next concepts.
- Relevant links to related concepts without repeating their central lessons.

**The image should establish the mental model; the companion page should explain its nuance.**

## Review and approval

- Teaching text: Author-approved for an isolated evaluation pilot.
- Architecture and boundary review: Passed as part of Pass 8 Group B; boundaries with adjacent topics are explicit.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 3 series label: Confirmed — WORKING WITH DATA • DNAI-038.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: Not created; create after the author uploads and approves the image.
- Author review date: 27 December 2026.

## Image generation

The teaching text and visual brief are approved for an isolated EVALUATION PILOT using the confirmed Part 3 identity. This does not release book-wide production.

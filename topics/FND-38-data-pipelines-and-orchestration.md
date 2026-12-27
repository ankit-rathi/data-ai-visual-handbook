# FND-38 — Data Pipelines and Orchestration

**Part:** 3 — Working with Data  
**Position:** Concept 38  
**Prerequisites:** FND-33 — Data Ingestion; FND-34 — Data Transformation; FND-36 — Batch Processing; FND-37 — Streaming, Events and Change Data Capture  
**Previous concept:** FND-37 — Streaming, Events and Change Data Capture  
**Next concept:** FND-39 — Warehouses, Data Lakes and Lakehouses  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/data-pipelines-and-orchestration-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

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

**Later ideas it prepares for:** FND-39 — Warehouses, Data Lakes and Lakehouses. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-37 — Streaming, Events and Change Data Capture: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-39 — Warehouses, Data Lakes and Lakehouses: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** A data pipeline connects steps that move and transform data; orchestration coordinates when those steps run, what depends on what and how failures are handled.

**Main visual:** A small dependency graph with task nodes and arrows, one failed node and a controlled retry/alert path.

**Natural reading path:** A small dependency graph with task nodes and arrows, one failed node and a controlled retry/alert path.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** A data pipeline connects steps that move and transform data; orchestration coordinates when those steps run, what depends on what and how failures are handled.

**What must not be implied:** A green workflow status does not prove data is correct or useful. Retries can duplicate side effects unless tasks are designed safely. Not every event flow is a centrally scheduled DAG.

**What to omit:** Vendor-specific DAG syntax, infrastructure deployment, observability deep dive and complex scheduler internals.

**Density intention:** One dominant visual and a clear reading path. Use supporting annotations only where they improve understanding; do not force a panel count, word count or fixed composition.

## Companion reader page

The reader page should deepen the visual with:
- A fuller explanation of the concept and its terminology.
- The worked example, including assumptions and relevant steps.
- Practical trade-offs, limitations and common misunderstandings.
- A clear distinction from the previous and next concepts.
- Relevant links to related concepts without repeating their central lessons.

**The image should establish the mental model; the companion page should explain its nuance.**

## Review and approval

- Teaching text: Draft; author approval pending.
- Architecture and boundary review: Pending integrated Part 3 review.
- Visual brief: Draft; author approval pending.
- Part 3 series label: Pending author confirmation; no label may be invented.
- Image: Not generated; image generation not authorised.
- Reader page: Not created; create after teaching approval.
- Author review date: Pending.

## Image generation

Do not generate an image until the teaching text and visual brief are author-approved, the Part 3 series label is confirmed, and the book-wide visual production release permits production. An evaluation pilot is permitted only after the topic's own teaching text, visual brief and exact series label are approved.

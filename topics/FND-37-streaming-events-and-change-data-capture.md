# FND-37 — Streaming, Events and Change Data Capture

**Part:** 3 — Working with Data  
**Position:** Concept 37  
**Prerequisites:** FND-21 — Networks, the Internet and Protocols; FND-28 — Databases and Database Management Systems; FND-33 — Data Ingestion  
**Previous concept:** FND-36 — Batch Processing  
**Next concept:** FND-38 — Data Pipelines and Orchestration  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/streaming-events-and-change-data-capture-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

Streaming systems process data as events arrive over time; change data capture (CDC) records changes made to a source system so downstream systems can react or stay in sync.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** Some uses depend on fresh information and cannot wait for a large scheduled batch.
- **One-sentence central idea:** Streaming systems process data as events arrive over time; change data capture (CDC) records changes made to a source system so downstream systems can react or stay in sync.
- **Beginner-friendly explanation:** Define event as a record of something that happened; explain event streams as ordered or time-associated sequences, producers/consumers and continuous processing. CDC captures inserts, updates and deletes from a source database or log. Distinguish event streaming from CDC: CDC is one way to produce change events. Mention event time versus processing time and delivery duplicates at an intuitive level.
- **Why it matters:** Some uses depend on fresh information and cannot wait for a large scheduled batch.

## Core teaching

Define event as a record of something that happened; explain event streams as ordered or time-associated sequences, producers/consumers and continuous processing. CDC captures inserts, updates and deletes from a source database or log. Distinguish event streaming from CDC: CDC is one way to produce change events. Mention event time versus processing time and delivery duplicates at an intuitive level.

### Worked example

An order service emits order-created events; a CDC feed captures changes to customer records so an analytical store can update.

### What to understand beyond the definition

Streaming does not guarantee instant, exactly-once business outcomes. Events can be delayed, duplicated or out of order; consumers need appropriate handling.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Streaming systems process data as events arrive over time; change data capture (CDC) records changes made to a source system so downstream systems can react or stay in sync.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** FND-38 — Data Pipelines and Orchestration. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-36 — Batch Processing: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-38 — Data Pipelines and Orchestration: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** Streaming systems process data as events arrive over time; change data capture (CDC) records changes made to a source system so downstream systems can react or stay in sync.

**Main visual:** Event producers → ordered event flow → multiple consumers; a source database change log feeding CDC events as a distinct source.

**Natural reading path:** Event producers → ordered event flow → multiple consumers; a source database change log feeding CDC events as a distinct source.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** Streaming systems process data as events arrive over time; change data capture (CDC) records changes made to a source system so downstream systems can react or stay in sync.

**What must not be implied:** Streaming does not guarantee instant, exactly-once business outcomes. Events can be delayed, duplicated or out of order; consumers need appropriate handling.

**What to omit:** Specific broker products, consensus internals, deep exactly-once semantics and complex event-time windows.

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

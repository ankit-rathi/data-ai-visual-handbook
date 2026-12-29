# DNAI-037 — Streaming, Events and Change Data Capture

**Part:** 3 — Working with data  
**Position:** Concept 37  
**Prerequisites:** DNAI-021 — Networks, the Internet and Protocols; DNAI-028 — Databases and Database Management Systems; DNAI-033 — Data Ingestion  
**Previous concept:** DNAI-036 — Batch Processing  
**Next concept:** DNAI-038 — Data Pipelines and Orchestration  
**Required visual header label:** `WORKING WITH DATA • DNAI-037`  
**Planned image:** `assets/streaming-events-and-change-data-capture-v01.png`  
**Status:** Teaching text and visual brief author-approved; `streaming-events-and-change-data-capture-v01.png` uploaded and author-approved. Book-wide production release remains pending.

## Purpose

Explain how data can be processed continuously as events arrive, and how change data capture (CDC) can turn changes in a source database into events for downstream systems.

The central distinction is that **streaming is a way of handling an ongoing flow of events; CDC is one way to produce events from changes in a source system.** They are related, but they are not the same thing.

## Teaching responsibility

- **Teaching shape:** Process / system, with a key conceptual distinction.
- **Why this concept needs its own page:** Some applications need to react to new activity or propagate source-system changes without waiting for a scheduled batch.
- **Central idea:** Streaming processes events as they arrive; CDC captures changes made to a source database and makes those changes available as events.
- **Beginner explanation:** An event is a record that something happened. Producers create or capture events; a stream carries them over time; consumers read and process them. Events may be business events emitted by an application or change events captured from a database. CDC commonly captures inserts, updates and deletes from a source database, often by reading its change log or transaction log, though implementations vary.
- **Why it matters:** Continuous event flows can support timely updates, alerts, operational reactions and keeping downstream systems aligned with changes in source data.

## Core teaching

### An event records something that happened

An **event** is a record of an occurrence, such as an order being placed, a payment being received or a customer address being changed. It usually carries information about what happened and enough context for a consumer to interpret it.

Events are produced by applications or captured from existing systems. A business event describes an activity in the domain; a database change event describes a change to stored data. These may be related, but they are not necessarily identical: one business action can cause several database changes, and a database change does not always explain the business reason behind it.

### Streaming handles events as an ongoing flow

**Stream processing** handles events as they arrive over time rather than waiting to collect a large, bounded batch before processing. Producers publish or emit events; consumers subscribe to, read or otherwise receive the flow and perform useful work.

A stream is not necessarily one perfectly ordered global timeline. Ordering guarantees, where provided, are usually scoped to a particular stream, partition, key or system. Events may be delayed, duplicated or arrive in a different order from when the underlying activity occurred. Systems must account for these conditions when the result depends on them.

### CDC captures changes from a source database

**Change data capture (CDC)** identifies changes made to data in a source database—commonly inserts, updates and deletes—and makes those changes available to downstream consumers. Many CDC systems read a database's transaction/change log; other approaches may use queries or other mechanisms.

CDC can help another system keep a copy or derived view up to date, trigger downstream processing or feed an analytical platform. It captures changes; it does not automatically explain the business meaning of those changes or guarantee that every downstream consumer has applied them correctly.

### How they fit together

An application can emit business events directly into a stream. Separately, a CDC process can capture database changes and publish change events into a stream. Stream consumers then process those events for their own purposes.

CDC is therefore one possible source of events for streaming systems—not a synonym for streaming and not a requirement for every streaming application.

### A practical example

When a customer places an order, the order application may emit an **Order placed** event for fulfilment and notifications. Separately, CDC may capture the resulting order-row insert in the database so an analytical store can update. These flows are related, but the business event and the database change serve different purposes.

## Essential limits and common confusion

- Streaming does not mean instantaneous; events can be delayed by networks, systems or processing.
- Delivery may include duplicates, delays or out-of-order events. Exactly-once effects across an entire business process should not be assumed.
- Ordering is not necessarily global; it depends on the system's guarantees and often applies only within a defined partition or key.
- CDC captures data changes, not necessarily the business intent or full context behind them.
- CDC is one way to produce events; many streams contain events emitted directly by applications or other sources.
- Do not imply that a stream automatically guarantees data quality, completeness, consistency or successful downstream processing.
- Do not teach broker internals, complex event-time windows, consensus protocols or detailed delivery-semantics theory here.

## Boundaries and coherence

**This page teaches:** events as records of occurrences; continuous stream processing; producers and consumers; CDC as a method for capturing source-database changes; the relationship and distinction between event streaming and CDC.

**It does not teach:** the full ingestion lifecycle (DNAI-033); batch processing mechanics (DNAI-036); orchestration of multi-step pipelines (DNAI-038); database internals (DNAI-028); detailed broker architecture, stream-processing frameworks or advanced delivery guarantees.

**Earlier ideas it relies on:** networks and protocols (DNAI-021); databases and DBMSs (DNAI-028); data ingestion (DNAI-033); batch processing (DNAI-036). Refer back without reteaching them.

**Later ideas it prepares for:** data pipelines and orchestration (DNAI-038), which coordinates dependent data tasks and their execution. Streaming may be one input or processing pattern within a larger pipeline, but not every stream is a scheduled workflow.

**Related distinctions:**
- **DNAI-033 — Data Ingestion:** the broader activity of bringing data into a system; streaming and CDC are patterns/sources that can be used within ingestion.
- **DNAI-036 — Batch Processing:** handles a bounded group of records together; streaming handles an ongoing flow as events arrive. A system may use both.
- **DNAI-038 — Data Pipelines and Orchestration:** connects and coordinates data-processing steps; it does not define streaming itself.
- **DNAI-028 — Databases and Database Management Systems:** provides the source database whose changes CDC may capture.

**Sequence check:** The transition from batch processing to streaming introduces a different way to handle arriving data. CDC then shows how source database changes can become events. The next page can build on these capabilities to explain how multiple data tasks are connected and coordinated, without redefining event streaming.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** Streaming is the continuous handling of events as they arrive; CDC is one way to capture source-database changes and feed them into an event stream.

**Main visual:** Create one clear event-flow composition with two distinct event sources converging on a shared stream:
1. An application emits a business event card, such as **ORDER PLACED**.
2. A source database records a change; a CDC capture step reads or detects that change and emits a separate **ORDER ROW INSERTED** change-event card.
3. Both event types enter an ongoing stream, from which a downstream consumer reads events and updates a useful result.

Keep the two event cards visibly different so the reader understands that a business event and a database change event are related but not identical. Use a subtle time/flow cue to show events arriving over time. Do not draw a single global clock or imply perfect ordering.

**Natural reading path:** Business activity / database change → event produced or captured → ongoing stream → consumer processes event → downstream result.

**Essential labels:**
- **APPLICATION EVENT**
- **ORDER PLACED**
- **SOURCE DATABASE CHANGE**
- **CDC CAPTURES THE CHANGE**
- **ORDER ROW INSERTED**
- **EVENT STREAM**
- **DOWNSTREAM CONSUMER**

**Takeaway:** **Streaming processes events as they arrive; CDC is one way to turn database changes into events.**

**Must show:** two distinct event origins; CDC attached specifically to the source-database change path; both paths can feed a stream; a consumer uses the flow.

**Must not imply:** CDC and streaming are synonyms; all streaming events come from databases; one event equals one database row change; events are always instant, unique or globally ordered; downstream correctness is automatic.

**Omit:** broker product logos, complex architecture layers, partition/rebalance internals, exactly-once protocol diagrams, complex event-time windows and vendor-specific implementation details.

**Density intention:** One dominant flow with two clearly differentiated sources. The visual should make the relationship understandable at a glance; keep reliability qualifications concise and leave deeper delivery semantics to the companion page.

## Companion reader page

Expand the difference between business events and database change events, common CDC approaches, consumer use cases, and the practical consequences of delay, duplicates and ordering. Explain how streaming and batch can coexist. Link to DNAI-028, DNAI-033, DNAI-036 and DNAI-038 without repeating their central lessons.

**The image establishes the two-source event-flow model; the companion page explains the semantics and operational qualifications.**

## Review and approval

- Teaching text: Approved for evaluation pilot.
- Architecture and boundary review: Reviewed against DNAI-021, DNAI-028, DNAI-033, DNAI-036 and DNAI-038; the distinction between streaming, CDC, ingestion, batch and orchestration is explicit.
- Visual brief: Approved for evaluation pilot; separate business-event and database-change paths are required.
- Part 3 series label: Confirmed in Project Bible — `WORKING WITH DATA • DNAI-037`.
- Image: v01 uploaded to `assets/` by the author; treated as author-approved artwork under the repository approval rule.
- Reader page: Created at `pages/037_streaming-events-and-change-data-capture.md` and linked to the visual note.
- Author approval: Editorial approval recorded 27 December 2026.

## Image generation

**Image uploaded and author-approved.** The v01 artwork is embedded in the reader-facing page. Topic-level approval does not release book-wide production.

## Visual review — uploaded v01

- Visual QA: Pass. The series label and topic ID are correct; the business-event path and source-database/CDC path are distinct; both feed an event stream; a downstream consumer processes the flow.
- The image communicates the key distinction without implying that CDC and streaming are synonyms or that all events originate in databases. The time cue shows ongoing arrival without suggesting a globally ordered timeline.
- No blocking accuracy, hierarchy, legibility or spelling issue observed.

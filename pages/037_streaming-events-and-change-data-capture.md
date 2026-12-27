---
topic_id: FND-37
title: "Streaming, Events and Change Data Capture"
page_status: published
visual_status: author-approved
image: ../assets/streaming-events-and-change-data-capture-v01.png
blueprint: ../topics/FND-37-streaming-events-and-change-data-capture.md
teaching_status: author-approved
visual_brief_status: author-approved
---

# FND-37 — Streaming, Events and Change Data Capture

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Streaming, Events and Change Data Capture — approved visual note](../assets/streaming-events-and-change-data-capture-v01.png)

An **event** is a record of something that happened. Events can be emitted by applications or captured from existing systems. **Streaming** handles an ongoing flow of events as they arrive. **Change data capture (CDC)** is one way to identify changes in a source database and make those changes available as events.

## Two kinds of event source

An application may emit a business event such as **Order placed** for fulfilment or customer notifications. Separately, a CDC process may capture the resulting order-row insert in a database and publish an **Order row inserted** change event for an analytical store.

These events are related, but they are not identical. A business event describes an activity in the domain; a database change event describes a change to stored data. One business action can cause several database changes, and a database change may not explain the business reason behind it.

## How streaming works

Producers publish or emit events. A stream carries them over time, and consumers read or receive the events to perform useful work. This lets systems react to new activity without waiting for a scheduled batch to finish.

Streaming does not necessarily mean instantaneous processing or one perfectly ordered global timeline. Events can be delayed, duplicated or arrive in a different order from the underlying activity. Ordering guarantees depend on the system and may apply only within a particular stream, partition or key.

## What CDC contributes

CDC identifies changes made to a source database—commonly inserts, updates and deletes—and makes them available to downstream consumers. Many implementations read a database transaction or change log; other approaches use queries or different mechanisms.

CDC can help keep another system's copy or derived view up to date, trigger downstream processing or feed an analytical platform. It captures data changes; it does not automatically explain business intent or guarantee that downstream consumers have applied every change correctly.

## How the ideas fit together

An application can emit business events directly into a stream. A separate CDC process can capture database changes and publish change events into that same or another stream. Consumers then process the events for their own purposes.

**Streaming is the ongoing handling of events; CDC is one possible source of those events.** They are related, not synonyms. Batch and streaming approaches can also coexist in one data environment.

[Read the approved teaching blueprint](../topics/FND-37-streaming-events-and-change-data-capture.md).

---

[Part 3 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Previous concept: FND-36 — Batch Processing](../topics/FND-36-batch-processing.md) | [Next concept: FND-38 — Data Pipelines and Orchestration](../topics/FND-38-data-pipelines-and-orchestration.md)

# DNAI-033 — Data Ingestion

**Part:** 3 — Working with Data  
**Position:** Concept 33  
**Prerequisites:** DNAI-027 — Files and Object Storage; DNAI-028 — Databases and Database Management Systems; DNAI-021 — Networks, the Internet and Protocols  
**Previous concept:** DNAI-032 — SQL and Queries  
**Next concept:** DNAI-034 — Data Transformation  
**Required visual header label:** `WORKING WITH DATA • DNAI-033`  
**Planned image:** `assets/data-ingestion-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

Data ingestion brings data from one or more sources into a target system, while preserving enough context and control to make it usable.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** Data systems depend on information arriving from operational applications, files, devices, partners and external services.
- **One-sentence central idea:** Data ingestion brings data from one or more sources into a target system, while preserving enough context and control to make it usable.
- **Beginner-friendly explanation:** Show sources, extraction/receipt, validation or basic checks, transport and landing/target. Distinguish source data from ingested data and ingestion from transformation: ingestion moves or receives data; transformation changes it for a purpose. Mention scheduled pulls, event delivery and file transfer as patterns without teaching batch/streaming in depth.
- **Why it matters:** Data systems depend on information arriving from operational applications, files, devices, partners and external services.

## Core teaching

Show sources, extraction/receipt, validation or basic checks, transport and landing/target. Distinguish source data from ingested data and ingestion from transformation: ingestion moves or receives data; transformation changes it for a purpose. Mention scheduled pulls, event delivery and file transfer as patterns without teaching batch/streaming in depth.

### Worked example

A retailer receives daily sales files from stores and API events from its online shop into a managed landing area.

### What to understand beyond the definition

Successful arrival does not prove completeness, correctness or freshness. Ingestion can preserve raw data and still require validation, reconciliation and security.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Data ingestion brings data from one or more sources into a target system, while preserving enough context and control to make it usable.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** DNAI-034 — Data Transformation. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-032 — SQL and Queries: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-034 — Data Transformation: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — approved for evaluation pilot

**One idea the image should teach:** Ingestion brings data from sources into a target system with enough context to know what arrived.

**Main visual:** Two distinct sources (a store sales file and online-shop API records) flow through receive/extract and transfer into one landing area. Show source and arrival metadata plus a basic intake check. Separate ‘received’ from ‘complete, correct or ready to use’. Do not depict ingestion as transformation, ETL/ELT, or inherently batch/stream.

**Natural reading path:** One dominant concept-led flow/comparison; use arrows and labels to make the relationship unambiguous.

**Essential labels:** Include the exact topic ID, full title and Part 3 label: WORKING WITH DATA • DNAI-033. Use only labels needed to explain the example.

**Takeaway:** Arrival is not the same as trust or readiness.

**What must not be implied:** Basic intake checks do not establish full data quality; sources can deliver files, APIs or events.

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
- Part 3 series label: Confirmed — WORKING WITH DATA • DNAI-033.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: Not created; create after the author uploads and approves the image.
- Author review date: 27 December 2026.

## Image generation

The teaching text and visual brief are approved for an isolated EVALUATION PILOT using the confirmed Part 3 identity. This does not release book-wide production.

# FND-33 — Data Ingestion

**Part:** 3 — Working with Data  
**Position:** Concept 33  
**Prerequisites:** FND-27 — Files and Object Storage; FND-28 — Databases and Database Management Systems; FND-21 — Networks, the Internet and Protocols  
**Previous concept:** FND-32 — SQL and Queries  
**Next concept:** FND-34 — Data Transformation  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/data-ingestion-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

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

**Later ideas it prepares for:** FND-34 — Data Transformation. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-32 — SQL and Queries: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-34 — Data Transformation: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** Data ingestion brings data from one or more sources into a target system, while preserving enough context and control to make it usable.

**Main visual:** Multiple source types flow into a landing zone with receipt metadata and basic validation; separate a 'arrived' signal from 'trusted'.

**Natural reading path:** Multiple source types flow into a landing zone with receipt metadata and basic validation; separate a 'arrived' signal from 'trusted'.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** Data ingestion brings data from one or more sources into a target system, while preserving enough context and control to make it usable.

**What must not be implied:** Successful arrival does not prove completeness, correctness or freshness. Ingestion can preserve raw data and still require validation, reconciliation and security.

**What to omit:** ETL/ELT, orchestration tools, streaming internals and detailed data quality framework.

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

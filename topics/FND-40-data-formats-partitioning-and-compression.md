# FND-40 — Data Formats, Partitioning and Compression

**Part:** 3 — Working with Data  
**Position:** Concept 40  
**Prerequisites:** FND-09 — Representation, Formats and Encoding; FND-27 — Files and Object Storage; FND-39 — Warehouses, Data Lakes and Lakehouses  
**Previous concept:** FND-39 — Warehouses, Data Lakes and Lakehouses  
**Next concept:** FND-41 — Distributed Processing and Query Engines  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/data-formats-partitioning-and-compression-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

Data formats define how data is represented and read; partitioning organises data into subsets for access; compression reduces the space or transfer needed to store it.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Comparative / system.
- **Why this concept needs its own page:** Storage layout affects compatibility, performance, cost and the work required to read data.
- **One-sentence central idea:** Data formats define how data is represented and read; partitioning organises data into subsets for access; compression reduces the space or transfer needed to store it.
- **Beginner-friendly explanation:** Distinguish row-oriented and column-oriented formats conceptually; text/record formats versus binary/columnar representations at a high level. Explain partitioning by useful attributes such as date or region, and compression as reducing repeated or redundant representation. These choices interact with query patterns and schema evolution.
- **Why it matters:** Storage layout affects compatibility, performance, cost and the work required to read data.

## Core teaching

Distinguish row-oriented and column-oriented formats conceptually; text/record formats versus binary/columnar representations at a high level. Explain partitioning by useful attributes such as date or region, and compression as reducing repeated or redundant representation. These choices interact with query patterns and schema evolution.

### Worked example

A sales dataset stored by date in a columnar format lets an analysis of one month read relevant partitions and only needed columns; compression reduces storage and transfer.

### What to understand beyond the definition

Partitioning poorly can create too many tiny files or uneven partitions. Compression trades compute for storage/transfer and may be lossy or lossless depending on method. No format is best for every workload.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Data formats define how data is represented and read; partitioning organises data into subsets for access; compression reduces the space or transfer needed to store it.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** FND-41 — Distributed Processing and Query Engines. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-39 — Warehouses, Data Lakes and Lakehouses: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-41 — Distributed Processing and Query Engines: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** Data formats define how data is represented and read; partitioning organises data into subsets for access; compression reduces the space or transfer needed to store it.

**Main visual:** Show raw records reorganised into date partitions, with column selection and compressed files as distinct operations.

**Natural reading path:** Show raw records reorganised into date partitions, with column selection and compressed files as distinct operations.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** Data formats define how data is represented and read; partitioning organises data into subsets for access; compression reduces the space or transfer needed to store it.

**What must not be implied:** Partitioning poorly can create too many tiny files or uneven partitions. Compression trades compute for storage/transfer and may be lossy or lossless depending on method. No format is best for every workload.

**What to omit:** Byte-level encoding, codec catalogues, benchmark claims and engine-specific file tuning.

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

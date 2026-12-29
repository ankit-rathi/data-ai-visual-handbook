# DNAI-040 — Data Formats, Partitioning and Compression

**Part:** 3 — Working with Data  
**Position:** Concept 40  
**Prerequisites:** DNAI-009 — Representation, Formats and Encoding; DNAI-027 — Files and Object Storage; DNAI-039 — Warehouses, Data Lakes and Lakehouses  
**Previous concept:** DNAI-039 — Warehouses, Data Lakes and Lakehouses  
**Next concept:** DNAI-041 — Distributed Processing and Query Engines  
**Required visual header label:** `WORKING WITH DATA • DNAI-040`  
**Planned image:** `assets/data-formats-partitioning-and-compression-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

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

**Later ideas it prepares for:** DNAI-041 — Distributed Processing and Query Engines. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-039 — Warehouses, Data Lakes and Lakehouses: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-041 — Distributed Processing and Query Engines: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — approved for evaluation pilot

**One idea the image should teach:** Format, partitioning and compression are different but interacting storage-layout choices that affect how data is represented, located and transferred.

**Main visual:** Use one sales dataset to show three distinct lenses:
1. Format: the same records represented in a row-oriented layout versus a column-oriented layout.
2. Partitioning: records organised into date-based subsets so a query for one month can skip unrelated dates.
3. Compression: a selected representation stored/transferred using less space, with a small indication that this may require more compute to encode/decode.
Connect them as choices that can be combined, not as three sequential mandatory processing steps.

**Natural reading path:** Same data → representation choice / subset organisation / size reduction → query and storage consequences.

**Essential labels:** Format (how represented); partition (how organised for access); compression (how size is reduced). Include the exact title and `WORKING WITH DATA • DNAI-040`.

**Takeaway:** Format, partitioning and compression solve different problems; the best combination depends on the workload.

**What must not be implied:** Row/column orientation is not the same distinction as text/binary. Partitioning is not compression. Compression may be lossless or lossy depending on method; analytical data generally needs deliberate preservation of meaning. Poor partitioning can create tiny files or skew.

**What to omit:** Byte-level encoding, codec catalogues, benchmark claims and engine-specific tuning.

**Density intention:** Three clear, compact lenses on the same dataset. Avoid making the page look like a sequential pipeline or an exhaustive format catalogue.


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
- Architecture and boundary review: Passed as part of Pass 8 Group C. DNAI-039 is the analytical architecture pattern; DNAI-040 explains representation and physical layout choices; DNAI-041 explains execution against data. Format, partitioning and compression are related but not interchangeable.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 3 series label: Confirmed — `WORKING WITH DATA • DNAI-040`.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: Not created; create after the author uploads and approves the image.
- Author review date: 27 December 2026.

## Image generation

The teaching text and visual brief are approved for an isolated EVALUATION PILOT using the confirmed Part 3 identity. This does not release book-wide production.
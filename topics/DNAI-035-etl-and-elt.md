# DNAI-035 — ETL and ELT

**Part:** 3 — Working with Data  
**Position:** Concept 35  
**Prerequisites:** DNAI-028 — Databases and Database Management Systems; DNAI-033 — Data Ingestion; DNAI-034 — Data Transformation  
**Previous concept:** DNAI-034 — Data Transformation  
**Next concept:** DNAI-036 — Batch Processing  
**Required visual header label:** `WORKING WITH DATA • DNAI-035`  
**Planned image:** `assets/etl-and-elt-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

ETL transforms data before loading it into the target; ELT loads data first and transforms it within the target environment.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Comparative / process.
- **Why this concept needs its own page:** The placement of transformation affects architecture, governance, resource use and how raw data is retained.
- **One-sentence central idea:** ETL transforms data before loading it into the target; ELT loads data first and transforms it within the target environment.
- **Beginner-friendly explanation:** Define Extract, Transform, Load and Extract, Load, Transform. Compare where transformation occurs, what is loaded, and where compute is used. Explain that both are patterns, not mutually exclusive products; real platforms often combine them. Raw/landing and curated layers may be useful but are not mandatory labels.
- **Why it matters:** The placement of transformation affects architecture, governance, resource use and how raw data is retained.

## Core teaching

Define Extract, Transform, Load and Extract, Load, Transform. Compare where transformation occurs, what is loaded, and where compute is used. Explain that both are patterns, not mutually exclusive products; real platforms often combine them. Raw/landing and curated layers may be useful but are not mandatory labels.

### Worked example

ETL cleans and reshapes sales data before loading a warehouse; ELT lands source data in a cloud platform and uses its compute to transform it into curated tables.

### What to understand beyond the definition

ELT is not automatically better because storage is cheap; ETL is not obsolete. Privacy, latency, cost, data volume, skills and platform capabilities influence choice.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- ETL transforms data before loading it into the target; ELT loads data first and transforms it within the target environment.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** DNAI-036 — Batch Processing. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-034 — Data Transformation: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-036 — Batch Processing: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — approved for evaluation pilot

**One idea the image should teach:** ETL and ELT differ in where transformation occurs relative to loading into the target.

**Main visual:** Two parallel flows use the same sales source and intended target. ETL: Extract → Transform → Load, with transformation before target. ELT: Extract → Load → Transform, with transformation inside target environment. Keep source and final result identical so placement is the comparison. Do not imply either pattern is universally better or that ELT means ungoverned raw data.

**Natural reading path:** One dominant concept-led flow/comparison; use arrows and labels to make the relationship unambiguous.

**Essential labels:** Include the exact topic ID, full title and Part 3 label: WORKING WITH DATA • DNAI-035. Use only labels needed to explain the example.

**Takeaway:** ETL transforms before loading; ELT loads before transforming. Neither is universally better.

**What must not be implied:** ETL and ELT are patterns, not product categories or mutually exclusive architectures; real systems may combine them.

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
- Part 3 series label: Confirmed — WORKING WITH DATA • DNAI-035.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: Not created; create after the author uploads and approves the image.
- Author review date: 27 December 2026.

## Image generation

The teaching text and visual brief are approved for an isolated EVALUATION PILOT using the confirmed Part 3 identity. This does not release book-wide production.

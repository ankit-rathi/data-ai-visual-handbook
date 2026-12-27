# FND-35 — ETL and ELT

**Part:** 3 — Working with Data  
**Position:** Concept 35  
**Prerequisites:** FND-28 — Databases and Database Management Systems; FND-33 — Data Ingestion; FND-34 — Data Transformation  
**Previous concept:** FND-34 — Data Transformation  
**Next concept:** FND-36 — Batch Processing  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/etl-and-elt-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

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

**Later ideas it prepares for:** FND-36 — Batch Processing. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-34 — Data Transformation: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-36 — Batch Processing: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** ETL transforms data before loading it into the target; ELT loads data first and transforms it within the target environment.

**Main visual:** Parallel side-by-side flows with the same source and target, moving the transformation block before or after loading.

**Natural reading path:** Parallel side-by-side flows with the same source and target, moving the transformation block before or after loading.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** ETL transforms data before loading it into the target; ELT loads data first and transforms it within the target environment.

**What must not be implied:** ELT is not automatically better because storage is cheap; ETL is not obsolete. Privacy, latency, cost, data volume, skills and platform capabilities influence choice.

**What to omit:** Batch/streaming details, orchestration, vendor stacks and rigid medallion architecture.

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

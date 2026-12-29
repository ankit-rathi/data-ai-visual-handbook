# DNAI-034 — Data Transformation

**Part:** 3 — Working with Data  
**Position:** Concept 34  
**Prerequisites:** DNAI-008 — Data Types, Values and Units; DNAI-029 — Data Modelling; DNAI-032 — SQL and Queries; DNAI-033 — Data Ingestion  
**Previous concept:** DNAI-033 — Data Ingestion  
**Next concept:** DNAI-035 — ETL and ELT  
**Required visual header label:** `WORKING WITH DATA • DNAI-034`  
**Planned image:** `assets/data-transformation-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

Data transformation changes data from its received form into a form suited to a defined use, while making the rules and meaning of the changes explicit.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** Data arriving from different systems is rarely ready to answer questions or support applications without preparation.
- **One-sentence central idea:** Data transformation changes data from its received form into a form suited to a defined use, while making the rules and meaning of the changes explicit.
- **Beginner-friendly explanation:** Explain common operations: cleaning, standardising, filtering, joining, deriving fields, reshaping and aggregating. A transformation has inputs, rules and outputs; it should preserve meaning or document how meaning changes. Distinguish transformation from ingestion and from the broader ETL/ELT pattern.
- **Why it matters:** Data arriving from different systems is rarely ready to answer questions or support applications without preparation.

## Core teaching

Explain common operations: cleaning, standardising, filtering, joining, deriving fields, reshaping and aggregating. A transformation has inputs, rules and outputs; it should preserve meaning or document how meaning changes. Distinguish transformation from ingestion and from the broader ETL/ELT pattern.

### Worked example

Convert different date formats and currency representations into a consistent sales dataset, then derive total value per order.

### What to understand beyond the definition

Cleaning is not neutral: removing records or filling missing values changes evidence. A technically successful transformation may still encode incorrect assumptions.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Data transformation changes data from its received form into a form suited to a defined use, while making the rules and meaning of the changes explicit.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** DNAI-035 — ETL and ELT. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-033 — Data Ingestion: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-035 — ETL and ELT: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — approved for evaluation pilot

**One idea the image should teach:** Transformation applies explicit rules to change received data into a form suited to a defined use.

**Main visual:** Show a small received-sales table with inconsistent date formats and a missing value. Pass it through explicit rules (standardise date, derive order total, flag missing value) into a prepared output table. Make input → rule → output visible. Show that rules encode assumptions and that cleaning is not automatically neutral.

**Natural reading path:** One dominant concept-led flow/comparison; use arrows and labels to make the relationship unambiguous.

**Essential labels:** Include the exact topic ID, full title and Part 3 label: WORKING WITH DATA • DNAI-034. Use only labels needed to explain the example.

**Takeaway:** Transformation changes data for a purpose; its rules can change meaning and evidence.

**What must not be implied:** Removing or filling values is not neutral; a successful run can still apply an incorrect rule.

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
- Part 3 series label: Confirmed — WORKING WITH DATA • DNAI-034.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: Not created; create after the author uploads and approves the image.
- Author review date: 27 December 2026.

## Image generation

The teaching text and visual brief are approved for an isolated EVALUATION PILOT using the confirmed Part 3 identity. This does not release book-wide production.

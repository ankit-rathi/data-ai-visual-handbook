# FND-42 — Testing Data Systems

**Part:** 3 — Working with Data  
**Position:** Concept 42  
**Prerequisites:** FND-29 — Data Modelling; FND-30 — Relational Data, Tables, Keys and Constraints; FND-34 — Data Transformation; FND-38 — Data Pipelines and Orchestration  
**Previous concept:** FND-41 — Distributed Processing and Query Engines  
**Next concept:** FND-43 — Deploying and Operating Data Systems  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/testing-data-systems-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

Testing data systems checks that data, transformations and pipelines behave as intended under defined conditions; different tests catch different classes of defects.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Comparative / process.
- **Why this concept needs its own page:** A pipeline that runs successfully can still produce incorrect, incomplete or inconsistent data.
- **One-sentence central idea:** Testing data systems checks that data, transformations and pipelines behave as intended under defined conditions; different tests catch different classes of defects.
- **Beginner-friendly explanation:** Introduce schema/contract checks, value and range checks, uniqueness and relationship checks, transformation logic tests, reconciliation and end-to-end pipeline tests. Distinguish testing code from checking actual data. Tests need explicit expectations and representative cases. Explain unit, integration and end-to-end levels without a software testing textbook.
- **Why it matters:** A pipeline that runs successfully can still produce incorrect, incomplete or inconsistent data.

## Core teaching

Introduce schema/contract checks, value and range checks, uniqueness and relationship checks, transformation logic tests, reconciliation and end-to-end pipeline tests. Distinguish testing code from checking actual data. Tests need explicit expectations and representative cases. Explain unit, integration and end-to-end levels without a software testing textbook.

### Worked example

After transforming orders, test that order IDs are unique, totals match line items within defined rules, required fields exist and row counts reconcile with expected inputs.

### What to understand beyond the definition

Passing tests show that checked expectations held for tested cases; they do not prove all data is correct. Weak tests can encode wrong assumptions. Data quality monitoring complements but does not replace tests.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Testing data systems checks that data, transformations and pipelines behave as intended under defined conditions; different tests catch different classes of defects.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** FND-43 — Deploying and Operating Data Systems. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-41 — Distributed Processing and Query Engines: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-43 — Deploying and Operating Data Systems: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** Testing data systems checks that data, transformations and pipelines behave as intended under defined conditions; different tests catch different classes of defects.

**Main visual:** A pipeline with checkpoints at schema, values, relationships, transformation and end-to-end output; one failed check routes to investigation.

**Natural reading path:** A pipeline with checkpoints at schema, values, relationships, transformation and end-to-end output; one failed check routes to investigation.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** Testing data systems checks that data, transformations and pipelines behave as intended under defined conditions; different tests catch different classes of defects.

**What must not be implied:** Passing tests show that checked expectations held for tested cases; they do not prove all data is correct. Weak tests can encode wrong assumptions. Data quality monitoring complements but does not replace tests.

**What to omit:** Testing frameworks, exhaustive test taxonomy, observability dashboard and ML evaluation.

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

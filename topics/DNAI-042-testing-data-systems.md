# DNAI-042 — Testing Data Systems

**Part:** 3 — Working with Data  
**Position:** Concept 42  
**Prerequisites:** DNAI-029 — Data Modelling; DNAI-030 — Relational Data, Tables, Keys and Constraints; DNAI-034 — Data Transformation; DNAI-038 — Data Pipelines and Orchestration  
**Previous concept:** DNAI-041 — Distributed Processing and Query Engines  
**Next concept:** DNAI-043 — Deploying and Operating Data Systems  
**Required visual header label:** `WORKING WITH DATA • DNAI-042`  
**Planned image:** `assets/testing-data-systems-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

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

**Later ideas it prepares for:** DNAI-043 — Deploying and Operating Data Systems. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-041 — Distributed Processing and Query Engines: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-043 — Deploying and Operating Data Systems: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — approved for evaluation pilot

**One idea the image should teach:** Tests compare a data system's observed behaviour with explicit expectations at different points, catching different kinds of defects.

**Main visual:** A simple data pipeline with three test layers/checkpoints:
- Input/data checks: required fields, allowed ranges, uniqueness and relationships.
- Transformation checks: known input produces expected output; include one small example such as line items summing to an order total.
- Pipeline/integration check: expected records arrive at the final destination and reconcile with the input under stated rules.
Show one failed expectation stopping or flagging the run for investigation. Distinguish tests of transformation logic from checks on actual data.

**Natural reading path:** Define expectation → test data/rule/flow → pass or fail → investigate and correct.

**Essential labels:** Expectation, test, observed result, pass/fail. Include the exact title and `WORKING WITH DATA • DNAI-042`.

**Takeaway:** A test provides evidence about a defined expectation and tested cases; it does not prove every possible outcome is correct.

**What must not be implied:** Passing tests do not prove all data is correct; tests can encode incorrect assumptions. Tests differ from ongoing production observability and monitoring (DNAI-043 and Part 4). A test suite is not a guarantee of zero defects.

**What to omit:** Testing-framework syntax, exhaustive software-testing taxonomy, observability dashboards and ML model evaluation.

**Density intention:** One pipeline with a few distinct checkpoints and one visible failure. Avoid a checklist wall; the companion page can explain test levels and examples.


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
- Architecture and boundary review: Passed as part of Pass 8 Group C. Tests check explicit expectations before or during change; DNAI-043 covers production release and ongoing operation. Data quality/validation and observability in Part 4 extend related responsibilities but are not substitutes for a defined test.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 3 series label: Confirmed — `WORKING WITH DATA • DNAI-042`.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: Not created; create after the author uploads and approves the image.
- Author review date: 27 December 2026.

## Image generation

The teaching text and visual brief are approved for an isolated EVALUATION PILOT using the confirmed Part 3 identity. This does not release book-wide production.
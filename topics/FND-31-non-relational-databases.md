# FND-31 — Non-Relational Databases

**Part:** 3 — Working with Data  
**Position:** Concept 31  
**Prerequisites:** FND-28 — Databases and Database Management Systems; FND-29 — Data Modelling  
**Previous concept:** FND-30 — Relational Data, Tables, Keys and Constraints  
**Next concept:** FND-32 — SQL and Queries  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/non-relational-databases-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

Non-relational databases use data models and access patterns beyond the traditional relational table model; different families optimise for different needs and trade-offs.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Comparative / relational.
- **Why this concept needs its own page:** Not all data shapes, access patterns and scale requirements fit one relational design equally well.
- **One-sentence central idea:** Non-relational databases use data models and access patterns beyond the traditional relational table model; different families optimise for different needs and trade-offs.
- **Beginner-friendly explanation:** Introduce document, key-value, wide-column and graph families by the shape of data and the operations they make natural. Explain flexible schemas as managed flexibility, not absence of structure. Selection depends on relationships, query patterns, consistency needs, scale, operational skill and constraints. Relational systems remain useful and often coexist with non-relational stores.
- **Why it matters:** Not all data shapes, access patterns and scale requirements fit one relational design equally well.

## Core teaching

Introduce document, key-value, wide-column and graph families by the shape of data and the operations they make natural. Explain flexible schemas as managed flexibility, not absence of structure. Selection depends on relationships, query patterns, consistency needs, scale, operational skill and constraints. Relational systems remain useful and often coexist with non-relational stores.

### Worked example

A product catalogue may fit document records; a session lookup may fit key-value access; a social network relationship query may fit a graph model.

### What to understand beyond the definition

No family is universally faster or more scalable. 'NoSQL' is a broad umbrella, not one architecture; many systems support transactions or structured schemas in different ways.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Non-relational databases use data models and access patterns beyond the traditional relational table model; different families optimise for different needs and trade-offs.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** FND-32 — SQL and Queries. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-30 — Relational Data, Tables, Keys and Constraints: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-32 — SQL and Queries: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** Non-relational databases use data models and access patterns beyond the traditional relational table model; different families optimise for different needs and trade-offs.

**Main visual:** A central 'choose by data shape and access pattern' branching into document, key-value, wide-column and graph examples, without ranking.

**Natural reading path:** A central 'choose by data shape and access pattern' branching into document, key-value, wide-column and graph examples, without ranking.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** Non-relational databases use data models and access patterns beyond the traditional relational table model; different families optimise for different needs and trade-offs.

**What must not be implied:** No family is universally faster or more scalable. 'NoSQL' is a broad umbrella, not one architecture; many systems support transactions or structured schemas in different ways.

**What to omit:** Vendor feature matrices, CAP theorem, database internals and claim that NoSQL replaces relational databases.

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

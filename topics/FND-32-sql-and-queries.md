# FND-32 — SQL and Queries

**Part:** 3 — Working with Data  
**Position:** Concept 32  
**Prerequisites:** FND-17 — Programming Languages; FND-28 — Databases and Database Management Systems; FND-30 — Relational Data, Tables, Keys and Constraints  
**Previous concept:** FND-31 — Non-Relational Databases  
**Next concept:** FND-33 — Data Ingestion  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/sql-and-queries-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

SQL is a language for expressing requests to work with relational data; a query describes the desired result while the DBMS determines how to retrieve it.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Foundational / process.
- **Why this concept needs its own page:** Readers need a way to understand how people ask questions of relational databases and combine related data.
- **One-sentence central idea:** SQL is a language for expressing requests to work with relational data; a query describes the desired result while the DBMS determines how to retrieve it.
- **Beginner-friendly explanation:** Introduce SELECT, FROM, WHERE, JOIN, GROUP BY and ORDER BY as ideas, not a syntax course. Distinguish declarative intent from procedural step-by-step instructions: SQL describes what result is wanted. Explain that joins connect related rows and aggregation summarises groups. A DBMS parses and plans the query; physical execution details belong elsewhere.
- **Why it matters:** Readers need a way to understand how people ask questions of relational databases and combine related data.

## Core teaching

Introduce SELECT, FROM, WHERE, JOIN, GROUP BY and ORDER BY as ideas, not a syntax course. Distinguish declarative intent from procedural step-by-step instructions: SQL describes what result is wanted. Explain that joins connect related rows and aggregation summarises groups. A DBMS parses and plans the query; physical execution details belong elsewhere.

### Worked example

Ask for the names of members with active loans, joining Members to Loans, filtering active records and selecting the relevant names.

### What to understand beyond the definition

SQL dialects vary. Query output order is not guaranteed without ORDER BY. A query can be syntactically valid but semantically wrong or inefficient.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- SQL is a language for expressing requests to work with relational data; a query describes the desired result while the DBMS determines how to retrieve it.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** FND-33 — Data Ingestion. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-31 — Non-Relational Databases: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-33 — Data Ingestion: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** SQL is a language for expressing requests to work with relational data; a query describes the desired result while the DBMS determines how to retrieve it.

**Main visual:** Show a natural-language question becoming a simple query shape over two related tables and a result set; labels for filter, join and group.

**Natural reading path:** Show a natural-language question becoming a simple query shape over two related tables and a result set; labels for filter, join and group.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** SQL is a language for expressing requests to work with relational data; a query describes the desired result while the DBMS determines how to retrieve it.

**What must not be implied:** SQL dialects vary. Query output order is not guaranteed without ORDER BY. A query can be syntactically valid but semantically wrong or inefficient.

**What to omit:** Full SQL grammar, window functions, query-plan operators, stored procedures and database administration.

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

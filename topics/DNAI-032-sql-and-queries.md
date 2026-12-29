# DNAI-032 — SQL and Queries

**Part:** 3 — Working with Data  
**Position:** Concept 32  
**Prerequisites:** DNAI-017 — Programming Languages; DNAI-028 — Databases and Database Management Systems; DNAI-030 — Relational Data, Tables, Keys and Constraints  
**Previous concept:** DNAI-031 — Non-Relational Databases  
**Next concept:** DNAI-033 — Data Ingestion  
**Required visual header label:** `WORKING WITH DATA • DNAI-032`  
**Planned image:** `assets/sql-and-queries-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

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

**Later ideas it prepares for:** DNAI-033 — Data Ingestion. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-031 — Non-Relational Databases: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-033 — Data Ingestion: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — approved for evaluation pilot

**One idea the image should teach:** A SQL query expresses the result wanted from relational data; the DBMS determines how to retrieve it.

**Main visual:** Question → Members and Loans tables linked by MemberID → query intent (SELECT/FROM/JOIN/WHERE) → result set of member names with active loans. Teach clauses by their role, not as a syntax tutorial. Show only a compact readable query shape. Keep ORDER BY as a small qualification: result order is not guaranteed without it. Omit grammar, window functions and query-plan internals.

**Natural reading path:** One dominant concept-led flow/comparison; use arrows and labels to make the relationship unambiguous.

**Essential labels:** Include the exact topic ID, full title and Part 3 label: WORKING WITH DATA • DNAI-032. Use only labels needed to explain the example.

**Takeaway:** SQL states what relational result is wanted; the DBMS determines how to retrieve it.

**What must not be implied:** Rows have no guaranteed display order without ORDER BY; dialects vary; syntactic validity does not guarantee correct meaning or good performance.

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
- Part 3 series label: Confirmed — WORKING WITH DATA • DNAI-032.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: Not created; create after the author uploads and approves the image.
- Author review date: 27 December 2026.

## Image generation

The teaching text and visual brief are approved for an isolated EVALUATION PILOT using the confirmed Part 3 identity. This does not release book-wide production.

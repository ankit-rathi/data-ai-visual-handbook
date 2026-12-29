# DNAI-031 — Non-Relational Databases

**Part:** 3 — Working with Data  
**Position:** Concept 31  
**Prerequisites:** DNAI-028 — Databases and Database Management Systems; DNAI-029 — Data Modelling  
**Previous concept:** DNAI-030 — Relational Data, Tables, Keys and Constraints  
**Next concept:** DNAI-032 — SQL and Queries  
**Required visual header label:** `WORKING WITH DATA • DNAI-031`  
**Planned image:** `assets/non-relational-databases-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

Non-relational databases use data models and access patterns beyond the traditional relational table model. Different families organise data differently and suit different relationships, queries and operational constraints.

## Teaching responsibility

- **Teaching shape:** Comparative / relational.
- **Why this concept needs its own page:** Not all data shapes, access patterns and scale requirements fit one relational design equally well.
- **One-sentence central idea:** Non-relational databases use data models and access patterns beyond the traditional relational table model; different families optimise for different needs and trade-offs.
- **Beginner-friendly explanation:** Introduce document, key-value, wide-column and graph families by the shape of data and the operations they make natural. Explain flexible schemas as managed flexibility, not absence of structure. Selection depends on relationships, query patterns, consistency needs, scale, operational skill and constraints. Relational systems remain useful and often coexist with non-relational stores.
- **Why it matters:** Not all data shapes, access patterns and scale requirements fit one relational design equally well.

## Core teaching

Non-relational databases use models other than the traditional relational table model. The label covers several different families, not one common architecture. They are often chosen when a particular data shape or access pattern makes their model useful.

- **Key-value:** stores a value under a key; useful when the main operation is retrieving a value by its key, such as looking up a session.
- **Document:** stores records as documents with fields, often allowing nested or varying structures; useful for product records with differing attributes.
- **Wide-column:** organises data into rows and flexible sets of columns grouped into column families; useful for particular large-scale, distributed access patterns.
- **Graph:** represents entities as nodes and their connections as edges; useful when traversing relationships is central, such as social or route networks.

These families differ in query capabilities, consistency and transaction support, scaling approaches, operational complexity and data modelling. Flexible schema does not mean no structure: applications and teams still need conventions and validation. Relational and non-relational systems commonly coexist, each serving workloads for which it is suitable.

### Worked example

A shop might use a document model for product descriptions with category-specific attributes, a key-value store for short-lived shopping sessions, and a relational database for orders that need carefully managed relationships and transactions. These choices depend on workload and requirements, not a universal ranking.

### What to understand beyond the definition

- No family is universally faster, cheaper or more scalable; performance depends on data, workload, design and implementation.
- 'NoSQL' is an umbrella term, not one architecture, and does not mean 'no SQL' in every system.
- Non-relational does not mean schema-free, transaction-free or inconsistent by definition.
- Relational databases remain valuable and often coexist with non-relational stores.
- Keep detailed SQL language and query teaching for DNAI-032.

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

**Later ideas it prepares for:** DNAI-032 — SQL and Queries. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-030 — Relational Data, Tables, Keys and Constraints: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-032 — SQL and Queries: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** Non-relational is an umbrella for different data models; choose a family by the shape of the data and the access pattern, not by a blanket claim that it is better.

**Main visual:** Place one central question—“What shape of data and access do we need?”—with four distinct model examples around it: key → value (session lookup); document with nested fields (product); wide row with grouped columns (time/device readings); graph nodes and edges (social connections). Keep each example recognisable and concise. A small footer can show that relational systems remain useful and may coexist.

**Natural reading path:** Workload need → data/access pattern → suitable model family, with trade-offs considered.

**Essential labels:** KEY–VALUE, DOCUMENT, WIDE-COLUMN, GRAPH, DATA SHAPE, ACCESS PATTERN, TRADE-OFFS.

**Takeaway:** Non-relational databases are different models for different access patterns—not one replacement for relational databases.

**Must not imply:** All NoSQL systems are alike; any family is always faster or more scalable; flexible schema means no rules; relational databases are obsolete.

**Omit:** Vendor logos, CAP theorem, detailed consistency models, database internals, benchmark rankings and exhaustive product comparisons.

**Density intention:** Four small, concrete model examples around one selection principle; avoid a feature-matrix poster.

## Companion reader page

The reader page should deepen the visual with:
- A fuller explanation of the concept and its terminology.
- The worked example, including assumptions and relevant steps.
- Practical trade-offs, limitations and common misunderstandings.
- A clear distinction from the previous and next concepts.
- Relevant links to related concepts without repeating their central lessons.

**The image should establish the mental model; the companion page should explain its nuance.**

## Review and approval

- Teaching text: Author-approved after integrated Pass 8 Group A review.
- Architecture and boundary review: Passed against DNAI-027 through DNAI-031 as a connected sequence; no concept additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 3 series label: Confirmed — `WORKING WITH DATA • DNAI-031`.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: To be created after the author uploads and approves the visual note.
- Editorial approval date: 27 December 2026.

## Image generation

**Evaluation pilot authorised.** Generate only in `EVALUATION PILOT` mode using the approved teaching text, visual brief, current Project Bible and reusable prompt. Keep the candidate outside `assets/` until the author reviews and accepts it. This topic-level approval does not release book-wide production.

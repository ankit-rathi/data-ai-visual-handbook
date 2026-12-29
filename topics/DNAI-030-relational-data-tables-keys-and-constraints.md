# DNAI-030 — Relational Data, Tables, Keys and Constraints

**Part:** 3 — Working with Data  
**Position:** Concept 30  
**Prerequisites:** DNAI-029 — Data Modelling; DNAI-028 — Databases and Database Management Systems  
**Previous concept:** DNAI-029 — Data Modelling  
**Next concept:** DNAI-031 — Non-Relational Databases  
**Required visual header label:** `WORKING WITH DATA • DNAI-030`  
**Planned image:** `assets/relational-data-tables-keys-and-constraints-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

The relational model organises data as relations, commonly displayed as tables. Keys identify rows and connect related tables; constraints define conditions that stored data must satisfy.

## Teaching responsibility

- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Relational structures are a major foundation for databases, SQL and analytical systems.
- **One-sentence central idea:** The relational model represents data as relations commonly shown as tables, with keys identifying rows and constraints expressing rules that valid data must obey.
- **Beginner-friendly explanation:** Explain rows as records/tuples, columns as attributes, and a table as a relation. A primary key identifies a row; a foreign key refers to a key in another relation; constraints restrict allowed states and protect integrity. Explain that table display order is not guaranteed unless requested and that relationships are represented through keys rather than physically nesting whole records.
- **Why it matters:** Relational structures are a major foundation for databases, SQL and analytical systems.

## Core teaching

The **relational model** represents data using relations. In everyday database work, a relation is commonly displayed as a **table**: columns describe attributes and rows represent individual records (tuples). A table's displayed row order is not guaranteed unless a query explicitly requests an order.

A **primary key** is the attribute or combination of attributes chosen to identify each row uniquely. A **foreign key** is an attribute or set of attributes whose values refer to a candidate or primary key in another table (or, in some designs, the same table). It expresses a relationship and can prevent references to rows that do not exist.

**Constraints** define conditions that valid data must satisfy. Examples include uniqueness, required values (NOT NULL), allowed values (CHECK) and valid references (foreign keys). Constraints protect the integrity of the data states they actually express; they do not automatically capture every business rule.

A relational design separates related subjects into tables and connects them through keys. It does not mean that related records are physically nested inside one another.

### Worked example

A Members table uses MemberID to identify each member. A Loans table has its own LoanID and a MemberID foreign-key value referring to Members.MemberID. A foreign-key constraint can reject a loan that refers to a member record that does not exist. A separate rule may be needed to prevent a member from borrowing more than the permitted number of books.

### What to understand beyond the definition

- A table is not merely a spreadsheet: relations have defined semantics, and row order is not inherent.
- A primary key may consist of more than one column; do not imply every table needs a single numeric ID.
- A foreign key represents a reference; it does not automatically mean one-to-one or one-to-many without considering the data and constraints.
- Constraints enforce only declared rules. Business rules may require additional application or database logic.
- Keep SQL query syntax and joins in depth for DNAI-032.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- The relational model represents data as relations commonly shown as tables, with keys identifying rows and constraints expressing rules that valid data must obey.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** DNAI-031 — Non-Relational Databases. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-029 — Data Modelling: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-031 — Non-Relational Databases: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** Relational tables represent related data; primary keys identify rows, foreign keys connect them, and constraints reject invalid states.

**Main visual:** Show two compact tables: MEMBERS (MemberID, Name) and LOANS (LoanID, MemberID, ReturnDate). Highlight MemberID as the primary key in MEMBERS and as a foreign key in LOANS. Show one valid loan reference connecting to an existing member, then one invalid reference being rejected by a foreign-key constraint. Include one small note that constraints enforce declared rules only.

**Natural reading path:** Identify a row → reference a related row → check the rule → accept valid data or reject invalid data.

**Essential labels:** TABLE / RELATION, ROW, COLUMN, PRIMARY KEY, FOREIGN KEY, CONSTRAINT, VALID REFERENCE, REJECTED INVALID REFERENCE.

**Takeaway:** Keys identify and connect rows; constraints protect the rules that have been declared.

**Must not imply:** Tables are spreadsheets with meaningful default order; every primary key is a single ID column; foreign keys automatically express every business rule; constraints guarantee all data is correct.

**Omit:** SQL syntax, detailed joins, normal forms, indexes, query plans and vendor-specific diagrams.

**Density intention:** One dominant two-table relationship with a small valid/invalid comparison.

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
- Part 3 series label: Confirmed — `WORKING WITH DATA • DNAI-030`.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: To be created after the author uploads and approves the visual note.
- Editorial approval date: 27 December 2026.

## Image generation

**Evaluation pilot authorised.** Generate only in `EVALUATION PILOT` mode using the approved teaching text, visual brief, current Project Bible and reusable prompt. Keep the candidate outside `assets/` until the author reviews and accepts it. This topic-level approval does not release book-wide production.

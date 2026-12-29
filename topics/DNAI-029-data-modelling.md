# DNAI-029 — Data Modelling

**Part:** 3 — Working with Data  
**Position:** Concept 29  
**Prerequisites:** DNAI-003 — Entities, Attributes and Relationships; DNAI-012 — Schemas, Semantics and Vocabularies; DNAI-028 — Databases and Database Management Systems  
**Previous concept:** DNAI-028 — Databases and Database Management Systems  
**Next concept:** DNAI-030 — Relational Data, Tables, Keys and Constraints  
**Required visual header label:** `WORKING WITH DATA • DNAI-029`  
**Planned image:** `assets/data-modelling-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

Data modelling is the purposeful description of the important things in a domain, their properties, relationships and rules so that a system can represent information consistently for a particular use.

## Teaching responsibility

- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Before choosing tables or database technology, designers need to decide what the data means and how the parts relate.
- **One-sentence central idea:** Data modelling describes the important things in a domain, their properties and relationships, so data can be represented consistently for a purpose.
- **Beginner-friendly explanation:** Move from a real-world domain to entities/concepts, attributes, relationships, rules and then a representation suitable for a use. Distinguish conceptual, logical and physical models at a high level: what matters, how it is structured, and how a technology implements it. A model is a purposeful simplification, not a complete copy of reality.
- **Why it matters:** Before choosing tables or database technology, designers need to decide what the data means and how the parts relate.

## Core teaching

A **data model** is a simplified representation of a domain. It identifies which things matter for a purpose, what properties describe them, how they relate and which rules should hold. It is not a complete copy of reality: it selects details that support a particular question or activity.

A useful modelling journey moves from the domain to a representation:
- **Conceptual model:** identifies the important concepts and their relationships in language people in the domain can discuss.
- **Logical model:** makes the structure more precise by defining entities, attributes, relationships, identifiers and relevant rules, without committing to a particular database technology.
- **Physical model:** describes how a chosen technology will implement the structure, such as tables, columns, data types, keys and indexes.

These are levels of detail, not necessarily three separate documents or a rigid one-way process. Teams may move between them as they learn more. The right model depends on the purpose and intended users.

### Worked example

For a library, a conceptual model identifies Member, Book and Loan and the fact that a loan connects a member to a book. A logical model adds useful properties such as MemberID, BookID, LoanDate and ReturnDate, plus relationship rules. A physical relational design may later implement these as tables and keys.

### What to understand beyond the definition

- A data model is not the same thing as a diagram, database schema or physical database; a diagram is one way to communicate a model.
- Modelling decisions depend on purpose, scope and business meaning. Different uses may need different models of the same domain.
- Do not imply conceptual, logical and physical modelling must always be completed in a strict waterfall sequence.
- Keep relational table design and key mechanics for DNAI-030.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Data modelling describes the important things in a domain, their properties and relationships, so data can be represented consistently for a purpose.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** DNAI-030 — Relational Data, Tables, Keys and Constraints. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-028 — Databases and Database Management Systems: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-030 — Relational Data, Tables, Keys and Constraints: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** Modelling turns a real-world domain into a purposeful representation by selecting concepts, properties, relationships and rules before choosing a database implementation.

**Main visual:** Use the library example across three visibly distinct levels. First show the real-world situation (member borrows a book). Next show a conceptual model with Member, Book and Loan and their relationships. Then show a technology-neutral logical model with selected attributes and a simple relationship rule. A small, clearly subordinate note may say that a physical design later maps the model to a chosen technology; do not turn this page into a table/key lesson.

**Natural reading path:** Domain and purpose → important concepts and relationships → precise logical structure → later implementation.

**Essential labels:** PURPOSE, DOMAIN, CONCEPTUAL MODEL, MEMBER, BOOK, LOAN, ATTRIBUTES, RELATIONSHIPS, LOGICAL MODEL, PHYSICAL IMPLEMENTATION (later).

**Takeaway:** A data model is a purposeful simplification of a domain—not a copy of reality or a database product.

**Must not imply:** Every model is a relational schema; a diagram is the model itself; conceptual/logical/physical work always follows a rigid waterfall; one model serves every purpose.

**Omit:** Full ER notation, normalisation, SQL, indexes, vendor-specific schema tools and exhaustive modelling methodology.

**Density intention:** One left-to-right progression with enough contrast to distinguish the model levels.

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
- Part 3 series label: Confirmed — `WORKING WITH DATA • DNAI-029`.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: To be created after the author uploads and approves the visual note.
- Editorial approval date: 27 December 2026.

## Image generation

**Evaluation pilot authorised.** Generate only in `EVALUATION PILOT` mode using the approved teaching text, visual brief, current Project Bible and reusable prompt. Keep the candidate outside `assets/` until the author reviews and accepts it. This topic-level approval does not release book-wide production.

# FND-30 — Relational Data, Tables, Keys and Constraints

**Part:** 3 — Working with Data  
**Position:** Concept 30  
**Prerequisites:** FND-29 — Data Modelling; FND-28 — Databases and Database Management Systems  
**Previous concept:** FND-29 — Data Modelling  
**Next concept:** FND-31 — Non-Relational Databases  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/relational-data-tables-keys-and-constraints-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

The relational model represents data as relations commonly shown as tables, with keys identifying rows and constraints expressing rules that valid data must obey.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Relational structures are a major foundation for databases, SQL and analytical systems.
- **One-sentence central idea:** The relational model represents data as relations commonly shown as tables, with keys identifying rows and constraints expressing rules that valid data must obey.
- **Beginner-friendly explanation:** Explain rows as records/tuples, columns as attributes, and a table as a relation. A primary key identifies a row; a foreign key refers to a key in another relation; constraints restrict allowed states and protect integrity. Explain that table display order is not guaranteed unless requested and that relationships are represented through keys rather than physically nesting whole records.
- **Why it matters:** Relational structures are a major foundation for databases, SQL and analytical systems.

## Core teaching

Explain rows as records/tuples, columns as attributes, and a table as a relation. A primary key identifies a row; a foreign key refers to a key in another relation; constraints restrict allowed states and protect integrity. Explain that table display order is not guaranteed unless requested and that relationships are represented through keys rather than physically nesting whole records.

### Worked example

Members and Loans are separate tables; MemberID identifies a member and a foreign key in Loan connects each loan to its member.

### What to understand beyond the definition

A table is not simply a spreadsheet: relational theory has defined semantics. Keys and constraints enforce only rules actually declared; not every business rule is automatically captured.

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

**Later ideas it prepares for:** FND-31 — Non-Relational Databases. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-29 — Data Modelling: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-31 — Non-Relational Databases: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** The relational model represents data as relations commonly shown as tables, with keys identifying rows and constraints expressing rules that valid data must obey.

**Main visual:** Two related tables with primary-key markers and a foreign-key connector; one constraint callout showing a rejected invalid reference.

**Natural reading path:** Two related tables with primary-key markers and a foreign-key connector; one constraint callout showing a rejected invalid reference.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** The relational model represents data as relations commonly shown as tables, with keys identifying rows and constraints expressing rules that valid data must obey.

**What must not be implied:** A table is not simply a spreadsheet: relational theory has defined semantics. Keys and constraints enforce only rules actually declared; not every business rule is automatically captured.

**What to omit:** SQL query syntax, joins in depth, normal forms and index internals.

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

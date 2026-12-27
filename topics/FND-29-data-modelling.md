# FND-29 — Data Modelling

**Part:** 3 — Working with Data  
**Position:** Concept 29  
**Prerequisites:** FND-03 — Entities, Attributes and Relationships; FND-12 — Schemas, Semantics and Vocabularies; FND-28 — Databases and Database Management Systems  
**Previous concept:** FND-28 — Databases and Database Management Systems  
**Next concept:** FND-30 — Relational Data, Tables, Keys and Constraints  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/data-modelling-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

Data modelling describes the important things in a domain, their properties and relationships, so data can be represented consistently for a purpose.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Before choosing tables or database technology, designers need to decide what the data means and how the parts relate.
- **One-sentence central idea:** Data modelling describes the important things in a domain, their properties and relationships, so data can be represented consistently for a purpose.
- **Beginner-friendly explanation:** Move from a real-world domain to entities/concepts, attributes, relationships, rules and then a representation suitable for a use. Distinguish conceptual, logical and physical models at a high level: what matters, how it is structured, and how a technology implements it. A model is a purposeful simplification, not a complete copy of reality.
- **Why it matters:** Before choosing tables or database technology, designers need to decide what the data means and how the parts relate.

## Core teaching

Move from a real-world domain to entities/concepts, attributes, relationships, rules and then a representation suitable for a use. Distinguish conceptual, logical and physical models at a high level: what matters, how it is structured, and how a technology implements it. A model is a purposeful simplification, not a complete copy of reality.

### Worked example

For a library, model Member, Book and Loan; a loan connects one member with one book and has dates and a return status.

### What to understand beyond the definition

Do not conflate a model with a database schema or diagram. Different purposes can justify different models; one model rarely captures every business perspective.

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

**Later ideas it prepares for:** FND-30 — Relational Data, Tables, Keys and Constraints. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-28 — Databases and Database Management Systems: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-30 — Relational Data, Tables, Keys and Constraints: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** Data modelling describes the important things in a domain, their properties and relationships, so data can be represented consistently for a purpose.

**Main visual:** Transform a small library domain into entity/relationship concepts, then a simplified logical structure; keep the stages visibly distinct.

**Natural reading path:** Transform a small library domain into entity/relationship concepts, then a simplified logical structure; keep the stages visibly distinct.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** Data modelling describes the important things in a domain, their properties and relationships, so data can be represented consistently for a purpose.

**What must not be implied:** Do not conflate a model with a database schema or diagram. Different purposes can justify different models; one model rarely captures every business perspective.

**What to omit:** Full ER notation, normalisation theory, UML catalogues and physical index design.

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

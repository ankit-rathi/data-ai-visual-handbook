# FND-27 — Files and Object Storage

**Part:** 3 — Working with Data  
**Position:** Concept 27  
**Prerequisites:** FND-15 — Memory and Storage; FND-26 — Identity, Authentication and Authorisation  
**Previous concept:** FND-26 — Identity, Authentication and Authorisation  
**Next concept:** FND-28 — Databases and Database Management Systems  
**Required visual header label:** PENDING AUTHOR CONFIRMATION — Part 3 series label is not yet defined in PROJECT_BIBLE.md. Do not render an invented label.  
**Planned image:** `assets/files-and-object-storage-v01.png`  
**Status:** Teaching text and visual brief drafted for integrated Part 3 review. Not author-approved; image generation not authorised.

## Purpose

Files organise named content as units; object storage stores objects with data and associated metadata, addressed through identifiers and accessed through defined operations.

This concept should give a beginner a usable mental model of the subject, show why it matters in a working data system and establish its boundaries with neighbouring concepts.

## Teaching responsibility

- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Readers need to understand where data is kept before learning databases and data platforms.
- **One-sentence central idea:** Files organise named content as units; object storage stores objects with data and associated metadata, addressed through identifiers and accessed through defined operations.
- **Beginner-friendly explanation:** Explain a file as a named unit in a file system with a path and organisation; explain object storage as objects held in a scalable service or namespace and accessed by key/identifier. Clarify that object storage is not simply a folder on a remote disk. Introduce buckets/containers only as common namespace concepts, not vendor-specific products. Cover access permissions and durability at a conceptual level without implying that storage removes the need for backup, retention or governance.
- **Why it matters:** Readers need to understand where data is kept before learning databases and data platforms.

## Core teaching

Explain a file as a named unit in a file system with a path and organisation; explain object storage as objects held in a scalable service or namespace and accessed by key/identifier. Clarify that object storage is not simply a folder on a remote disk. Introduce buckets/containers only as common namespace concepts, not vendor-specific products. Cover access permissions and durability at a conceptual level without implying that storage removes the need for backup, retention or governance.

### Worked example

A photo archive stores original image files in folders on a computer; a cloud object store keeps each image as an object with an identifier and metadata such as capture date and content type.

### What to understand beyond the definition

A file is a logical unit, not a physical disk sector. Object storage is not a relational database and is not normally updated like a row in a table. File systems can also be remote; local versus cloud is not the defining distinction.

## Essential limits and common confusion

- Do not treat a tool, product or vendor implementation as the definition of the concept.
- Distinguish the concept's purpose from the mechanisms or technologies used to implement it.
- A successful technical operation does not automatically prove data accuracy, completeness, fitness for use or business correctness.
- Explain trade-offs in context; avoid universal claims such as always faster, always cheaper or infinitely scalable.
- Preserve the distinction between this topic and its neighbours described below.

## Boundaries and coherence

**This page teaches:**
- Files organise named content as units; object storage stores objects with data and associated metadata, addressed through identifiers and accessed through defined operations.
- The main responsibilities, mechanisms and trade-offs described in the teaching scope.
- The worked example and the limits necessary to avoid a misleading mental model.

**It does not teach:**
- The full implementation details of a specific vendor, product or framework.
- The central lesson assigned to the previous or next concept.
- Advanced internals that are not needed for a beginner's first mental model.

**Earlier ideas it relies on:** the stated prerequisites and the Part 1 foundations of data, representation, meaning, metadata and schemas. Refer back without reteaching them.

**Later ideas it prepares for:** FND-28 — Databases and Database Management Systems. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- FND-26 — Identity, Authentication and Authorisation: provides the preceding capability or concept; this page builds on it rather than repeating it.
- FND-28 — Databases and Database Management Systems: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Visual brief — draft

**One idea the image should teach:** Files organise named content as units; object storage stores objects with data and associated metadata, addressed through identifiers and accessed through defined operations.

**Main visual:** Contrast a hierarchical file path with a flat/object namespace where each object has an identifier, data and metadata; show a client accessing an object by key.

**Natural reading path:** Contrast a hierarchical file path with a flat/object namespace where each object has an identifier, data and metadata; show a client accessing an object by key.

**Essential labels:** Use only labels that clarify the main visual. Include the exact topic ID and full title. The Part 3 series label is pending author confirmation; do not invent or render one.

**Takeaway:** Files organise named content as units; object storage stores objects with data and associated metadata, addressed through identifiers and accessed through defined operations.

**What must not be implied:** A file is a logical unit, not a physical disk sector. Object storage is not a relational database and is not normally updated like a row in a table. File systems can also be remote; local versus cloud is not the defining distinction.

**What to omit:** Database tables, SQL, block storage internals, vendor-specific buckets and durability percentages.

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

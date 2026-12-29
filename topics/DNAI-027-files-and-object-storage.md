# DNAI-027 — Files and Object Storage

**Part:** 3 — Working with Data  
**Position:** Concept 27  
**Prerequisites:** DNAI-015 — Memory and Storage; DNAI-026 — Identity, Authentication and Authorisation  
**Previous concept:** DNAI-026 — Identity, Authentication and Authorisation  
**Next concept:** DNAI-028 — Databases and Database Management Systems  
**Required visual header label:** `WORKING WITH DATA • DNAI-027`  
**Planned image:** `assets/files-and-object-storage-v01.png`  
**Status:** Teaching text and visual brief author-approved for isolated evaluation pilot. Image not yet generated; book-wide production release remains pending.

## Purpose

Files and object storage both hold content, but organise and expose it differently: file systems organise named files through paths and directories, while object storage manages objects addressed by identifiers and accompanied by metadata.

## Teaching responsibility

- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Readers need to understand where data is kept before learning databases and data platforms.
- **One-sentence central idea:** Files organise named content as units; object storage stores objects with data and associated metadata, addressed through identifiers and accessed through defined operations.
- **Beginner-friendly explanation:** Explain a file as a named unit in a file system with a path and organisation; explain object storage as objects held in a scalable service or namespace and accessed by key/identifier. Clarify that object storage is not simply a folder on a remote disk. Introduce buckets/containers only as common namespace concepts, not vendor-specific products. Cover access permissions and durability at a conceptual level without implying that storage removes the need for backup, retention or governance.
- **Why it matters:** Readers need to understand where data is kept before learning databases and data platforms.

## Core teaching

A **file** is a named unit of content managed by a file system. It is commonly located through a path within a directory hierarchy. The file system manages names, directories and operations such as creating, reading, changing and deleting files.

An **object** in object storage is a stored unit that combines the content (the data) with associated metadata and an identifier or key used to access it. Object storage services commonly organise objects within buckets or similar containers. The namespace may look hierarchical to users, but the underlying access model is based on object identifiers and service operations rather than ordinary file-system operations.

Both models can store documents, images, exports and other data. A file system can be remote, and object storage can be accessed over a network; local versus cloud is not the defining distinction.

### Worked example

A photo archive may use folders such as `/events/2026/summer/` to organise files. In object storage, each image is an object with a key such as `events/2026/summer/photo-01.jpg`, its content and metadata such as content type or capture date. The key may contain slashes without making the object a normal file in a directory.

### What to understand beyond the definition

- Object storage is not simply a remote folder or a relational database.
- Do not imply object contents are normally edited in place like file bytes or database rows; many systems replace an object or use versioning for changes.
- Durability is not the same as backup, retention, recoverability or correct access policy.
- File systems can be local or networked; object storage is commonly service-based, but location alone does not define the model.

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

**Later ideas it prepares for:** DNAI-028 — Databases and Database Management Systems. Establish the need for the next concept without teaching its central lesson prematurely.

**Related topics and distinction:**
- DNAI-026 — Identity, Authentication and Authorisation: provides the preceding capability or concept; this page builds on it rather than repeating it.
- DNAI-028 — Databases and Database Management Systems: follows this topic in the learning journey; keep its main teaching responsibility for that page.
- Related architecture topics should be cross-referenced where useful, not duplicated.

**Sequence check:** The Part 3 progression moves from data storage and database foundations into modelling, query and movement, processing patterns, platform architectures, testing and operation. Confirm the local hand-off during the integrated batch review.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** A file system organises named files through paths and directories; object storage manages objects by identifiers, with content and metadata.

**Main visual:** Show the same photo collection represented in two ways. On the left, a small directory tree with a file path leading to one image. On the right, a bucket/container holding an object card that clearly separates **KEY / IDENTIFIER**, **DATA / CONTENT** and **METADATA**. A client accesses the object using its key. Make the contrast about organisation and access model, not local versus cloud.

**Natural reading path:** Choose a photo → locate it by file path OR identify it by object key → retrieve content and associated metadata.

**Essential labels:** FILE SYSTEM, DIRECTORY / PATH, FILE, OBJECT STORAGE, BUCKET / CONTAINER, OBJECT KEY, DATA, METADATA.

**Takeaway:** Files are organised through paths; objects are accessed through identifiers and carry metadata.

**Must not imply:** Object storage is just a remote folder; every object key is a true directory path; object storage is a database; durable storage removes the need for backup or governance.

**Omit:** Block-storage internals, vendor logos, performance or durability percentages, database tables and cloud product screens.

**Density intention:** One clear side-by-side comparison with a single shared example.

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
- Part 3 series label: Confirmed — `WORKING WITH DATA • DNAI-027`.
- Image: Not generated; evaluation-pilot generation is authorised. Book-wide production release remains pending.
- Reader page: To be created after the author uploads and approves the visual note.
- Editorial approval date: 27 December 2026.

## Image generation

**Evaluation pilot authorised.** Generate only in `EVALUATION PILOT` mode using the approved teaching text, visual brief, current Project Bible and reusable prompt. Keep the candidate outside `assets/` until the author reviews and accepts it. This topic-level approval does not release book-wide production.

# DNAI-019 — Data Structures

**Part:** 2 — Understanding computers and software  
**Position:** Concept 19  
**Prerequisites:** DNAI-013 — Bits, Bytes and Binary; DNAI-015 — Memory and Storage; DNAI-018 — Algorithms  
**Previous concept:** DNAI-018 — Algorithms  
**Next concept:** DNAI-020 — Software, Applications and Services  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-019`  
**Planned image:** `assets/data-structures-v01.png`  
**Status:** Teaching text and visual brief author-approved after integrated Pass 7 review. Eligible for isolated evaluation-pilot generation; image not generated; book-wide production release remains pending.

## Purpose

Explain a data structure as a way of organising data so that it can be stored, found, accessed or changed for a particular purpose. Establish the complementary relationship between data structures and algorithms: an algorithm describes a procedure; a data structure shapes how the information used by that procedure is organised.

The reader should understand why the same information can be organised in different ways, and why the choice affects what operations are convenient or costly. This is a conceptual introduction, not a programming tutorial or a catalogue of implementation details.

## Teaching responsibility

- **Teaching shape:** Foundational with a comparative/relational core.
- **Why this concept needs its own page:** DNAI-018 introduces procedures that operate on information. It does not explain how information is organised for those operations. This page supplies the other half of the algorithm-and-data-structure relationship.
- **Central idea:** A data structure organises data so that particular ways of accessing and changing it are supported.
- **Beginner explanation:** Think of a collection of records. The information may be the same, but arranging it as an ordered sequence, grouping it by a key, or connecting it in a hierarchy changes how easily different tasks can be done.
- **Why it matters:** The organisation of data influences the clarity, performance and resource use of software. A suitable structure makes common operations easier; an unsuitable one can make them awkward or expensive.

## Core teaching

### Organisation changes how we work with data

A data structure is an organised way of holding and relating data. It is not merely the data itself. It establishes how items are arranged and what relationships or access patterns are supported.

Use a small garden register as a familiar example:
- An **ordered list** can keep observations in the order they were recorded.
- A **map** (also called a dictionary in some languages) can associate a plant identifier with its current record, making lookup by that identifier natural.
- A **set** can represent distinct items when membership matters and duplicates are not wanted.
- A **tree** can represent hierarchical relationships, such as categories and subcategories.

These are examples, not a required catalogue to memorise. The central point is that different structures make different relationships and operations natural.

### Structures and operations belong together

Common operations include finding an item, adding one, removing one, updating it, or visiting items in an order. A structure's organisation affects how these operations can be performed.

There is no universally best data structure. The choice depends on:
- what information must be represented;
- which operations happen most often;
- whether order, uniqueness, hierarchy or key-based lookup matters;
- the scale of the data and available resources;
- the guarantees the application needs.

A structure that is convenient for one task may be less suitable for another.

### Data structures and algorithms work together

An algorithm is the procedure; a data structure organises the information the procedure works with. An algorithm may use one or more structures, and the choice of structure can change the steps or amount of work required.

Do not imply that every algorithm has one prescribed structure or that a structure alone solves a problem.

## Essential limits and common confusion

- A **data structure** is not the same as a **database**. A database system manages persistent data and provides services such as querying, transactions and administration; it may use many data structures internally. DNAI-028 and later database topics own that subject.
- A **data model** describes the concepts, entities, relationships and rules relevant to a domain (DNAI-029). A data structure is an organisation used to work with data.
- A **file format** describes how information is represented in a file (DNAI-009 and DNAI-040); it is not automatically the same thing as an in-memory data structure.
- Lists, maps, sets and trees are examples, not an exhaustive list.
- Do not claim a particular structure is always faster. Performance depends on implementation, scale, workload and operation.
- Do not introduce formal Big O notation, pointer arithmetic, memory layout or implementation-specific code.
- Do not imply that all data structures are visible as separate physical objects in memory.

## Boundaries and coherence

**This page teaches:** the purpose of data structures; the idea that the same information can be organised in different ways; common structural patterns through a few examples; the relationship between operations, algorithms and organisation.

**It does not teach:** programming syntax or implementation; algorithm design or complexity analysis; database design, tables, indexes or query engines; domain data modelling; file formats or serialization; advanced graph algorithms.

**Earlier ideas it relies on:** bits represent digital information; memory holds information during work; algorithms define procedures; programming languages express instructions.

**Later ideas it prepares for:** software uses structures to manage application data; databases and data modelling explain persistent and domain-level organisation; later algorithms and data systems rely on suitable structures.

**Related distinctions:**
- **DNAI-018 — Algorithms:** procedure versus organisation of the information the procedure uses.
- **DNAI-029 — Data Modelling:** meaning and relationships in a domain versus structures used by software.
- **DNAI-030 — Relational Data, Tables, Keys and Constraints:** a particular data organisation and its integrity rules.
- **DNAI-040 — Data Formats, Partitioning and Compression:** representation and storage organisation, not a general introduction to data structures.

**Sequence check:** DNAI-017 explains how instructions are expressed; DNAI-018 explains the procedure; DNAI-019 explains how the data used by procedures can be organised. DNAI-020 then moves from these building blocks to complete software and services.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** The same information can be organised in different structures, and the structure should suit the operations we need.

**Main visual:** Use a small set of identical plant-record cards. Show the same records arranged in two contrasting, clearly labelled forms: an ordered list (sequence of observations) and a key-based map (plant ID connected to its record). A small secondary tree or set example is optional only if it clarifies a distinct relationship without turning the image into a catalogue; default is to omit it.

**Natural reading path:** shared records → ordered sequence / key-based lookup → different operations become natural → choose based on the task.

**Essential labels:**
- **SAME RECORDS**
- **ORDERED LIST — keep sequence**
- **MAP — find by key**
- **Different organisation supports different operations**
- **Choose for the task**

**Takeaway:** **A data structure organises information for the way we need to use it.**

**Must show:** the information remains the same while its organisation changes; a clear distinction between sequence and key-based lookup; the connection to the operation each structure supports.

**Must not imply:** that a map is a geographic map; that a database is just a list or map; that one structure is universally best; that the visual examples exhaust all structures; that a structure is an algorithm.

**Omit:** code syntax, Big O, pointers, memory diagrams, database tables/indexes, detailed tree or graph theory, exhaustive structure catalogues.

**Density intention:** One shared collection and two meaningful arrangements. Keep the visual contrast obvious; avoid a grid of many data-structure types.

## Companion reader page

Explain what structures organise, why operations influence the choice, and how algorithms use structures. Add a concise comparison of list, map, set and tree with ordinary use cases, while avoiding performance claims that need technical qualification. Clarify data structure versus data model, database and file format. Link to DNAI-018, DNAI-028, DNAI-029 and DNAI-030.

## Integrated review — Pass 7

- Teaching text: Author-approved after integrated Part 2 review.
- Architecture, prerequisites, boundaries and sequence: Passed; no Part 2 topic additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-019`.
- Image: Not generated; no production asset exists. Individual evaluation-pilot eligibility does not release book-wide production.
- Reader page: To be created when an approved visual note is uploaded.
- Editorial approval date: 27 December 2026.

## Pass 7 integrated review notes

The topic was reviewed as part of the complete DNAI-019–DNAI-026 sequence. Its teaching responsibility, prerequisite assumptions, adjacent-topic boundary, example and visual composition were found coherent with the Part 2 learning journey. No architecture change is required.

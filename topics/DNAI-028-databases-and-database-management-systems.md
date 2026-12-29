# DNAI-028 — Databases and Database Management Systems

**Part:** 3 — Working with data  
**Position:** Concept 28  
**Prerequisites:** DNAI-027 — Files and Object Storage; DNAI-012 — Schemas, Semantics and Vocabularies  
**Previous concept:** DNAI-027 — Files and Object Storage  
**Next concept:** DNAI-029 — Data Modelling  
**Required visual header label:** `WORKING WITH DATA • DNAI-028`  
**Planned image:** `assets/databases-and-database-management-systems-v01.png`  
**Status:** Teaching text and visual brief author-approved; `databases-and-database-management-systems-v01.png` uploaded and author-approved. Book-wide production release remains pending.

## Purpose

Establish the distinction between the data being managed and the software that manages it. A database is an organised collection of data; a database management system (DBMS) is the software that defines, stores, retrieves, updates and manages that data.

This is the reader's first clear mental model of a database as more than a file or a physical place where records sit.

## Teaching responsibility

- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Files and objects store data, but applications often need shared, structured access, controlled updates, querying and coordination among multiple users or processes.
- **Central idea:** The database is the organised data; the DBMS is the software that manages access to it.
- **Beginner explanation:** An application sends a request to a DBMS. The DBMS interprets the request, applies the database's structure and rules, reads or changes the stored data, and returns a result. A DBMS may support queries, updates, transactions, concurrent access, integrity rules, access controls and recovery. Which capabilities are provided, and the guarantees they make, depend on the kind of DBMS and its configuration.
- **Why it matters:** Separating the stored collection from the managing software helps explain how applications can safely share data and why database systems provide more than simple file storage.

## Core teaching

### A database is the organised collection

A **database** is an organised collection of related data maintained so it can be accessed and used. The organisation may follow a defined structure, but databases are not all relational tables. Different database systems organise and access data in different ways.

A database is not necessarily one file, one physical machine or one table. Its data may be stored across multiple files, disks or machines while being presented as one managed collection.

### A DBMS is the software that manages it

A **database management system (DBMS)** is software that provides ways to define, store, retrieve, update and manage a database. Applications and people interact with the DBMS through an interface such as a query language or application API; they do not need to manage the underlying storage details directly.

A DBMS commonly provides some combination of:
- **Structure:** definitions that describe how data is organised.
- **Queries:** ways to find and retrieve relevant data.
- **Updates:** ways to add, change or remove data.
- **Coordination:** mechanisms for handling overlapping work from multiple users or processes.
- **Protection and recovery:** controls and recovery mechanisms that help protect data from unauthorised access or failures.

Do not imply every DBMS offers identical capabilities or guarantees. The details depend on the system, configuration and workload.

### A library example

A library application needs to find a book, register a member and record a loan. The database contains organised information about books, members and loans. The DBMS processes the application's requests and manages the corresponding reads and updates.

If two staff members try to loan the same copy at nearly the same time, the DBMS may provide transaction and concurrency mechanisms to coordinate the changes. The exact behaviour depends on the database design and DBMS guarantees; correct business rules still need to be designed and applied.

### What the distinction helps us understand

- The database is the managed collection of data, not the DBMS itself.
- The DBMS is not the application: the application expresses the task, while the DBMS manages the data operations.
- A database is not automatically accurate, complete or well-designed. The DBMS can enforce specified rules, but it cannot invent correct business meaning or guarantee that application logic is right.
- Databases can be relational or non-relational. Do not equate the word *database* with SQL, tables or a single server.

## Essential limits and common confusion

- Do not depict the DBMS as the data itself; show a clear distinction between managing software and stored collection.
- Do not imply every DBMS is relational, uses SQL, runs on one server or provides the same transaction guarantees.
- Do not imply a DBMS automatically makes data accurate or business logic correct.
- Do not turn this introduction into a lesson on data modelling, relational keys, SQL syntax or non-relational database families; those have their own pages.
- Do not imply that files and databases are mutually exclusive. Database systems themselves use files and other storage mechanisms underneath.

## Boundaries and coherence

**This page teaches:** what a database is; what a DBMS is; how an application request passes through the DBMS to managed data; the broad responsibilities and limits of the DBMS.

**It does not teach:** how to design a database schema in detail (DNAI-029); relational tables, keys and constraints (DNAI-030); non-relational database families (DNAI-031); SQL syntax and query construction (DNAI-032); storage-engine internals or transaction isolation levels.

**Earlier ideas it relies on:** files and object storage (DNAI-027); schemas and shared structure/meaning (DNAI-012). Refer back without reteaching them.

**Later ideas it prepares for:** data modelling (DNAI-029), relational data (DNAI-030), non-relational databases (DNAI-031) and SQL and queries (DNAI-032).

**Related distinctions:**
- **DNAI-027 — Files and Object Storage:** files and objects are storage forms; a DBMS provides managed data access and operations. A database may itself use files internally.
- **DNAI-029 — Data Modelling:** explains how to represent the things and relationships a system needs to manage; this page introduces the database environment in which a model may be implemented.
- **DNAI-030 — Relational Data, Tables, Keys and Constraints:** explains the relational organisation of data, not the general definition of every database.
- **DNAI-031 — Non-relational Databases:** explores other database models without redefining the DBMS.
- **DNAI-032 — SQL and Queries:** teaches a language and way to request data, not the database or DBMS itself.

**Sequence check:** Part 3 moves from files and object storage to database foundations, then to modelling and database forms. Keep this page at the level of the database/DBMS distinction so it creates a clear foundation without consuming the next pages' teaching responsibilities.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** A database is the organised collection of data; a DBMS is the software that manages requests to read and change that collection.

**Main visual:** Use the library example. Show a simple library application making a request to a clearly bounded DBMS. Inside or immediately behind the DBMS boundary, show it applying a structure/rule and accessing a distinct organised database containing books, members and loans. Show one read request (find a book) and one update request (record a loan), with a result returning to the application. Keep the database and DBMS visually distinct: the database is the organised data collection; the DBMS is the managing software through which the application works.

**Natural reading path:** Application asks → DBMS manages the request → organised database is read or updated → result returns.

**Essential labels:**
- **LIBRARY APPLICATION**
- **DATABASE MANAGEMENT SYSTEM (DBMS)**
- **ORGANISED DATABASE**
- **READ / FIND A BOOK**
- **UPDATE / RECORD A LOAN**
- **RESULT RETURNS**

**Takeaway:** **The database is the organised data; the DBMS is the software that manages it.**

**Must show:** the distinction between application, DBMS and database; at least one read and one update; the DBMS mediating access to the stored collection.

**Must not imply:** the database is the DBMS; every database is a set of SQL tables; the DBMS guarantees accurate business data; all DBMS products provide identical guarantees.

**Omit:** SQL code, table/key design detail, database product logos, server-room imagery, storage-engine internals, transaction isolation levels and a catalogue of database types.

**Density intention:** One dominant request-and-response visual using the library example. Keep the three roles visually unmistakable; do not add a feature checklist that competes with the central distinction.

## Companion reader page

Expand the DBMS responsibilities, the library example and the variability of guarantees. Explain briefly that databases can use different data models and physical storage arrangements. Link forward to DNAI-029 through DNAI-032 for modelling, relational and non-relational forms, and querying. Avoid repeating their central lessons.

**The image establishes the three-part mental model; the companion page explains the responsibilities and qualifications.**

## Review and approval

- Teaching text: Approved for evaluation pilot.
- Architecture and boundary review: Reviewed against DNAI-027 and DNAI-029 through DNAI-032; scope and hand-offs accepted.
- Visual brief: Approved for evaluation pilot; the application / DBMS / database distinction is made explicit.
- Part 3 series label: Confirmed in Project Bible — `WORKING WITH DATA • DNAI-028`.
- Image: v01 uploaded to `assets/` by the author; treated as author-approved artwork under the repository approval rule.
- Reader page: Created at `pages/028_databases-and-database-management-systems.md` and linked to the visual note.
- Author approval: Editorial approval recorded 27 December 2026.

## Image generation

**Image uploaded and author-approved.** The v01 artwork is embedded in the reader-facing page. Topic-level approval does not release book-wide production.

## Visual review — uploaded v01

- Visual QA: Pass. The series label and topic ID are correct; application, DBMS and organised database are visibly distinct; the library example and central takeaway match the approved teaching text.
- Both read and update operations are represented. For a future revision, an explicit connector from the **UPDATE / RECORD A LOAN** request to the DBMS could make the two request paths equally unmistakable. This is a minor clarity enhancement, not a blocker for the current author-approved image.
- No blocking accuracy, hierarchy, legibility or spelling issue observed.

---
topic_id: FND-28
title: "Databases and Database Management Systems"
page_status: published
visual_status: author-approved
image: ../assets/databases-and-database-management-systems-v01.png
blueprint: ../topics/FND-28-databases-and-database-management-systems.md
teaching_status: author-approved
visual_brief_status: author-approved
---

# FND-28 — Databases and Database Management Systems

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Databases and Database Management Systems — approved visual note](../assets/databases-and-database-management-systems-v01.png)

A **database** is an organised collection of data. A **database management system (DBMS)** is the software that defines, stores, retrieves, updates and manages that collection. The distinction matters: the data being managed is not the same thing as the software managing it.

## Three roles in a data request

An application expresses a task, such as finding a book or recording a loan. It sends a request through the DBMS. The DBMS interprets the request, applies the relevant structure and rules, accesses the organised database and returns a result.

In a library system, the database may contain information about books, members and loans. The library application asks the DBMS to find a book or record a loan; the DBMS manages the corresponding read or update.

## What a DBMS commonly provides

Depending on the system and its configuration, a DBMS may provide:

- **Structure:** definitions for how data is organised.
- **Queries:** ways to find and retrieve data.
- **Updates:** ways to add, change or remove data.
- **Coordination:** mechanisms for handling overlapping work from users or processes.
- **Protection and recovery:** controls and mechanisms that help protect data and recover from failures.

These capabilities and guarantees vary. A DBMS does not automatically make data accurate, complete or well-designed. It can enforce specified rules, but business meaning and correct application logic still need to be designed.

## Databases are not all the same

A database is not necessarily one file, one physical machine or one table. Its data may be stored across files, disks or machines while being presented as one managed collection. Databases can use relational or non-relational models; the word *database* does not imply SQL or tables.

Database systems also use files and other storage mechanisms underneath. Files and databases are therefore not mutually exclusive.

The next concepts build on this foundation: data modelling explains how to represent the information a system needs; relational and non-relational database topics explore different ways of organising it; SQL and queries explain how to request data.

[Read the approved teaching blueprint](../topics/FND-28-databases-and-database-management-systems.md).

---

[Part 3 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Previous concept: FND-27 — Files and Object Storage](../topics/FND-27-files-and-object-storage.md) | [Next concept: FND-29 — Data Modelling](../topics/FND-29-data-modelling.md)

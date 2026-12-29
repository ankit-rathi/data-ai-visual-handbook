---
part_id: 3
part_title: "Working with data"
page_type: part-overview
page_status: editorial-draft
concept_range: DNAI-027–DNAI-043
---

# Part 3 — Working with Data

*Data becomes useful in systems when it can be stored, understood, moved, processed and operated reliably.*

Part 2 introduced the computers, software and communication foundations that make digital work possible. Part 3 applies those foundations to data systems. It begins with the ways data is stored, then explains how databases organise it, how models describe it, how queries retrieve it, and how data moves through processing systems. It finishes with the analytical platforms, testing and operational practices that make those systems dependable.

The aim is not to learn a catalogue of technologies. It is to understand the jobs that data systems perform and how the pieces fit together.

## The journey

**1. Store and organise data (DNAI-027–31)**  
Start with files and object storage, then distinguish a database from the database management system that operates it. Learn why data modelling begins with the things and relationships in a domain, and how relational and non-relational databases organise data in different ways.

**2. Ask questions and prepare data (DNAI-032–35)**  
See how SQL expresses requests to work with relational data. Follow data as it enters a target system, is transformed for a purpose, and is handled through ETL or ELT patterns. Keep the responsibilities distinct: ingestion brings data in, transformation changes it, and ETL/ELT describes where that transformation occurs relative to loading.

**3. Process data and coordinate work (DNAI-036–38)**  
Compare batch processing with streaming and event-driven flows, including change data capture. Then connect tasks into data pipelines and understand orchestration as the coordination of their execution and dependencies.

**4. Build analytical data systems (DNAI-039–41)**  
Explore warehouses, data lakes and lakehouses as different analytical platform patterns. Understand how formats, partitioning and compression affect data layout and efficiency, and how distributed processing and query engines divide, coordinate and combine work.

**5. Test, deploy and operate (DNAI-042–43)**  
Finish by testing data systems against explicit expectations, then deploying and operating them as running services. Reliable operation requires more than a successful job: data correctness, system health, failures and controlled change all matter.

## Questions this Part answers

- Where can data be stored, and how do files, objects and databases differ?
- How do we describe a domain before choosing how to store its data?
- What do relational and non-relational databases organise differently?
- How does SQL express a request for data?
- How does data enter a system, and why might it need transformation?
- What distinguishes ETL from ELT?
- When is work processed in batches, and when does it arrive as a stream of events?
- How do pipelines connect tasks, and how does orchestration coordinate them?
- What are the different roles of warehouses, lakes, lakehouses, data formats and distributed query engines?
- How do we test, deploy and operate data systems with confidence?

## By the end

You should be able to trace a simple data journey from storage and modelling through querying, ingestion, transformation and processing to an analytical platform. You should be able to distinguish data storage from database management, modelling from implementation, ingestion from transformation, batch from streaming, and pipeline orchestration from the operation of a production system.

You should also recognise that no single storage or processing pattern is best for every situation. Choices depend on the data, access patterns, workload, constraints and operational needs.

## Where the journey goes next

Part 4 moves from building and operating data systems to organising data across an organisation. It examines architecture, domains and ownership, data products, Data Mesh and Data Fabric, self-service platforms, contracts, catalogues, lineage, quality, observability and governance.

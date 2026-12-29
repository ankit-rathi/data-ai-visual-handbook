---
part_id: 3
part_title: "Working with data"
page_type: part-recap
page_status: editorial-draft
concept_range: DNAI-027–DNAI-043
---

# Part 3 Recap — From Stored Data to Reliable Data Systems

The central lesson of this Part is that **a data system is a connected set of capabilities for storing, describing, accessing, moving, processing, testing and operating data**. Individual technologies matter because of the role they play in that wider system—not because a tool name is an architecture by itself.

## Reconstruct the mental model

- **Storage and management:** files and objects provide ways to store and address content. A database is an organised collection of data; a database management system is the software that manages it. The storage form and the management capabilities are related, but not the same.
- **Meaning before structure:** data modelling describes the important things in a domain, their properties, relationships and rules. A relational database represents data through relations commonly shown as tables, with keys and constraints. Non-relational database families use other models and access patterns; they are alternatives for particular needs, not one universal replacement.
- **Requests and movement:** SQL expresses requests to work with relational data. Ingestion brings data from sources into a target. Transformation changes data into a form suited to a defined use. ETL and ELT describe whether transformation happens before or after loading into the target.
- **Processing over time:** batch processing handles a bounded group of records together. Streaming systems process continuing event flows; change data capture identifies changes in a source system and can feed downstream event flows. These approaches have different timing and operational characteristics.
- **Pipelines and analytical platforms:** pipelines connect data tasks; orchestration coordinates their dependencies and execution. Warehouses, lakes and lakehouses are analytical platform patterns. Formats, partitioning and compression affect how data is represented and laid out; distributed processing and query engines determine how work is planned, executed and combined across resources.
- **Confidence and operation:** tests compare data and system behaviour with explicit expectations. Deployment releases a system into an environment; operations keep it useful and dependable over time. Monitoring a successful run is not proof that the data is correct.

## Distinctions worth keeping clear

| Do not confuse | Remember |
|---|---|
| File/object storage and database | Files and objects store and expose content; databases add managed organisation and data operations. |
| Database and DBMS | The database is the organised data; the DBMS is the software that manages it. |
| Data modelling and relational tables | Modelling describes a domain for a purpose; tables, keys and constraints are one way to represent that model. |
| Relational and non-relational databases | They use different data models and access patterns; neither is best for every workload. |
| Ingestion and transformation | Ingestion brings data into a target; transformation changes it for a defined use. |
| ETL and ELT | Both include extraction, transformation and loading; they differ in where transformation sits relative to loading. |
| Batch and streaming | Batch handles bounded groups; streaming handles continuing flows of events over time. |
| Events and change data capture | An event records something that happened; CDC captures changes made in a source data store. |
| Pipeline and orchestration | A pipeline connects tasks; orchestration coordinates when and how those tasks run. |
| Warehouse, lake and lakehouse | These are analytical platform patterns with different design assumptions and trade-offs, not just different names for storage. |
| Testing and monitoring | Tests check defined expectations; monitoring observes a running system. Both are needed. |
| Deployment and operations | Deployment releases a system; operations manage its ongoing behaviour, health and change. |

## What you should now be able to do

You should be able to sketch the main stages of a data system, explain the role of each stage and recognise where one responsibility ends and another begins. You should be able to reason about storage, modelling, querying, movement, processing and analytical-platform choices without treating a particular product or cloud service as the definition of the concept.

## Limits to remember

These are system-level mental models, not universal implementation recipes. A file system and object store expose different interfaces; database capabilities vary; relational and non-relational systems can coexist; batch and streaming can be combined; and a lakehouse is not automatically well-governed or performant. A pipeline that completes successfully can still produce incorrect, incomplete or stale data. Dependability requires explicit expectations, testing, operational observation and response.

## The next step

Part 4 widens the lens from individual data systems to the organisation around them. It asks how data responsibilities are distributed across domains and teams, how data products and platforms are governed, and how quality, lineage, catalogues and observability support reliable use at scale.

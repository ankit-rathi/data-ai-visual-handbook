# DNAI-050 — Data Contracts and Interoperability

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-050 — Data Contracts and Interoperability
- **Part / position:** Part 4; seventh concept.
- **Slug:** data-contracts-and-interoperability
- **Required visual header label:** Pending Part 4 series-label confirmation.
- **Prerequisites:** DNAI-012 Schemas, Semantics and Vocabularies; DNAI-022 APIs and Interfaces; DNAI-030 Relational Data, Tables, Keys and Constraints; DNAI-046 Data Products.
- **Previous and next concepts:** DNAI-049 → DNAI-050 → DNAI-051 Data Catalogues and Business Glossaries.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Data exchanged between independently changing producers and consumers needs explicit expectations. Contracts and interoperability explain how systems can exchange data without silently breaking one another.
- **One-sentence central idea:** A data contract makes the expectations between a data producer and its consumers explicit, while interoperability is the ability of different systems and organisations to exchange and use data meaningfully.
- **Beginner-friendly explanation / canonical definition:** A data contract is an agreement about a data interface and the conditions under which it is provided and used. It may specify structure and field definitions, types, meaning, keys, allowed values, quality expectations, delivery or freshness, compatibility, ownership, access and change notification. A contract gives producers and consumers a shared basis for building, validating and evolving their systems. Interoperability is broader: systems are interoperable when they can exchange data and interpret and use it as intended. Technical connectivity alone is not enough; compatible structure, semantics, identifiers, policies and operational expectations may also matter.
- **Why it matters:** Without explicit contracts, a producer can rename a field, change its meaning or alter delivery behaviour and unintentionally break downstream consumers. Shared expectations make changes safer and expose incompatibilities earlier.
- **One useful example:** A payments data product promises a payment identifier, amount and currency with defined meanings and types, an agreed update schedule, quality checks and advance notice for breaking changes. A consumer can validate incoming data against those expectations and plan changes.
- **Essential limits or common confusion:** A schema is often part of a contract but is not necessarily the whole contract. A contract does not guarantee the producer always meets it; monitoring and accountability still matter. A technically valid payload may be semantically wrong. Contracts should be proportionate and versioned, not become exhaustive documents nobody maintains.
- **What the reader should remember:** Contracts make producer-consumer expectations explicit; interoperability means exchanged data remains understandable and usable.

### Conceptual completeness check
- Understand: distinguish a data contract from a schema and explain interoperability.
- Connect: link producer, consumer, product, interface and shared meaning.
- See it work: show how a field or freshness change can affect a consumer.
- Why it matters: explain compatibility, trust and safer evolution.
- Know its limits: recognise that written contracts need validation, communication and governance.

## 3. Boundaries and coherence
- **This page teaches:** Producer-consumer agreement; structural, semantic and operational expectations; compatibility and versioning; breaking and non-breaking changes; technical versus semantic interoperability.
- **It does not teach:** API implementation; detailed schema-language syntax; full data-quality methodology; catalogue or glossary implementation; legal contract law.
- **Earlier ideas it relies on:** Schemas and semantics, APIs and data products.
- **Later ideas it prepares for:** Catalogues, lineage, quality, observability and stewardship.
- **Related topics and distinction:** DNAI-022 explains how software capabilities are exposed and invoked; DNAI-050 explains expectations about data exchanged through an interface. A data contract may be used with an API but is not the API itself. DNAI-053 validates data against expectations; DNAI-054 helps detect operational changes; DNAI-051 makes products and terms easier to discover.
- **Sequence hand-off:** Once expectations are explicit, readers can explore how people discover data assets and understand shared business terms.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** A producer and consumer rely on an explicit agreement so a data change is understood and managed rather than silently breaking use.
- **Main visual or example:** Producer sends a payments record through a contract boundary to a consumer; show a small set of agreed fields/meaning and a controlled change notice.
- **Natural reading path:** Producer → contract (structure + meaning + service expectations + change rules) → consumer; compatible change versus breaking change.
- **Essential labels:** PRODUCER; DATA CONTRACT; STRUCTURE; MEANING; SERVICE EXPECTATIONS; CHANGE NOTICE; CONSUMER.
- **Takeaway:** A data contract makes expectations clear so data can be shared and changed safely.
- **What must be shown:** Agreement spans more than field names and types; consumer compatibility matters.
- **What must not be implied:** Schema equals contract; contract guarantees perfect data; every change is breaking; technical connection alone ensures interoperability.
- **What to omit:** Formal schema syntax, legal prose, exhaustive contract fields and API code.
- **Density intention:** One producer-consumer exchange and a concise contract boundary; make the agreement visually concrete without a long checklist.

## 5. Companion reader page
Explain contract components, semantic and technical interoperability, versioning, compatibility, consumer-driven expectations, validation and change communication. Include a simple breaking-change example and explain why contracts need operational enforcement. Link DNAI-012, DNAI-022, DNAI-046, DNAI-051, DNAI-053 and DNAI-054.

## 6. Review and approval
- Teaching text: Draft
- Architecture and boundary review: Reviewed — Pass 4 product and contract boundaries included
- Visual brief: Draft
- Image: Not generated
- Reader page: Not created
- Author review date: Pending

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

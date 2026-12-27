---
topic_id: FND-03
title: "Entities, Attributes and Relationships"
page_status: published
visual_status: author-approved
image: ../assets/entities-attributes-and-relationships-v02.png
blueprint: ../topics/FND-03-entities-attributes-and-relationships.md
---

# FND-03 — Entities, Attributes and Relationships

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Entities, Attributes and Relationships — approved visual note](../assets/entities-attributes-and-relationships-v02.png)

When we describe a situation, three questions help us organise what we know: **What things are we talking about? What characteristics describe them? How are they connected?**

## Three building blocks

- **Entity:** a distinct thing or concept we want to describe.
- **Attribute:** a characteristic or property of an entity.
- **Relationship:** a connection or association between entities.

Consider a small library. A reader, a book and a library are entities. A reader has a name; a book has a title; a library has a location. A reader borrows a book, and a book belongs to a library. The attributes describe individual entities; the relationships connect them.

These roles depend on the question and level of detail. An entity need not be a physical object: an organisation or an abstract concept can also be treated as an entity when it matters to the description. An attribute does not necessarily identify an entity uniquely, and relationships are not always permanent or one-to-one.

## Why it matters

Before information can be organised consistently, we need to be clear about the things being described, the properties that matter and the connections between them. This way of thinking will later support data modelling and database design, without being the same thing as either.

**Remember:** Entities are the things; attributes describe them; relationships connect them.

[Read the topic blueprint](../topics/FND-03-entities-attributes-and-relationships.md).

---

[← Previous: FND-02 — Observation and Measurement](./002_observation-and-measurement.md) | [Next: FND-04 — Data](./004_data.md)

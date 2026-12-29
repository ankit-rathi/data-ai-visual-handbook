---
topic_id: DNAI-012
title: "Schemas, Semantics and Vocabularies"
page_status: published
visual_status: author-approved
image: ../assets/schemas-semantics-and-vocabularies-v01.png
blueprint: ../topics/DNAI-012-schemas-semantics-and-vocabularies.md
---

# DNAI-012 — Schemas, Semantics and Vocabularies

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Schemas, Semantics and Vocabularies — approved visual note](../assets/schemas-semantics-and-vocabularies-v01.png)

When two teams exchange information, they need more than a file that looks familiar. They need to agree on the **expected structure** of the data, what its elements **mean**, and which **terms** they use to describe those meanings. Three related ideas help make that agreement clearer.

## Three different questions

- A **schema** describes the expected structure of data. It may define fields, relationships between elements, required values and permitted value types. It answers: *What shape should this record have?*
- **Semantics** concerns the meaning of the data and the concepts it represents. It answers: *What does each element actually mean?*
- A **vocabulary** is a shared set of terms and their agreed meanings within a subject area or community. It answers: *Which words and labels are we using, and what do we mean by them?*

These ideas work together, but they are not interchangeable. A schema can help a system recognise a record's structure without guaranteeing that the record's meaning is understood correctly. A shared vocabulary can make labels more consistent without defining every field or relationship in the data.

## Two garden teams, one plant-care record

Imagine two teams exchanging information about plants.

Team A records `plant_name`, `height_cm` and `condition`. Team B records `species`, `height` and `health_status`.

Their field names differ, but some may refer to the same intended concepts. Before combining the records, the teams need to ask:

1. **Schema:** Which fields are expected? Is height required? What shape should each record follow?
2. **Semantics:** Does “height” mean the distance from soil level to the plant's highest point? Does “condition” describe health, watering status or maintenance state?
3. **Vocabulary:** Have both teams agreed what labels such as **Healthy**, **Needs water** and **Damaged** mean?

The word “condition” is not self-explanatory. One team might use it for overall plant health; another might use it for watering needs. A clear definition helps expose that difference. Mapping different field names can also help, but the teams must check that the concepts really match rather than assuming that similar-looking records are equivalent.

## Why the distinction matters

People and systems often exchange data even though they were designed separately. An explicit schema helps data arrive in an expected shape. Clear semantics and shared vocabulary help people interpret its fields and values consistently.

None of these agreements guarantees that the data is true, complete or high quality. They make structure and meaning clearer; the data itself still needs appropriate validation and scrutiny.

**Remember:** Schemas describe expected structure, semantics concerns meaning, and vocabularies help people use shared terms consistently.

---

[← Previous: DNAI-011 — Metadata](./011_metadata.md) | [Next concept: DNAI-013 — Bits, Bytes and Binary](../KNOWLEDGE_ARCHITECTURE.md)

[Part 1 overview](../parts/part-01-overview.md) | [Part 1 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

Next concept: DNAI-013 — Bits, Bytes and Binary (reader page not yet published)

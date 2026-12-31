---
topic_id: DNAI-008
title: "Data Types, Values and Units"
page_status: published
visual_status: author-approved
image: ../assets/data-types-values-and-units-v03.png
blueprint: ../topics/DNAI-008-data-types-values-and-units.md
---

# Data Types, Values and Units

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Data Types, Values and Units — approved visual note](../assets/data-types-values-and-units-v03.png)

A type, a value and a unit answer different questions. A **data type** tells us what kind of value we are dealing with. A **value** is the particular content. A **unit** expresses a measured quantity.

## One measurement, three roles

Consider a plant that is 24 centimetres tall:

- **Type — Number:** what kind of value is this?
- **Value — 24:** which particular value?
- **Unit — cm:** in what agreed quantity is the measurement expressed?

The same length can be written as **24 cm** or **0.24 m**. The unit changes, but the represented length does not.

Not every value has a physical unit. A plant name such as “Maple” is text; “true” may represent a Boolean value; a date identifies a calendar day. These values are not measured in centimetres or kilograms.

The visible characters can also be misleading: numeric **24** and text **“24”** may look alike but represent different kinds of value. Different technologies may classify values in different ways, so these examples are common teaching categories rather than a universal type system.

## Why it matters

A value can be misread if we do not know what kind of thing it represents. A measured quantity can be misinterpreted if its unit is missing or confused. Equal-looking numbers are not necessarily comparable quantities.

**Remember:** Type tells us what kind; value tells us which one; unit tells us how a measured quantity is expressed.





---

[← Previous: knowledge](./007_knowledge.md) | [↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Part 1 contents](../README.md#part-1-reading-sequence) | [Next: representation formats and encoding →](./009_representation-formats-and-encoding.md)

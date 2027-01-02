---
topic_id: DNAI-008
title: "Data Types, Values and Units"
page_status: published
visual_status: author-approved
image: ../assets/data-types-values-and-units-v03.png
blueprint: ../topics/DNAI-008-data-types-values-and-units.md
narration_status: author-approved
---

# Data Types, Values and Units

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Data Types, Values and Units — approved visual note](../assets/data-types-values-and-units-v03.png)

Consider a plant that is **24 centimetres tall**. The measurement contains three parts that answer different questions.

- **Type — Number:** What kind of value is it?
- **Value — 24:** Which particular value was recorded?
- **Unit — centimetres (cm):** In what unit is the measured length expressed?

The type tells us what kind of value we are dealing with. The value is the particular content. The unit gives a shared reference for expressing a measured quantity. A unit is important because a number alone may not tell us what has been measured.

For example, **24 cm** and **0.24 m** express the same length in different units. But **24 cm** and **24 m** do not describe the same length. Changing the unit changes how the quantity is expressed, not the length itself.

Not every value is a physical measurement. “Maple” is text, and “true” is a Boolean value. A date identifies a calendar day. A number may also be a count, score or identifier rather than a measured quantity. These values do not need units such as centimetres or kilograms.

Values can look alike but still be different kinds of thing. Numeric **24** and text **“24”** may appear identical on a page, but one is a number and the other is text. Different technologies may classify values in different ways, so these examples are common categories, not a universal type system.

**Remember:** Type tells us what kind; value tells us which one; unit tells us how a measured quantity is expressed.

**Optional transition:** Next, we look at how values and other content are represented and expressed.


---

[← Previous: knowledge](./007_knowledge.md) | [↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Part 1 contents](../README.md#part-1-reading-sequence) | [Next: representation formats and encoding →](./009_representation-formats-and-encoding.md)

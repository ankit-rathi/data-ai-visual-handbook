---
topic_id: DNAI-010
title: "Structured, Semi-Structured and Unstructured Data"
page_status: published
visual_status: author-approved
image: ../assets/structured-semi-structured-and-unstructured-data-v02.png
blueprint: ../topics/DNAI-010-structured-semi-structured-and-unstructured-data.md
---

# Structured, Semi-Structured and Unstructured Data

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Structured, Semi-Structured and Unstructured Data — approved visual note](../assets/structured-semi-structured-and-unstructured-data-v02.png)

Data can describe the same subject while being organised in different ways. The useful distinction between structured, semi-structured and unstructured data is how explicitly its organisation is defined—not whether it is meaningful, useful or good quality.

## One plant, three forms

Imagine recording information about a Maple plant:

- **Structured:** a table with consistent fields: Plant = Maple, Height = 24, Unit = cm, Condition = Healthy. Each value has an expected place.
- **Semi-structured:** a labelled record such as `{"plant":"Maple","height":24,"unit":"cm","condition":"Healthy"}`. Keys identify the values, but records need not all follow one rigid table.
- **Unstructured:** a free-form note: “The young maple near the path is about 24 centimetres tall and looks healthy.”

The examples describe broadly comparable information, but organise it differently. The JSON-like record is an illustration, not a lesson in JSON syntax.

## What the categories tell us

**Structured data** follows a clearly defined organisation, often with consistent fields, records or rows and columns. This can make individual values and relationships predictable and easier to query consistently.

**Semi-structured data** includes organisational cues such as labels, keys, tags or markers. Those cues help identify parts and relationships, even when records vary.

**Unstructured data** does not follow a predefined model of fields and records. It can still have rich internal structure and meaning. A photograph, audio recording or free-form paragraph may be analysed by people or software; it simply is not organised into one consistent set of predefined fields in the same way.

These are broad, useful categories rather than rigid boxes. A real dataset or system can combine characteristics of more than one.

## Why it matters

The way information is organised affects how easily people and software can find, combine, validate and analyse it. Structured data may be straightforward to query by known fields; semi-structured data provides clues that need to be interpreted; unstructured content may require additional processing to extract particular details.

None of the categories guarantees accuracy, completeness or quality. A perfectly structured table can contain incorrect values, while an unstructured photograph can be valuable evidence.

DNAI-009 explains representation and format; DNAI-011 introduces metadata that describes a data item or resource.

**Remember:** Different organisation; the same subject can still be described.




---

[← Previous: representation formats and encoding](./009_representation-formats-and-encoding.md) | [↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Part 1 contents](../README.md#part-1-reading-sequence) | [Next: metadata →](./011_metadata.md)

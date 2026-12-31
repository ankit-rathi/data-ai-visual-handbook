---
topic_id: DNAI-009
title: "Representation, Formats and Encoding"
page_status: published
visual_status: author-approved
image: ../assets/representation-formats-and-encoding-v02.png
blueprint: ../topics/DNAI-009-representation-formats-and-encoding.md
---

# Representation, Formats and Encoding

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Representation, Formats and Encoding — approved visual note](../assets/representation-formats-and-encoding-v02.png)

The same information can often be expressed in more than one way. The content we mean, the representation we use, the format that organises it and the encoding rules that map it into a form are related—but they are not the same thing.

## One date, different representations

Suppose a gardener records a check on **26 December 2026**. The date can be written as **26 Dec 2026** or **2026-12-26**. Both can refer to the same calendar date, but they use different written conventions. The second follows the year-month-day form used by ISO 8601 for calendar dates.

A representation is useful only when its conventions are understood. A string such as **03/04/2026** may mean 3 April or March 4, depending on the date convention. The characters alone do not resolve the ambiguity.

## Three connected ideas

- **Representation** is the form used to express or depict something: words, numbers, symbols, marks or other forms.
- **Format** is the arrangement and conventions that govern how the represented content is organised.
- **Encoding** is a set of rules that maps information or symbols into a particular representation so it can be expressed and interpreted consistently.

These terms overlap in some technical contexts, and their precise use can vary. For this beginner-level distinction, ask: *How is it expressed?* (representation), *what conventions organise it?* (format), and *what mapping rules are used?* (encoding).

A format or encoding does not make the represented content identical to the thing itself. Nor does a file extension alone prove that a file follows a particular format.

## Why it matters

People and systems exchange data using representations and conventions. If the sender and receiver assume different formats, the same content can be misread, rejected or interpreted incorrectly. Shared conventions make exchange more reliable.

This page introduces the idea without teaching the mechanics of digital encoding. DNAI-013 explains how computers use bits and bytes; DNAI-010 examines how data is organised as structured, semi-structured or unstructured.

**Remember:** The same content can be represented in different ways; shared conventions help us interpret it correctly.




---

[← Previous: data types values and units](./008_data-types-values-and-units.md) | [↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Part 1 contents](../README.md#part-1-reading-sequence) | [Next: structured semi structured and unstructured data →](./010_structured-semi-structured-and-unstructured-data.md)

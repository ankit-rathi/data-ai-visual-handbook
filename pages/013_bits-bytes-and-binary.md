---
topic_id: DNAI-013
title: "Bits, Bytes and Binary"
page_status: editorial-draft
visual_status: author-approved
image: ../assets/bits-bytes-and-binary-v01.png
blueprint: ../topics/DNAI-013-bits-bytes-and-binary.md
---

# DNAI-013 — Bits, Bytes and Binary

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

<small>Editorial draft — the visual note is author-approved; companion-text approval is pending.</small>

![Bits, Bytes and Binary — author-approved visual note](../assets/bits-bytes-and-binary-v01.png)

A computer works with information represented as patterns of two possible symbols: **0** and **1**. These symbols are the foundation of **binary representation**. The idea is easier to understand when we separate three related terms: bit, byte and binary.

## Bit, byte and binary

- A **bit** is one binary digit. It has one of two possible values, conventionally written as 0 or 1.
- **Binary** is a base-2 number system. Each position represents a power of two, just as each decimal position represents a power of ten.
- A **byte** is a group of eight bits. It is a widely used unit for describing the size of digital data.

For example, the binary number `101₂` represents five in decimal:

`1 × 4 + 0 × 2 + 1 × 1 = 5`

The eight-bit pattern `01000001` represents the letter **A** under ASCII-compatible character encoding. It does not mean that every byte always represents one character; the meaning depends on the representation and encoding rules being used.

## From a photograph to bits

Imagine looking at a digital photograph of a Maple plant. You see a recognisable image, but a computer represents and processes the digital image through a very large pattern of bits.

A small strip of 0s and 1s can be shown as a conceptual magnification of that representation. It is only an illustrative fragment, not the complete encoding of the photograph.

The same bit-based foundation is used for text, images, sound and other digital content. Each kind of content has its own structure and interpretation rules. A sequence of bits has no meaning by itself: the system must know how to interpret the pattern.

A bit is a useful abstract model. Physical computers implement distinguishable states in hardware; they do not need to contain literal switches labelled “0” and “1”.

## What this helps us understand

Bits and bytes give us a basic way to describe digital representation and data size. They help make later ideas—such as memory, storage, files and data processing—less mysterious. The details of where data is held belong to the later discussion of memory and storage.

**Remember:** A bit is one binary digit, eight bits form a byte, and digital content is represented by patterns of bits interpreted using appropriate rules.

---

[← Previous: DNAI-012 — Schemas, Semantics and Vocabularies](./012_schemas-semantics-and-vocabularies.md) | [Next concept: DNAI-014 — Computer Hardware](../KNOWLEDGE_ARCHITECTURE.md)

[Part 2 overview](../parts/part-02-overview.md) | [Part 2 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

Next concept: DNAI-014 — Computer Hardware (reader page available)

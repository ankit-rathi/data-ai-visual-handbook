# DNAI-009 — Representation, Formats and Encoding

**Part:** 1 — Understanding the world and data  
**Position:** Concept 9  
**Selected image:** [`representation-formats-and-encoding-v02.png`](../assets/representation-formats-and-encoding-v02.png)  
**Status:** Teaching text and visual brief author-approved. The manually uploaded v02 visual is author-approved and selected for the published reader page; v01 remains preserved as an earlier approved version.

## Purpose

Explain how something we want to describe can be represented as data, and how conventions and formats organise that representation so it can be stored, shared and interpreted by people or computers.

This page follows Data Types, Values and Units. The reader already knows that a value has a kind and that a measured value may have a unit. Now introduce the next distinction: **the thing or value being represented is not the same as the particular representation used to express it**.

Keep the lesson conceptual. The detailed workings of bits, bytes, binary and computer storage belong to Part 2.

## Core teaching

- **Representation:** a way of expressing or depicting something using symbols, marks, words, numbers or other forms.
- **Format:** an agreed or defined arrangement and set of conventions for how represented content is organised and expressed.
- **Encoding:** a set of rules that maps information or symbols into a particular representation. In computing, encoding rules allow systems to represent and interpret characters or other data consistently.
- The same underlying value or content can have more than one valid representation.
- A format makes expectations about arrangement explicit. For example, a date may be written as `26 Dec 2026` or `2026-12-26`; both can refer to the same calendar date, but they follow different conventions.
- A representation is useful only when its conventions are understood by the people or systems interpreting it. Matching conventions matter when data is exchanged.

Keep the three terms distinct:
- **Representation:** how something is expressed.
- **Format:** the conventions governing the arrangement.
- **Encoding:** the rules mapping symbols or information into a representational form.

These ideas overlap in real systems, and the terms can be used differently across technical fields. Present these as practical beginner-level distinctions, not universal formal definitions.

## Simple running example

Use a familiar date on a gardener's plant-care note:

- The intended calendar date: **26 December 2026**.
- Two written representations: **26 Dec 2026** and **2026-12-26**.
- The second follows the year-month-day order used by the ISO 8601 date representation for calendar dates.
- A reader or system needs to know which convention is being used; otherwise a string such as **03/04/2026** may be ambiguous across day-month-year and month-day-year conventions.

Use the date example to teach representation and format, not to teach time zones, timestamps or date parsing.

A small secondary visual may show the word **Maple** written in ordinary text and represented as a sequence of character codes. Do not show binary digits or explain character encoding mechanics here; those belong to the later Bits, Bytes and Binary topic.

## Why it matters

Data is not the thing itself. It is expressed in some form. When people or systems use different conventions, the same content can be misunderstood, misread or rejected. Clear formats and compatible encoding rules help information travel reliably between tools and people.

## Important boundaries

This page teaches the conceptual relationship between representation, format and encoding.

Do not:
- Teach bits, bytes, binary arithmetic, hexadecimal or physical computer storage.
- Explain ASCII, Unicode code points, UTF-8 byte sequences or character encoding tables in detail.
- Teach JSON, XML, CSV, Parquet or other file formats as a catalogue; examples may be mentioned only if essential, but the main example should remain human-readable.
- Teach serialisation, compression, network protocols or file extensions.
- Re-teach data types, values and units from DNAI-008.
- Teach structured, semi-structured and unstructured data; that is DNAI-010.

Do not imply:
- A representation is the underlying reality or value itself.
- A file extension alone guarantees that content follows a particular format.
- Different representations always preserve every detail or have identical precision.
- A format and an encoding are synonyms.
- There is only one universally correct representation for every purpose.

## Suggested page structure

Use one coherent hand-drawn plant-care note as the anchor:

1. Show a small calendar or diary entry identifying the intended date: **26 December 2026**.
2. Show two ways to write it: **26 Dec 2026** and **2026-12-26**.
3. Label the central distinction:
   - **What is meant:** the calendar date.
   - **Representation:** the written form.
   - **Format:** the convention/order used.
4. Add a small caution bubble around **03/04/2026** to show that a representation can be ambiguous when its format is unknown.
5. Add a compact three-part definition strip for Representation, Format and Encoding.
6. Optionally include a tiny teaser that computers also use encoding rules, with a note: **How computers represent data comes next.** Do not draw binary or explain its mechanics.

The page should read as one visual explanation, not three unrelated dictionary entries. Keep the main contrast large and legible.

## Suggested wording

- **Representation:** A way of expressing something.
- **Format:** The conventions for arranging and expressing it.
- **Encoding:** Rules that map information or symbols into a representation.

Central takeaway:

**The same content can be represented in different ways; shared conventions help us interpret it correctly.**

## What the reader should remember

A value or piece of content is not identical to the form in which it is expressed. Representations use conventions; formats organise them, and encoding rules map information or symbols into a form that can be interpreted consistently.

## Review gates before image generation

- [ ] The underlying date is distinguished from its written representation.
- [ ] Representation, format and encoding are explained without treating them as synonyms.
- [ ] The two date examples refer to the same date.
- [ ] The ambiguous numeric date is clearly presented as a convention problem, not as an invalid date.
- [ ] The page does not drift into binary, character-set mechanics or file-format catalogues.
- [ ] The page does not repeat DNAI-008's lesson on types, values and units.
- [ ] The page prepares for DNAI-010 without teaching its classification.
- [ ] Any mention of ISO 8601 is accurate and not overemphasised.
- [ ] The page is understandable to a complete beginner.
- [ ] Wording is concise, accurate and readable.
- [ ] Author has approved the text and visual plan.

## Image and publication status

The author-uploaded `assets/representation-formats-and-encoding-v02.png` is the latest author-approved production image and is selected for the published reader page. Preserve v01 unchanged as an earlier approved version; any future revision must use the next version number and retain all earlier versions.

- **Selected image:** [`representation-formats-and-encoding-v02.png`](../assets/representation-formats-and-encoding-v02.png)
- **Series label:** `FOUNDATIONS • DNAI-009`
- **Reader page:** `pages/009_representation-formats-and-encoding.md`
- **Status:** Published with author-approved artwork.

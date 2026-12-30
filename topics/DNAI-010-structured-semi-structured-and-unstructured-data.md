# DNAI-010 — Structured, Semi-Structured and Unstructured Data

**Part:** 1 — Understanding the world and data  
**Position:** Concept 10  
**Selected image:** [`structured-semi-structured-and-unstructured-data-v02.png`](../assets/structured-semi-structured-and-unstructured-data-v02.png)  
**Status:** Teaching text and visual brief author-approved. The manually uploaded v02 visual is author-approved and selected for the published reader page; v01 remains preserved as an earlier approved version.

## Purpose

Help the reader recognise three broad ways data may be organised: structured, semi-structured and unstructured. Show how much of the organisation is defined in advance and how easily a person or system can identify individual pieces and their relationships.

This page follows Representation, Formats and Encoding. The reader should understand that data can be represented in different forms; now show how the organisation within those forms can differ.

These are useful broad categories, not rigid boxes. Real-world data can combine characteristics of more than one.

## Core teaching

- **Structured data:** data organised according to a clearly defined structure, often with consistent fields, records or rows and columns. The organisation makes individual values and their relationships relatively predictable.
- **Semi-structured data:** data that does not follow one rigid tabular structure throughout, but includes markers, labels, keys, tags or other organisational cues that help identify parts and relationships.
- **Unstructured data:** data whose content does not follow a predefined data model of fields and records. It may still have internal organisation and meaningful content; it is simply not organised into a consistent, predefined structure in the same way.

The key distinction is the degree and form of predefined organisation—not whether the data is useful, meaningful or understandable.

Common examples:
- **Structured:** a consistent table of plant records, with columns such as Plant, Height and Condition.
- **Semi-structured:** a labelled record in which keys identify values, such as a simple JSON-like plant description.
- **Unstructured:** a free-form garden diary paragraph or a photograph of a plant.

Explain that:
- Structured data is often easier to query consistently because its fields are explicit.
- Semi-structured data carries clues about its own organisation, but records may vary.
- Unstructured data may need interpretation or processing to extract particular details.
- These categories describe organisation, not quality or importance.

## Simple running example

Use the same plant-care information shown in three forms:

1. **Structured table:**  
   Plant = Maple | Height = 24 cm | Condition = Healthy
2. **Semi-structured labelled record:**  
   `{"plant":"Maple","height":24,"unit":"cm","condition":"Healthy"}`
3. **Unstructured note:**  
   “The young maple near the path is about 24 centimetres tall and looks healthy.”

The JSON-like example is illustrative only. Keep the measured height numeric and its unit separate, consistent with DNAI-008. Do not turn the page into a lesson on JSON syntax or data formats.

The same basic subject is described in each example, but the information is organised differently. Do not imply that every unstructured paragraph is impossible to analyse or that every JSON document is automatically well-designed.

## Why it matters

The way data is organised affects how people and software can find, combine, validate and analyse it. Recognising the form helps us choose suitable ways to work with it, while avoiding the mistaken assumption that all data arrives as neat rows and columns.

## Important boundaries

This page teaches the three broad organisation categories only.

Do not:
- Teach detailed file formats such as CSV, JSON, XML, Avro or Parquet.
- Explain binary encoding, serialisation or compression.
- Teach databases, relational modelling, schemas or data contracts in depth.
- Teach metadata as a separate concept; that is DNAI-011.
- Teach data modelling or query languages.
- Present the three categories as mutually exclusive in every real-world system.
- Suggest that unstructured data has no organisation at all, or that semi-structured data has no structure.
- Suggest that structured data is always accurate, complete or high quality.

Clarify the distinction:
- **DNAI-009:** how content is represented and what conventions are used.
- **DNAI-010:** how the content is organised and how explicit that organisation is.

## Suggested page structure

Build one large comparison around a shared subject: the Maple plant.

1. Draw a consistent plant-care record as a three-way transformation.
2. **Structured:** a neat hand-drawn table with fixed columns and one row.
3. **Semi-structured:** a flexible labelled note with visible keys or tags pointing to values.
4. **Unstructured:** a handwritten diary sentence or plant photograph with a short caption.
5. Use a simple visual scale or continuum to indicate how explicit/predefined the organisation is. Do not imply that every dataset sits cleanly at one extreme.
6. Add a bottom takeaway: **Different organisation; same subject.**

Keep the examples short enough to read at a glance. If using JSON-like syntax, spell it correctly and make clear it is an example, not a definition of semi-structured data.

## Suggested wording

- **Structured:** Organised using a clearly defined structure.
- **Semi-structured:** Organised with labels or markers, but not one rigid structure throughout.
- **Unstructured:** Content without a predefined structure of fields and records.

Central takeaway:

**Data can describe the same subject while being organised in very different ways.**

## What the reader should remember

Structured, semi-structured and unstructured data differ mainly in how explicitly their organisation is defined. The categories are helpful guides, not judgements about usefulness or quality.

## Review gates before image generation

- [ ] All three categories are distinguished by organisation, not by usefulness or quality.
- [ ] The three examples describe the same plant and broadly comparable facts.
- [ ] Semi-structured data is shown as having organisational cues.
- [ ] Unstructured data is not described as meaningless or wholly organisation-free.
- [ ] The examples do not become a tutorial on JSON or file formats.
- [ ] The distinction from DNAI-009 representation/formats is clear.
- [ ] Metadata and schemas are not taught prematurely.
- [ ] The page acknowledges that real data can mix characteristics.
- [ ] The page is understandable to a complete beginner.
- [ ] Wording and any example syntax are accurate and readable.
- [ ] Author has approved the text and visual plan.

## Image and publication status

The author-uploaded `assets/structured-semi-structured-and-unstructured-data-v02.png` is the latest author-approved production image and is selected for the published reader page. Preserve v01 unchanged as an earlier approved version; any future revision must use the next version number and retain all earlier versions.

- **Selected image:** [`structured-semi-structured-and-unstructured-data-v02.png`](../assets/structured-semi-structured-and-unstructured-data-v02.png)
- **Series label:** `FOUNDATIONS • DNAI-010`
- **Reader page:** `pages/010_structured-semi-structured-and-unstructured-data.md`
- **Status:** Published with author-approved artwork.

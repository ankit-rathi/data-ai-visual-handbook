# FND-08 — Data Types, Values and Units

**Part:** 1 — Understanding the world and data  
**Position:** Concept 8  
**Planned image:** assets/pages/data-types-values-and-units-v01.png  
**Status:** Visual note author-approved by manual upload to `assets/pages/data-types-values-and-units-v01.png`.

## Purpose

Give the reader a practical understanding of three connected ideas used to describe data: its type, its particular value and (when measuring a quantity) its unit.

This page formalises ideas the reader has already encountered in simple examples, such as a plant height of 24 cm. It should prepare the reader for later topics on representation, formats, encoding and schemas without teaching those topics now.

## Core teaching

- **Data type:** a category that tells us what kind of value we are dealing with and what operations or interpretations are appropriate.
- **Value:** the particular content or result for one instance of something.
- **Unit:** an agreed quantity used to express a measurement, such as centimetres, metres, kilograms or degrees Celsius.
- Types help distinguish values that may look similar but behave differently. For example, the number **24** is not the same kind of value as the text **"24"**.
- Units make measured quantities interpretable and comparable. **24 cm** and **0.24 m** express the same length; **24 cm** and **24 m** do not.
- Not every value has a physical unit. A person's name, a true/false answer or a calendar date is not normally expressed in centimetres or kilograms.

Introduce familiar broad types only:
- **Number:** 24
- **Text:** "Maple"
- **Boolean:** true / false
- **Date or time:** 26 December 2026
- **Category:** Completed

These are teaching examples, not a universal or exhaustive type system. Different technologies may classify values differently.

## Simple running example

Use a plant label or gardener's notebook:

| What is described | Type / kind | Example value | Unit |
|---|---|---|---|
| Plant name | Text | Maple | — |
| Height | Number | 24 | cm |
| Watered today? | Boolean | true | — |
| Last watered | Date | 26 Dec 2026 | — |
| Condition | Category | Healthy | — |

Keep the distinction between a type, a value and a unit visually obvious:
- **Type:** what kind of value can this be?
- **Value:** what is the particular value here?
- **Unit:** in what agreed quantity is this measurement expressed?

The date is illustrative; the reader should not infer that all dates have one universal storage or display format.

## Why it matters

A value can be misread if we do not know what kind of thing it represents. A measurement can be misinterpreted if its unit is missing or confused. Understanding types, values and units helps us describe quantities consistently and avoid comparing unlike things.

## Important boundaries

This page teaches Data Types, Values and Units only.

Do not:
- Teach file formats, binary encoding, character sets, serialisation or storage representation.
- Teach schemas, database columns, validation rules or programming-language type systems in depth.
- Teach statistical measurement scales or dimensional analysis.
- Present the example types as an exhaustive or universal taxonomy.
- Suggest that every number has a unit or every value must be numeric.
- Treat a category label such as "Healthy" as a physical measurement.

Do not imply:
- Type and value are interchangeable.
- A unit is a data type.
- A number without a unit is always invalid; it may be a count, score, identifier or unitless value depending on context.
- Equal numbers necessarily represent comparable quantities.
- Changing units changes the underlying physical quantity.

## Suggested page structure

Use one large, hand-drawn gardener's notebook:
1. Show a plant with a label and a few observations.
2. Enlarge the height entry **24 cm** and visually separate **Number (type)**, **24 (value)** and **cm (unit)**.
3. Add a compact strip of non-measurement examples: text, Boolean, date and category.
4. Show the equivalent length **24 cm = 0.24 m** to demonstrate that a unit can change while the length remains the same.
5. Add a small warning: **A number alone may not tell the whole story.**

Keep the table small or convert it into labelled handwritten callouts. Do not turn the page into a catalogue of programming types.

## Suggested wording

- **Data type:** What kind of value is this?
- **Value:** What is the particular value?
- **Unit:** What agreed quantity expresses this measurement?

Central takeaway:

**Type tells us what kind; value tells us which one; unit tells us how a measured quantity is expressed.**

## What the reader should remember

A type classifies the kind of value, a value is the particular content, and a unit expresses a measured quantity. They answer different questions and should not be confused.

## Review gates before image generation

- [ ] Type, value and unit are clearly distinguished.
- [ ] The plant example labels each correctly.
- [ ] The difference between numeric 24 and text "24" is clear without teaching encoding.
- [ ] The conversion 24 cm = 0.24 m is correct and legible.
- [ ] The page makes clear that not every value has a unit.
- [ ] The examples are described as common kinds, not a universal taxonomy.
- [ ] No premature lesson on formats, schemas or programming is introduced.
- [ ] The page is understandable to a complete beginner.
- [ ] Wording is concise, accurate and readable.
- [x] Author approval recorded by manual upload of the correctly named final PNG.

## Image generation

Manual upload of the correctly named PNG to `assets/pages/` is treated as author approval. Do not regenerate an uploaded visual note unless the author requests a revision.

- **Filename:** data-types-values-and-units-v01.png
- **Path:** assets/pages/data-types-values-and-units-v01.png
- **Format:** PNG, landscape, exactly 16:9.

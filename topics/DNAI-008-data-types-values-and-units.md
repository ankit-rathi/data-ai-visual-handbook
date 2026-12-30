# DNAI-008 — Data Types, Values and Units

**Part:** 1 — Understanding the world and data  
**Position:** Concept 8  
**Selected image:** [`data-types-values-and-units-v03.png`](../assets/data-types-values-and-units-v03.png)  
**Status:** v01, v02 and v03 visual notes are present and author-approved. v03 is selected for the published reader page; preserve v01 and v02 unchanged.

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

The v03 image has now been uploaded and is author-approved as the selected production image. Preserve the earlier author-approved v01 and v02 images unchanged.

- **Filename:** data-types-values-and-units-v03.png
- **Selected asset:** assets/data-types-values-and-units-v03.png (uploaded and author-approved)
- **Format:** PNG, landscape, exactly 16:9.

The v02 composition brief below is retained as historical production evidence for v02. The current brand-only identity rules in the Visual Reference Standard govern all future artwork and revisions.


## Approved v02 visual composition brief

**Revision status:** The v02 visual brief was approved on 26 December 2026 and its PNG has since been uploaded and author-approved. The v01 image remains preserved.

### The one idea the image must teach

**Type, value and unit answer different questions.** A type tells us what kind of value we have; a value is the particular content; a unit expresses a measured quantity.

The page should make this distinction memorable through one large, concrete example—not a catalogue of types.

### Page identity

- Series label: **FOUNDATIONS • DNAI-008**
- Exact title: **Data Types, Values and Units**
- Use the word **and**, not an ampersand.
- Keep the ID visible but secondary to the full title.
- Landscape, exactly 16:9.
- Use the established warm-paper, hand-drawn pencil/fineliner and restrained pastel style.

### Dominant composition: one plant-height measurement

Place a simple plant beside a clear ruler or measuring marker. Make the measurement **24 cm** the largest and most prominent content element after the title.

Visually separate the three parts without making them look like three unrelated facts:

- **TYPE:** Number
- **VALUE:** 24
- **UNIT:** cm

Use a clean visual grouping or three handwritten pointers to the same measurement. The reader should immediately see that Number, 24 and cm play different roles.

A short question may sit beside each label:
- Type — **What kind?**
- Value — **Which value?**
- Unit — **Measured in what?**

Avoid a full notebook table, multiple competing diagrams or several measurement examples.

### One useful supporting conversion

Near the main measurement, show:

**24 cm = 0.24 m**

Use a simple ruler or length illustration to show that the unit changes while the represented length stays the same. Keep the conversion subordinate to the main 24 cm example.

### Compact non-measurement examples

At the bottom or along one quiet edge, add a small handwritten strip with only three familiar examples:

- **Text** — Maple
- **Boolean** — true
- **Date** — 26 Dec 2026

Label the strip **Not every value has a physical unit**. Do not give each example its own panel or illustration.

Add one tiny contrast close to the central Number label:

**24** (number) ≠ **“24”** (text)

This must be readable but secondary. It reinforces that the same visible characters can represent different kinds of value; do not explain encoding or storage here.

### Takeaway

**Type tells us what kind; value tells us which one; unit tells us how a measured quantity is expressed.**

### What belongs in the companion page, not the image

Use the reader-facing explanation for:
- Why types help distinguish values that may look similar but behave differently.
- Why a number without a unit is not automatically invalid; it may be a count, score, identifier or unitless value.
- Why the examples are common teaching categories, not a universal or exhaustive type system.
- How different technologies may classify values differently.
- Why equal numbers do not necessarily represent comparable quantities.

The image needs only the central distinction, one conversion, a few non-measurement examples and the key reminder.

### Explicit exclusions

Remove from the previous composition:
- The large notebook table.
- Multiple parallel type/value/unit diagrams.
- Repeated ruler or measurement illustrations.
- Extra warning bubbles and explanatory paragraphs.
- A long catalogue of programming-language types.
- Any detailed lesson on formats, encoding, schemas or validation.

Do not imply that a unit is itself a data type, that every number needs a unit, or that changing units changes the underlying quantity.

### Reading path and density

The eye should land on **24 cm**, understand the three labels around it, notice the equivalent **0.24 m**, then glance at the three non-measurement examples and the takeaway.

The main measurement must occupy most of the visual attention. Supporting examples should be small but legible at normal page size. If the page feels crowded, remove decorative detail before shrinking text.

### Final review gates for v02

- [ ] Exact series label, ID and full title are correct.
- [ ] The main example is exactly 24 cm.
- [ ] Number, 24 and cm are labelled as type, value and unit respectively.
- [ ] The conversion 24 cm = 0.24 m is correct and clearly represents the same length.
- [ ] The contrast between numeric 24 and text “24” is legible and not expanded into an encoding lesson.
- [ ] Text, Boolean and Date examples are correct and clearly have no physical unit shown.
- [ ] The page does not suggest every number requires a unit.
- [ ] No table, repeated diagram or programming-type catalogue competes with the main example.
- [ ] No premature lesson on representation, formats, encoding or schemas is introduced.
- [ ] Text is correctly spelled and legible at normal page size.
- [ ] Composition is reviewed at full resolution, normal page size and thumbnail, then beside DNAI-007 and DNAI-009.

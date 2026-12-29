# DNAI-012 — Schemas, Semantics and Vocabularies

**Part:** 1 — Understanding the world and data  
**Position:** Concept 12  
**Selected image:** [`schemas-semantics-and-vocabularies-v01.png`](../assets/schemas-semantics-and-vocabularies-v01.png)  
**Status:** Teaching text, visual brief and manually uploaded visual note author-approved; selected for the published reader page.

## Purpose

Introduce three connected ways of making data more consistently organised and understood:

- schemas describe an expected structure;
- semantics concern what data elements mean;
- vocabularies establish shared terms and labels.

The page should show why agreement about structure and meaning matters when people or systems exchange and use data. It follows Metadata, but must not repeat the general idea of descriptive information.

This is a conceptual introduction, not a technical lesson on database schemas, ontology languages or formal semantic systems.

## Core teaching

- **Schema:** a description or definition of the expected structure of data. It may specify elements or fields, their relationships, and sometimes rules such as which elements are required or what kinds of values are allowed.
- **Semantics:** the meaning of data or the concepts it represents. Two systems can use similar-looking fields or labels but mean different things; conversely, different labels may refer to the same concept.
- **Vocabulary:** an agreed set of terms and their intended meanings within a particular subject area or community. A shared vocabulary helps people use words and labels consistently.

Keep the questions distinct:
- **Schema:** How is the data organised, and what shape is expected?
- **Semantics:** What does the data mean?
- **Vocabulary:** Which shared terms do we use, and what do they mean?

Explain that:
- A schema can make structure explicit, but a structurally valid record can still be misunderstood if its terms have unclear or different meanings.
- A shared vocabulary helps reduce variation in labels, but agreement on labels alone does not define every detail of a data structure.
- Semantics and vocabularies are related: shared terms help communicate meaning, but meaning also depends on context and agreed definitions.
- These concepts work together, but they are not interchangeable.

Avoid presenting one strict hierarchy or claiming every system must use a separate vocabulary artefact.

## Simple running example

Use two garden teams exchanging plant-care records.

Team A records:
- `plant_name`
- `height_cm`
- `condition`

Team B uses:
- `species`
- `height`
- `health_status`

Show three questions:

1. **Schema:** What fields are expected? Is height required? What shape should a record have?
2. **Semantics:** Does “height” mean the plant's current height from soil level to its highest point, or something else? Does “condition” mean health, watering status or maintenance state?
3. **Vocabulary:** Have both teams agreed what labels such as **Healthy**, **Needs water** and **Damaged** mean?

The teams may use different field names yet intend the same concept, or use the same word while intending different things. Shared definitions and mapping help reveal the difference.

Do not imply the two example schemas are already equivalent. The point is that matching structure or labels must be checked against meaning.

## Why it matters

Data is often exchanged between people, teams and systems that were designed separately. Clear expected structures help data fit together; shared meanings and terms help ensure that it is interpreted consistently. Without these agreements, data can be accepted in the wrong shape or interpreted in the wrong way.

## Important boundaries

This page introduces the concepts only.

Do not:
- Teach SQL DDL, JSON Schema, XML Schema, database constraints or programming type systems in depth.
- Teach ontologies, RDF, OWL, knowledge graphs or formal logic.
- Teach data contracts, API specifications, interoperability frameworks or master data management in depth; these have later homes.
- Re-teach metadata as general information about data.
- Turn the page into a list of technical standards, industry glossaries or modelling notations.
- Suggest a schema guarantees correct meaning or high-quality data.
- Suggest shared vocabulary alone guarantees that two systems interpret every value identically.

Do not imply:
- Schema and semantics are the same thing.
- A field name fully defines what its values mean.
- Different field names always mean different things.
- A vocabulary is merely a list of words with no definitions.
- One universal vocabulary is appropriate for every domain and purpose.

## Suggested page structure

Use a two-team garden data exchange as one connected visual story:

1. Show Team A and Team B each holding a small plant-care record with different field names.
2. Between them, show three large labelled lenses or questions:
   - **Schema — expected shape**
   - **Semantics — intended meaning**
   - **Vocabulary — shared terms**
3. Zoom in on the word **condition** and show two possible interpretations (plant health versus watering status) to demonstrate why a label alone may be insufficient.
4. Show a small shared vocabulary card defining **Healthy**, **Needs water** and **Damaged** in plain language.
5. Finish with the two teams exchanging a record more reliably after clarifying structure, meaning and terms.

Do not use a complex architecture diagram. The page should feel like a practical explanation of a communication problem and how shared agreements help.

## Suggested wording

- **Schema:** The expected structure of data.
- **Semantics:** The meaning of the data.
- **Vocabulary:** Shared terms and their agreed meanings.

Central takeaway:

**Reliable data exchange needs agreement on both structure and meaning.**

## What the reader should remember

Schemas make expected structure explicit; semantics concerns what data means; vocabularies help people share terms consistently. They solve related but different problems, and all three can matter when data moves between people or systems.

## Review gates before image generation

- [ ] Schema, semantics and vocabulary answer visibly different questions.
- [ ] The two garden teams' examples demonstrate why field names alone are not enough.
- [ ] The meaning of “condition” is shown as potentially ambiguous.
- [ ] The shared vocabulary includes plain-language definitions, not labels alone.
- [ ] The page does not imply that schema validity guarantees semantic correctness.
- [ ] Metadata is not re-taught.
- [ ] Formal ontology languages, database syntax and technical standards are kept out.
- [ ] The page is understandable to a complete beginner.
- [ ] Wording is concise, accurate and readable.
- [ ] Author has approved the text and visual plan.

## Selected production artwork

The author explicitly approved the manually uploaded visual note for production. It is selected for the published reader page: [schemas-semantics-and-vocabularies-v01.png](../assets/schemas-semantics-and-vocabularies-v01.png).

The original upload used a `candidate` filename. Following explicit author approval, the repository path was normalised to the production filename without changing the PNG binary.

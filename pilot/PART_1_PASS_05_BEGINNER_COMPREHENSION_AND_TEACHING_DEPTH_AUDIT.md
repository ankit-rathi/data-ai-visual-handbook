# Part 1 Pass 05 — Beginner Comprehension and Teaching-Depth Audit

**Programme:** Part 1 Early Reader Edition / POC  
**Date:** 31 December 2026  
**Status:** COMPLETE — editorial findings and narration responsibilities recorded; author decisions required before substantive changes  
**Baseline:** `main` at `c71915a916793ccb49a4a5ab2a0f0c0b37274553`  
**Scope:** DNAI-001–012, their published reader pages and topic blueprints, the approved Part 1 overview and recap, and the locked learning sequence.

---

## 1. Executive finding

Part 1 is a credible beginner learning journey. Its order, central distinctions, examples and boundary discipline are broadly sound. The existing reader pages already contain meaningful explanatory prose; they are not merely captions under the images.

The principal editorial task is therefore **not to rewrite twelve pages from scratch**. It is to develop the next edition as twelve deliberately paired learning units in which:

- the sketch note gives the reader a memorable central mental model;
- the facing narration explains why that model matters, walks through the reasoning, supplies context and qualifications, and anticipates likely misunderstandings;
- neither side simply repeats the other;
- each unit can still be understood if encountered independently.

The current material has four notable teaching-pressure points:

1. **DNAI-008–012 carry greater terminology and abstraction load.** The final five concepts introduce several distinctions close together; their narrations need particularly careful pacing and concrete explanations.
2. **Some essential terms are assumed before they are fully grounded.** Examples include attribute, quantity, context, evidence, interpretation, representation, encoding, structure, schema and semantics. Most can be explained locally in one sentence; they should not become prerequisites requiring a separate lesson.
3. **The Part 1 examples are individually accessible but not one continuous story.** Gardens/plants, a library, a transaction, the word “bank” and two garden teams all serve useful purposes. Do not force them into one artificial narrative. Use light callbacks only where they genuinely help.
4. **The facing narration must not become a second textbook page.** Existing reader pages already explain much of the content. Pass 06 should improve their teaching role, not simply lengthen them.

No concept addition, removal, split, merge, reorder or new formal prerequisite is recommended.

## 2. Audit method and limitations

Reviewed the live repository material for all twelve concepts:

- topic blueprint: purpose, core teaching, examples, why it matters, boundaries, suggested wording and visual intent;
- published reader page: opening explanation, definitions, worked examples, qualifications, takeaway and transition;
- Part 1 overview and recap;
- canonical learning sequence and the eleven transition contracts;
- Pass 04 technical-accuracy proposals T04-01–T04-06.

The audit considered:
- whether a reader with no coding, database or data-industry background can follow the explanation;
- unfamiliar words and concepts that may be silently assumed;
- the number of new distinctions introduced at once;
- whether examples explain the concept rather than merely decorate it;
- likely novice misconceptions;
- whether the existing sketch note and prose have distinct teaching jobs;
- what should be deferred to a later concept or Part.

**Important limitation:** This is a text/teaching-design audit. It is not the Pass 07 visual and legibility audit, a reader study, a print-size proof or an exhaustive external source audit. The actual PNGs have not been scored or approved again here. The current selected artwork and approval states remain unchanged.

## 3. Overall beginner-readiness assessment

| Concept range | Beginner-readiness | Main teaching challenge |
|---|---|---|
| DNAI-001–003 | Strong | Establish the basic distinction between world, noticing and description without introducing later technical vocabulary. |
| DNAI-004–007 | Strong, with careful boundaries | Explain how records, interpretation, context and understanding differ without implying an automatic pipeline. |
| DNAI-008–010 | Sound, but terminology-heavy | Separate type/value/unit, expression/format/encoding, and representation/organisation. |
| DNAI-011–012 | Sound, but abstract | Make descriptive metadata distinct from expected structure, meaning and shared terms. |

The learning sequence is appropriately progressive. A complete beginner should not be expected to remember every definition after one reading. The goal is to give each concept one durable mental model, a recognisable example and a clear boundary from its neighbours.

## 4. Concept-by-concept audit and narration responsibility matrix

### DNAI-001 — Reality, Events and Observations

**Beginner should understand:** The world exists independently of anyone's account; events happen in it; an observation is an aspect someone notices.

**Likely misunderstanding:** Reality is whatever an observer sees; an observation is the event itself; one person's observation captures the whole situation.

**What the sketch note should carry:** One coherent garden-in-rain scene showing the whole setting, the rainfall event and observers attending to different aspects.

**What facing narration should add:**
- Walk through the same scene in plain language, explicitly distinguishing what exists, what happens and what is noticed.
- Explain that attention and viewpoint select which aspects are noticed.
- Qualify that observations can be incomplete or mistaken without implying that all observations are unreliable.
- Establish the book's foundational principle: descriptions are not the whole world.

**Leave for later:** Measurement, recording, data, information, scientific method and sensors.

**Audit result:** Strong entry point. The existing page already does much of the necessary work. Keep it concise; avoid turning the opening concept into a philosophical discussion of realism or perception.

### DNAI-002 — Observation and Measurement

**Beginner should understand:** Noticing is broader than measuring. Measurement determines a value for a specified attribute by using a defined method and, where appropriate, a unit.

**Likely misunderstanding:** Every observation should be numerical; measurement is automatically objective, accurate or precise; a number alone is meaningful.

**What the sketch note should carry:** One plant comparison that contrasts noticing a difference with measuring height, with the attribute and unit visible.

**What facing narration should add:**
- Explain what an *attribute* is in this example: the characteristic being described, namely height.
- Explain that a measurement needs a clear idea of what is being measured and a method for determining its value.
- Make clear that the same method and unit support comparison, but do not guarantee perfect accuracy.
- Affirm that qualitative observations remain useful.

**Leave for later:** Detailed metrology, calibration, precision calculations, uncertainty budgets and statistical measurement scales.

**Audit result:** Strong example and useful progression. Carry T04-01 forward for author decision: refine the relationship so measurement is described as a defined process for obtaining a value, rather than simply a step that follows observation. The wording change is not approved by this audit.

### DNAI-003 — Entities, Attributes and Relationships

**Beginner should understand:** An entity is the thing or concept being described; an attribute is one of its characteristics; a relationship connects entities.

**Likely misunderstanding:** Entities must be physical objects; attributes uniquely identify things; relationships are permanent or always one-to-one.

**What the sketch note should carry:** The single library scene with Reader, Book and Library, their attached attributes and the two labelled relationships.

**What facing narration should add:**
- Explain why the three questions—what things, which characteristics, how connected—help make a description clearer.
- Walk through one attribute and one relationship so the reader can distinguish a property of one thing from a connection between things.
- Explain that what counts as an entity depends on the question and level of detail.
- Briefly note that an entity may be an organisation or abstract concept, not only a tangible object.

**Leave for later:** Database tables, keys, formal entity-relationship notation, normalisation and programming classes.

**Audit result:** Strong. The library example is concrete and does not require a technical background. Keep formal database vocabulary out of the narration except as a brief forward signpost.

### DNAI-004 — Data

**Beginner should understand:** Data are recorded representations of selected values, observations, events or states; a record is not the thing or event itself.

**Likely misunderstanding:** Data are only numbers; data are always raw or meaningless; a record contains the whole truth about the event.

**What the sketch note should carry:** The approved definition and a few different forms of recorded representation, anchored by the illustrative transaction record.

**What facing narration should add:**
- Explain why people record selected aspects of the world: memory is limited and events pass.
- Walk through the transaction record as a representation, not the transaction itself.
- Explain selection and omission: a record preserves some details and leaves others out.
- Clarify that data may already be labelled, organised or transformed.

**Leave for later:** Information, databases, file formats, schemas, metadata and analytics.

**Audit result:** Strong and accessible. Keep the practical working definition clearly framed as the book's chosen explanation, not a claim that every discipline uses one universal definition.

### DNAI-005 — Information

**Beginner should understand:** Information is data interpreted in context to address a question or purpose. Interpretation must not claim more than the record supports.

**Likely misunderstanding:** Information is simply more data; any summary is automatically meaningful; a plausible interpretation is proven; context and evidence are interchangeable.

**What the sketch note should carry:** The transaction record, a specific question and the bounded interpretation, with context/evidence distinguished.

**What facing narration should add:**
- Show the reader how the question determines which fields matter.
- Explain how the selected fields support the sentence that answers the question.
- Explicitly identify what the record does *not* establish: intent, cause, unusualness or fraud.
- Explain the difference between context that helps interpret a record and evidence that supports or weakens a claim.

**Leave for later:** Broader context categories, knowledge formation, analytics, inference and decision-making.

**Audit result:** Strong example. Protect the DNAI-005/006 boundary (T04-04): DNAI-005 should focus on interpreting a record for a question; DNAI-006 should own the broader idea of circumstances shaping meaning. Avoid repeating the same context explanation in both narrations.

### DNAI-006 — Context and Meaning

**Beginner should understand:** Context is the relevant surrounding situation; meaning is what an expression, value or observation signifies within that situation.

**Likely misunderstanding:** A word or number has one fixed meaning in every situation; context is just extra data; context alone proves an interpretation.

**What the sketch note should carry:** The same word “bank” in a river scene and a town/financial scene; optionally the small “12” example if it remains subordinate.

**What facing narration should add:**
- Explain how the surrounding scene helps the reader choose between possible meanings.
- Transfer the idea from ordinary language to a data value without teaching data types or units.
- Explain that context narrows plausible interpretations but may not remove ambiguity.
- Reinforce that evidence or clarification may still be needed.

**Leave for later:** Metadata, semantic models, ontologies, knowledge representation and formal language theory.

**Audit result:** Strong and highly approachable. Do not repeat the complete data-to-information lesson from DNAI-005. The narration should deepen the meaning of context rather than redefine information.

### DNAI-007 — Knowledge

**Beginner should understand:** Knowledge is developing understanding formed by connecting information with relevant evidence, experience and existing understanding. It is not simply a collection of facts or certainty.

**Likely misunderstanding:** Information automatically becomes knowledge; experience is always reliable; one example proves a universal rule; knowledge is permanently correct.

**What the sketch note should carry:** One gardener's learning journey from a note, through checking and experience, to a conditional plant-specific understanding.

**What facing narration should add:**
- Explain why the gardener checks rather than accepting the note as a complete answer.
- Distinguish a statement of information from an understanding of how it may apply.
- Explain that experience can help but can also mislead.
- Name explicit understanding and practical know-how in accessible language, without making them a rigid taxonomy.
- Show why knowledge should be revised when conditions or evidence change.

**Leave for later:** Wisdom, intelligence, decision theory, machine learning, knowledge graphs and expert systems.

**Audit result:** Good, but the concept is abstract. The single gardener example is the right anchor. Carry T04-05 forward: the plant-care statement must remain explicitly conditional and specific to this plant, not general gardening advice.

### DNAI-008 — Data Types, Values and Units

**Beginner should understand:** Type, value and unit answer different questions. A type classifies what kind of value it is; a value is the particular content; a unit expresses a measured quantity.

**Likely misunderstanding:** Every value is a number; every number has a unit; a unit is itself a type; numeric “24” and text “24” are interchangeable; equal-looking numbers are comparable.

**What the sketch note should carry:** The large “24 cm” example separated into Number / 24 / cm, supported by a small number/text contrast and unit conversion.

**What facing narration should add:**
- Explain the three roles using one measurement before introducing other value kinds.
- Explain why 24 cm and 0.24 m express the same length, while 24 cm and 24 m do not.
- Explain that names, dates, Boolean values and categories are not physical measurements.
- Explain that a number can be a count, score or identifier and therefore does not always need a physical unit.
- Qualify the example categories as common teaching examples, not a universal type system.

**Leave for later:** Programming-language type systems, schemas, validation, binary representation, encoding and dimensional analysis.

**Audit result:** Useful but dense. This is one of the concepts most likely to benefit from a slightly more spacious narration. Teach the main measurement example first; introduce the other value kinds only after the three roles are secure. Carry T04-02 forward for author decision on the unit definition.

### DNAI-009 — Representation, Formats and Encoding

**Beginner should understand:** Content is not identical to the form in which it is expressed. Representation is the expressed form; format supplies arrangement conventions; encoding uses mapping rules to express information or symbols in a form that can be interpreted.

**Likely misunderstanding:** Representation, format and encoding are synonyms; a file extension guarantees a format; changing representation always preserves every detail; encoding necessarily means binary.

**What the sketch note should carry:** One intended date expressed in two readable ways, a clear contrast between the intended date and its written form, and a restrained explanation of the three terms.

**What facing narration should add:**
- Start with the familiar idea of writing the same date in two different ways.
- Explain that the date itself is not the characters used to write it.
- Explain format as the convention governing arrangement, such as year-month-day.
- Explain encoding as a rule-based mapping, without introducing code tables or binary mechanics.
- Use an ambiguous numeric date to show why sender and reader need shared conventions.
- Explicitly state that this is a conceptual introduction; the computer mechanics follow in Part 2.

**Leave for later:** Character sets, Unicode, ASCII, UTF-8 byte sequences, binary, serialisation, compression, file formats and storage.

**Audit result:** Highest abstraction burden in Part 1. The current page's definitions are careful but could still feel like three dictionary entries. Pass 06 should make the date example do most of the explanatory work and introduce the terms one at a time. Carry T04-03 forward for author decision; the exact boundary between representation, format and encoding needs particularly careful wording.

### DNAI-010 — Structured, Semi-Structured and Unstructured Data

**Beginner should understand:** These are broad descriptions of how explicitly data is organised, not judgements about whether it is meaningful, useful or high quality.

**Likely misunderstanding:** Unstructured means no structure at all; semi-structured means partly broken; structured means correct; JSON is the definition of semi-structured data; the categories are mutually exclusive in every real system.

**What the sketch note should carry:** The same plant-care subject represented as a consistent table, a labelled/keyed record and a free-form note, with the degree of predefined organisation visible.

**What facing narration should add:**
- Walk through the same facts in each form so the reader compares organisation rather than content.
- Explain why fields make structured data predictable.
- Explain how labels/keys provide clues in semi-structured data without requiring one rigid table.
- Explain that unstructured content can still have rich internal organisation and meaning.
- Explain that these are useful broad categories and real systems can mix them.
- Connect the distinction to how people/software find or extract details, without implying a quality hierarchy.

**Leave for later:** JSON syntax, CSV/XML/Parquet tutorials, databases, query languages, schemas, metadata and serialisation.

**Audit result:** Concept is understandable but the examples can accidentally turn into a format lesson. The narration should avoid spending too much space explaining JSON. The central comparison is organisation, not syntax. Make the distinction from DNAI-009 explicit but brief.

### DNAI-011 — Metadata

**Beginner should understand:** Metadata is descriptive information about data or a resource. It helps identify, find, interpret and use the resource, but does not replace or verify its content.

**Likely misunderstanding:** Metadata is always a separate label; metadata proves content is true; “data about data” is meaningless jargon; all metadata fields are always reliable.

**What the sketch note should carry:** One photograph as the data and a small, clearly linked descriptive label as metadata.

**What facing narration should add:**
- Explain the photograph/content versus descriptive details distinction.
- Walk through what title, capture date, location, creator and description each contribute.
- Explain that metadata can be embedded, stored alongside or maintained separately.
- Explain that metadata can be incomplete, stale or incorrect and is not proof.
- Extend the idea briefly from photographs to datasets or documents.

**Leave for later:** Metadata standards catalogues, catalogues/platforms, lineage, provenance, governance, data contracts and file-system internals.

**Audit result:** Strong, concrete and accessible. Keep the photograph as the primary example. The additional dataset example should remain a short extension, not a second major lesson.

### DNAI-012 — Schemas, Semantics and Vocabularies

**Beginner should understand:** A schema describes expected data structure; semantics concerns what data means; a vocabulary is a shared set of terms and their intended meanings. These help people/systems exchange data consistently but solve different problems.

**Likely misunderstanding:** A field name defines its meaning; matching field names prove equivalent data; a valid schema proves the data is true; a vocabulary is just a word list; semantics and vocabulary are identical.

**What the sketch note should carry:** Two garden teams exchanging records, with the three distinct questions—expected shape, intended meaning and shared terms—made visually obvious.

**What facing narration should add:**
- Explain why two teams can use different field names for similar concepts.
- Explain why the same field name can also mean different things.
- Walk through “condition” as a concrete ambiguity: health, watering status or maintenance state.
- Explain that schema checks structure, semantics clarifies intended meaning and a vocabulary defines shared terms.
- Clarify that mapping labels is not enough; teams must check that the underlying concepts really match.
- Close the Part by showing that reliable interpretation depends on more than a neat record or matching labels.

**Leave for later:** SQL/JSON Schema/XML Schema, ontologies, RDF/OWL, knowledge graphs, API contracts, interoperability standards and master-data management.

**Audit result:** Strong but the most conceptually crowded page. The three ideas must be taught sequentially, not as three equally abstract definitions introduced simultaneously. The garden-team example is useful; keep one ambiguity focal point and avoid adding a second technical example. This is the most important concept for the Part 2 hand-off: the reader should understand the communication problem, not yet how computers implement the solution.

---

## 5. Cross-concept comprehension findings

### 5.1 The most important boundaries to protect

| Boundary | Beginner-safe distinction |
|---|---|
| Reality / observation / measurement | What exists; what is noticed; how a value is determined for an attribute. |
| Entity / attribute / relationship | What is described; its characteristic; its connection to another entity. |
| Data / information / knowledge | Recorded representation; interpretation for a question; developing understanding connected with evidence and experience. |
| Information / context | Information is the result of interpreting data for a purpose; context is the relevant surrounding situation that helps interpretation. |
| Type / value / unit | Kind of value; particular content; unit used for a measured quantity. |
| Representation / format / encoding | Expressed form; arrangement conventions; mapping rules. |
| Representation / organisation | How content is expressed; how its parts are organised. |
| Metadata / schema | Description of a resource; expected structure of data. |
| Schema / semantics / vocabulary | Expected shape; intended meaning; shared terms and definitions. |

These should appear as short clarifications at the point of need, not as a large preliminary glossary the beginner must memorise.

### 5.2 Terminology that needs local explanation

The following terms are acceptable in Part 1, but must be explained in context on first use:

- **Attribute:** a characteristic of the thing being described.
- **Quantity:** something that can be expressed as an amount, such as length or temperature.
- **Method:** the defined way used to determine a measurement.
- **Interpret:** to work out what recorded information means in relation to a question or situation.
- **Evidence:** information or observations that support or weaken a claim.
- **Representation:** a form used to express or depict something.
- **Convention:** an agreed or commonly used way of doing something.
- **Encoding:** rules that map information or symbols into a particular form.
- **Structure:** the way parts are arranged and related.
- **Schema:** a description of the structure data is expected to follow.
- **Semantics:** the meaning of data or the concepts it represents.
- **Vocabulary:** shared terms and their intended meanings in a subject area.

Do not introduce unexplained acronyms or assume familiarity with JSON. If the JSON-like example remains in DNAI-010, identify it as a labelled record example, not a syntax lesson.

### 5.3 Cognitive-load management

- Introduce one central distinction before naming its subcategories.
- Use one dominant example per concept; supporting examples should clarify, not compete.
- Explain a new term immediately beside the example that gives it meaning.
- Avoid repeating full definitions on both the visual and narration page.
- Use short transitions to remind readers why the next concept follows.
- Do not add technical vocabulary merely to make a page sound more authoritative.
- Allow more explanatory space for DNAI-008, DNAI-009 and DNAI-012 than for the simpler opening concepts.

### 5.4 Example continuity

The current example set is varied but coherent enough for a beginner:
- garden/rain for reality and observation;
- plants for measurement and knowledge;
- library for entities and relationships;
- transaction record for data and information;
- bank/12 for context;
- plant notes for types, representation and data organisation;
- photograph for metadata;
- garden teams for schemas, semantics and vocabularies.

**Recommendation:** Retain this variety. Do not force every concept into one transaction or garden story. Reuse an example only when it clarifies a genuine connection. The recurring garden/plant motif is a light anchor, not a requirement that all concepts share one fictional world.

## 6. Part-level framing audit

### Nine-Part series map

**Teaching job:** Orient the reader in the entire nine-Part journey and show where Part 1 belongs.

**Beginner risk:** A dense map of 132 concept names becomes an intimidating contents poster.

**Narration/caption should add:** A simple explanation of the overall progression from understanding the world and data, through computing and data systems, toward analysis, machine learning, modern AI and responsible use. Use the canonical Part titles and boundaries; avoid unexplained technical terms.

**Keep distinct from:** The Part 1 coverage map. The series map is about the whole journey, not a detailed list of the twelve Part 1 concepts.

### Part 1 coverage map

**Teaching job:** Show the four locked movements and how the twelve concepts fit within this Part.

**Beginner risk:** A second Table of Contents with no explanation of why the concepts are grouped.

**Narration/caption should add:** Explain the four questions the reader will work through: understanding the world; understanding records and meaning; understanding values and expression; and understanding organisation and shared interpretation.

**Keep distinct from:** The nine-Part map and the end-of-Part recap. This is a route map before learning, not a summary after learning.

### How to use this book

**Teaching job:** Explain how the sketch note and facing narration work together and how to navigate the book.

**Beginner risk:** Reader assumes the image is decorative, or that the narration is a transcription of the image.

**Narration should add:**
- First inspect the sketch note and identify its main idea.
- Read the facing explanation to understand the example, reasoning, nuance and limitations.
- Return to the image and explain the idea in your own words.
- Use the recap and navigation when reviewing.
- Explain the visual and written pages are complementary and each has a distinct purpose.

Avoid prescribing a rigid study method or claiming that one learning style suits everyone.

### Part 1 recap

**Teaching job:** Reconstruct the mental model after the twelve concepts have been learned.

**Beginner risk:** Repeating twelve definitions in smaller print or depicting an automatic pipeline from reality to knowledge.

**Narration should add:** Connect the concepts while preserving the distinctions: the world is independent; observations are selective; measurement describes an attribute; data records selected aspects; information interprets records for a purpose; knowledge develops through evidence and experience; representation and organisation affect interpretation; metadata, schemas, semantics and vocabularies help description and shared understanding.

The recap should also remind the reader what none of these guarantees: completeness, truth, certainty or quality.

### Part 2 preview

**Teaching job:** Create curiosity about the next question: how do computers represent, store and process digital data?

**Beginner risk:** Teaching binary, hardware or software before the reader has entered Part 2.

**Narration should add:** Explain that Part 1 has focused on what data represents and how people interpret and organise it. Part 2 shifts attention to the computer systems and mechanisms that work with digital representations.

**Keep distinct from:** The recap. The recap consolidates what was learned; the preview opens the next question.

---

## 7. Pass 04 refinements carried forward

All six Pass 04 items remain proposals, not approved changes:

| ID | Topic | Beginner/teaching relevance | Pass 05 disposition |
|---|---|---|---|
| T04-01 | Observation and measurement | Measurement needs a specified attribute, defined process/method and relevant unit. | Retain for author decision; explain locally and simply. |
| T04-02 | Unit definition | “Agreed quantity” is imprecise. | Retain for author decision; use an accessible definition based on a defined reference quantity adopted by convention. |
| T04-03 | Representation, format and encoding | Three abstract terms can blur together. | Retain; high-priority narration work. Use the date example, avoid binary mechanics. |
| T04-04 | Information and context boundary | Risk of repeating context explanation across DNAI-005 and 006. | Retain; assign each concept a distinct teaching responsibility. |
| T04-05 | Knowledge example | Plant-care wording must not read as universal advice. | Retain; keep conditional and plant-specific. |
| T04-06 | Working definitions | Data, information and knowledge have varied disciplinary definitions. | Retain; state these are practical working definitions used in this book where useful. |

No T04 proposal was applied or silently accepted.

## 8. Priority recommendations for Pass 06

1. **Develop narrations as complementary explanations, not rewrites of the current pages.** Reuse sound prose where it already serves the facing-page purpose.
2. **Use a consistent internal narration pattern, not a rigid visible template:** orient the reader; explain the central idea; walk through the example; clarify a likely misunderstanding or limitation; connect to the next concept.
3. **Give DNAI-008, DNAI-009 and DNAI-012 more teaching space** than the simpler concepts, but do not impose fixed word counts.
4. **Preserve the distinct boundaries** between DNAI-005/006, DNAI-008/009/010 and DNAI-011/012.
5. **Explain essential terms locally.** Do not make readers consult a glossary before they can understand a concept.
6. **Retain varied examples** and use callbacks only when they improve understanding.
7. **Write a separate short explanation for each Part-level asset:** series map, Part 1 map, how-to-use, recap and Part 2 preview. Do not merge their jobs.
8. **Carry the six T04 proposals into the author checkpoint** before incorporating any meaning-changing wording.

## 9. Decisions and non-changes

- The canonical DNAI-001–012 sequence and four learning movements remain unchanged.
- No new concepts, pages or formal prerequisite dependencies were created.
- No approved topic blueprint or reader-page teaching text was edited.
- No selected artwork, image binary, version, candidate, approval state or publication state was changed.
- DNAI-012 v01 remains selected and author-approved; DNAI-012 v02 remains an unapproved evaluation candidate.
- No artwork was generated, edited, selected or released.
- The narration-left / sketch-note-right spread remains a hypothesis for Pass 08 testing, not a locked layout.
- The existing prose is retained as source material for Pass 06; it is not automatically accepted as final facing narration.

## 10. Repository and validation

Created:
- `pilot/PART_1_PASS_05_BEGINNER_COMPREHENSION_AND_TEACHING_DEPTH_AUDIT.md`

Updated:
- `BOOK_DEVELOPMENT_ROADMAP.md` — Pass 05 complete; Pass 06 next.
- `CONTEXT_HANDOFF.md` — findings, safeguards and next action.

No other source content or assets were changed.

**Validation:** The repository integrity workflow is expected to validate structural paths, identifiers, selected assets and navigation. It does not assess beginner comprehension or teaching depth. A green CI run is not an editorial approval.

## 11. Exit result

**PASS 05 — COMPLETE.**

Part 1 is ready to proceed to narration development, subject to author decisions on the proposed refinements. The strongest opportunity is to create a deliberate two-part explanation for each concept: a clear visual mental model and a facing narration that supplies the reasoning, context and limitations needed by a first-time learner.

**Next:** Pass 06 — Blueprint and Narration Development. Draft the twelve complementary concept narrations and the required Part-level explanations, while preserving existing approved content until the author reviews and accepts proposed changes. Stop after presenting the complete draft batch for author review. No artwork generation is authorised by Pass 06.

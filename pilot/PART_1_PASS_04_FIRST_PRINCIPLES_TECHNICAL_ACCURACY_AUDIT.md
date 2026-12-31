# Part 1 Pass 04 — First-Principles Technical Accuracy Audit

**Date:** 31 December 2026  
**Programme:** Part 1 Publication and POC  
**Status:** COMPLETE — audit and issue register recorded; proposed wording changes await author approval.  
**Baseline:** `main` following Part 1 publication scope integration commit `493e7b9b3dbaaa7bff199bf46e189738be891357`.

## 1. Objective and scope

Audit the actual Part 1 learning material for first-principles technical correctness, definition quality, logical consistency, examples, qualifications and concept boundaries.

Reviewed:
- All twelve Part 1 topic blueprints, DNAI-001–012.
- All twelve published reader pages, including their visible prose, examples, takeaways and transitions.
- The author-approved Part 1 overview and recap.
- The canonical Part 1 sequence, movement/transition contract and prerequisite guidance in `KNOWLEDGE_ARCHITECTURE.md`.
- Primary references for the two explicit standards/metrology claims: ISO 8601 and the BIPM/JCGM International Vocabulary of Metrology.

This pass is a text/technical audit. It does **not** claim to have completed visual-legibility or artwork-semantic inspection of the twelve PNGs; that remains in Pass 07. It does not constitute a comprehensive external source audit of every conceptual definition in the book.

## 2. Overall finding

**No critical or major factual error was identified in the reviewed Part 1 prose.** The twelve concepts form a technically coherent beginner-level progression. The examples are mostly bounded and avoid claiming that data, structure, metadata or interpretation guarantees truth.

The principal recommendations are refinements rather than corrections of false statements:
- sharpen the relationship between observation and measurement;
- make the measurement method wording more technically exact;
- refine the beginner definition of a measurement unit;
- distinguish representation, format and encoding more cleanly;
- maintain a deliberate boundary between the initial use of context in DNAI-005 and the fuller treatment in DNAI-006;
- make clear that the gardening example in DNAI-007 is an illustration of learning, not general plant-care advice.

No Part 1 concept should be added, removed, split, merged, renumbered or reordered as a result of this audit.

## 3. Concept-by-concept audit

| Concept | Technical assessment | Finding / action |
|---|---|---|
| **DNAI-001 — Reality, Events and Observations** | Sound beginner-level distinctions. Reality is not equated with an observer's account; events and observations are separated; incompleteness and possible error are acknowledged. | **No correction required.** Retain the garden/rain example and avoid importing measurement or recording here. |
| **DNAI-002 — Observation and Measurement** | Core distinction is sound and correctly says not every observation is measured. The page acknowledges method, attribute, unit and possible error. | **Refinement recommended.** Measurement is not simply a separate step that always follows an observation; it is a defined process for obtaining a value for a quantity/attribute. Replace “agreed method” with “defined method” or explain that the method is specified. See issue T04-01. |
| **DNAI-003 — Entities, Attributes and Relationships** | Definitions and library example are correct at an introductory level. The blueprint correctly treats entity as context-dependent and warns that attributes need not uniquely identify an entity. | **No correction required.** The bridge to data modelling is appropriately signposted without teaching database notation. |
| **DNAI-004 — Data** | “Recorded representations of values, observations, events or states” is a defensible working definition for this book. The page correctly emphasises selection and the difference between a record and reality. | **Minor qualification recommended.** Treat this as the book's practical working definition rather than implying it is the sole universal definition of data. Preserve the key idea that recorded data represents selected aspects, not the whole world. |
| **DNAI-005 — Information** | Data interpreted in context to address a question or purpose is a defensible and useful working definition. The transaction example is carefully bounded: it does not infer intent, fraud or unusualness. | **Boundary refinement recommended.** This page necessarily mentions context, but DNAI-006 owns the deeper explanation of how circumstances shape meaning. Keep DNAI-005 focused on interpretation for a question; avoid expanding its context discussion into a second full context lesson. See T04-04. |
| **DNAI-006 — Context and Meaning** | The bank example accurately demonstrates context-dependent meaning. The “12” example is valid as a simple illustration of ambiguity. The page correctly says context narrows interpretation but does not prove it. | **No factual correction required.** Consider changing “hour position on a clock” to “the number marking the 12 o’clock position” for more natural beginner language. This is copy clarity, not a technical defect. |
| **DNAI-007 — Knowledge** | Practical working definition is appropriately qualified; explicit and tacit knowledge are not treated as exhaustive or mutually exclusive; knowledge is revisable and not certainty. | **Example qualification recommended.** The plant-care inference is explicitly specific to one plant, but a reader could mistake “soil kept lightly moist” for general horticultural advice. Label it clearly as a hypothetical, plant-specific example, not a general care rule. See T04-05. |
| **DNAI-008 — Data Types, Values and Units** | Type/value distinction and examples are sound. The page correctly avoids claiming every value has a physical unit and says type categories vary by technology. The equivalence 24 cm = 0.24 m is correct. | **Terminology refinement recommended.** “An agreed quantity used to express a measurement” is approachable but imprecise. A unit is a quantity defined and adopted by convention as a reference for comparing quantities of the same kind. Use a simpler version of that idea. See T04-02. |
| **DNAI-009 — Representation, Formats and Encoding** | The date example is correct: YYYY-MM-DD is the familiar ISO 8601 calendar-date representation; the ambiguous slash-date example is sound. The blueprint appropriately warns that terminology overlaps across technical fields. | **Refinement recommended.** The current encoding definition risks making encoding sound identical to representation. Define it as the rules/mapping used to express information or symbols in a defined code/form, and distinguish the encoded result from the representation/format that carries it. See T04-03. |
| **DNAI-010 — Structured, Semi-Structured and Unstructured Data** | The distinction is correctly based on the form/degree of predefined organisation, not usefulness or quality. JSON-like record and free-form note examples are appropriate. The page acknowledges internal organisation in unstructured content and mixed real-world cases. | **No correction required.** Retain the caveat that these are useful broad categories, not rigid mutually exclusive boxes. |
| **DNAI-011 — Metadata** | Definition, photograph example and limitations are sound. Correctly explains that metadata may be embedded, stored alongside or maintained separately, and that metadata does not prove content truth. | **No correction required.** Keep metadata distinct from the resource/content and from schema. |
| **DNAI-012 — Schemas, Semantics and Vocabularies** | The three questions are meaningfully distinct. The two-team example correctly shows that similar field names do not guarantee shared meaning and different labels may refer to the same concept. Schema validity is not conflated with semantic correctness. | **No correction required.** The current selected v01 remains the approved image; the separate v02 candidate is not considered in this text audit and remains unapproved. |

## 4. Issue register — proposed changes for author review

Severity definitions:
- **Moderate:** wording could create a durable conceptual misunderstanding if left ambiguous.
- **Minor:** technically defensible, but a small precision or example improvement would strengthen the learning experience.
- **Editorial:** clarity or boundary improvement, not a factual error.

### T04-01 — Observation and measurement relationship

**Location:** DNAI-002 blueprint and reader page.  
**Severity:** Moderate conceptual precision.  
**Current issue:** “A measurement goes further” and “measurement is one way to make an observation more specific” can sound as though measurement is simply a second, separate activity rather than a defined process for obtaining a value for a quantity/attribute. The current explanation is not materially false, but the relationship can be made more exact.

**Proposed direction:** Explain that observing is noticing; measuring is using a defined procedure to obtain a value for a specified quantity/attribute. It is one way of observing/describing selected aspects, not a replacement for qualitative observation. Use “defined method” rather than implying that every method must be socially agreed.

**Reference basis:** The BIPM/JCGM VIM defines measurement as a process of experimentally obtaining one or more quantity values that can reasonably be attributed to a quantity. This is more formal than the book needs, but supports the proposed direction: [VIM 2.1 — Measurement](https://jcgm.bipm.org/vim/en/2.1.html).

### T04-02 — Unit definition

**Location:** DNAI-008 blueprint and reader page.  
**Severity:** Minor precision.  
**Current issue:** “An agreed quantity used to express a measurement” is understandable but does not clearly convey that a unit is a defined reference quantity adopted by convention.

**Proposed direction:** “A unit is a defined reference quantity, adopted by convention, used to express and compare measurements of the same kind.” For the beginner-facing page, this can be shortened to “A unit is an agreed standard used to express a measured quantity,” provided the technical meaning remains clear.

**Reference basis:** BIPM/JCGM VIM 1.9 defines a measurement unit as a real scalar quantity defined and adopted by convention, with which another quantity of the same kind can be compared: [VIM 1.9 — Measurement unit](https://jcgm.bipm.org/vim/en/1.9.html).

### T04-03 — Encoding versus representation and format

**Location:** DNAI-009 blueprint and reader page.  
**Severity:** Moderate conceptual precision.  
**Current issue:** The current definition—rules mapping information or symbols into a particular representation—is broad enough for a beginner introduction, but the page risks treating encoding and representation as near synonyms. The three-way distinction is important for the next Part's computing concepts.

**Proposed direction:** Keep the practical questions distinct:
- Representation: the form in which content is expressed.
- Format: the defined arrangement and conventions for that content.
- Encoding: the mapping rules used to express information/symbols as a defined code or form.

Add a simple note that encoding is one aspect of how a representation is produced/interpreted, and that real technical formats may specify or incorporate encoding choices. Do not introduce binary, character sets or byte mechanics in Part 1.

**Reference note:** The ISO 8601-1 standard specifies date/time representations as character strings for information interchange and explicitly does not address the character encoding of those representations. This supports keeping date-format conventions separate from character encoding: [ISO 8601-1:2019](https://www.iso.org/standard/70907.html). ISO currently lists the 2019 edition, with its amendment, as published/current while a successor draft is under development.

### T04-04 — Information/context boundary

**Location:** DNAI-005 and DNAI-006 reader pages; their blueprints and transition contract.  
**Severity:** Editorial boundary.  
**Current issue:** DNAI-005 explains that field meaning, recording time, definitions and comparisons are contextual inputs to interpretation. DNAI-006 then defines context and meaning more generally. This is logically sound but creates a risk of repetition in the planned companion narrations.

**Proposed direction:** Keep DNAI-005's context mention directly tied to interpreting a record for a specific question. Let DNAI-006 own the wider idea that circumstances and conventions shape the meaning of words, values and observations. Preserve the existing transition; do not delete necessary context from the information definition.

### T04-05 — Knowledge example and implied plant-care advice

**Location:** DNAI-007 reader page and blueprint.  
**Severity:** Minor example qualification.  
**Current issue:** The gardener example is carefully described as plant-specific, but “soil kept lightly moist” may be read as general plant-care advice because no species or explicit hypothetical framing is given.

**Proposed direction:** Add one short qualifier such as “In this example, the gardener has learned that this particular plant…” or explicitly identify it as a fictional, plant-specific observation. Do not add unsourced botanical claims or turn the lesson into horticultural guidance.

### T04-06 — Working definitions for data, information and knowledge

**Location:** DNAI-004, DNAI-005 and DNAI-007.  
**Severity:** Minor conceptual framing.  
**Current issue:** These concepts have multiple definitions across disciplines. The selected definitions are useful and internally coherent for this book, but should be framed as the practical meanings used in this learning journey, not as the only definitions accepted by every discipline.

**Proposed direction:** Add one concise note in the opening/Part 1 orientation or a suitable narration that the book uses practical working definitions to build a consistent beginner mental model. Avoid adding repetitive caveats to all three pages.

## 5. Part-level overview and recap audit

### Part 1 overview

- The four movements accurately summarise the twelve concepts and match the locked sequence.
- The statement that data begins with a world of things, events and observations is consistent with DNAI-001–004.
- The information and knowledge summaries are appropriately concise.
- The Part 2 preview stays within the approved boundary and correctly names bits, hardware, memory, software and algorithms as later topics.
- **No factual correction required.** Apply the DNAI-005/006 boundary guidance when companion narration is written.

### Part 1 recap

- The recap faithfully synthesises the twelve concepts and their transitions.
- It preserves the key principle that data represents selected aspects rather than the world itself.
- The distinctions table correctly separates observation/measurement, reality/data, data/information, information/knowledge, representation/format/encoding, metadata/schema and schema/semantics/vocabulary.
- It correctly warns that plausible interpretation is not proof, metadata may be incomplete/outdated, and valid structure does not guarantee clear meaning.
- **No factual correction required.** Ensure the visual recap, when briefed in Pass 07, does not flatten the five-level journey or imply an automatic deterministic pipeline from reality to knowledge.

## 6. External evidence checks

- **ISO 8601 date example:** verified. ISO describes the unambiguous numeric date order as YYYY-MM-DD. ISO 8601-1:2019 specifies date/time representations as character strings for information interchange; it does not define the character encoding of those strings. Sources: [ISO overview](https://www.iso.org/iso-8601-date-and-time-format.html), [ISO 8601-1:2019](https://www.iso.org/standard/70907.html).
- **Measurement concept:** the book's beginner wording is a practical simplification, not a formal metrology definition. BIPM/JCGM VIM 2.1 supports the idea of a defined process that obtains values attributable to a quantity. Source: [VIM 2.1](https://jcgm.bipm.org/vim/en/2.1.html).
- **Measurement unit:** the BIPM/JCGM VIM definition supports refining “agreed quantity” to a defined quantity adopted by convention and used as a reference. Source: [VIM 1.9](https://jcgm.bipm.org/vim/en/1.9.html).
- The remaining concepts are intentionally practical, beginner-level explanatory definitions rather than claims to reproduce one universal formal taxonomy. No unsupported numerical, empirical or vendor-specific claim was found in the reviewed Part 1 text.

## 7. Decisions and non-changes

- Part 1 concept order and membership remain locked: DNAI-001–012.
- No critical/major factual blocker was found.
- T04-01 through T04-06 are proposed refinements, **not approved edits**.
- No blueprint or reader-page teaching text was modified.
- No selected image, candidate, visual brief, artwork approval, version or page publication status was changed.
- DNAI-012 v01 remains selected and author-approved; DNAI-012 v02 remains an unapproved evaluation candidate.
- No new artwork was generated.
- Pass 07 remains the formal visual teaching/artwork audit; no claim is made that the PNGs were visually re-reviewed in Pass 04.

## 8. Readiness outcome and next gate

**Pass 04 exit result: COMPLETE — author decision required on proposed refinements.**

The technical foundations are sound enough to proceed to Pass 05, but the six issue-register items should be carried into the beginner-comprehension and narration-responsibility review. Meaning-changing edits should be approved before they are integrated into final facing-page narrations in Pass 06.

**Next recommended pass:** **Pass 05 — Beginner Comprehension and Teaching-Depth Audit.** Assess whether a reader with no prior technical background can understand each concept, identify hidden prerequisites and decide what the facing narration must explain beyond the existing sketch note. Do not silently apply T04-01–T04-06.

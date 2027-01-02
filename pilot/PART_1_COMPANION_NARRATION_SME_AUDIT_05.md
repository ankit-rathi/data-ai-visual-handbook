# Pass 05 — Subject-Matter Expert Audit

**Programme:** Part 1 Companion Narration Improvement Programme  
**Date:** 2 January 2027  
**Scope:** Sixteen integrated, author-approved Part 1 reader-facing narrations  
**Result:** **PASS — BOTH TARGETED REFINEMENTS ACCEPTED AND INTEGRATED (2 January 2027)**

## 1. Executive judgement

The sixteen narrations are technically sound at the intended beginner level and remain aligned with the locked Part 1 learning journey. No critical or major factual error was identified. The definitions, examples, qualifications and transitions generally preserve the distinctions established in the twelve canonical blueprints and the Part 1 architecture.

Two targeted refinements were identified, accepted by the author and integrated into the canonical reader pages:

1. **DNAI-003 — Entities, Attributes and Relationships:** the narration names organisations and abstract concepts as possible entities, but omits events. The canonical blueprint explicitly includes events as things that can be treated as entities in suitable contexts. This is a small completeness gap, not a false statement.
2. **DNAI-009 — Representation, Formats and Encoding:** the narration defines encoding but provides no concrete, non-binary illustration of what an encoding rule does. The blueprint explicitly suggests a tiny example such as the word “Maple” represented as character codes, while reserving binary and character-encoding mechanics for Part 2. The current explanation is conceptually acceptable, but this omission leaves the densest three-way distinction less tangible for a beginner.

Neither refinement required reopening the architecture or rewriting the batch. The author explicitly accepted both proposals. Only the two authorised sentences were changed; all other approved copy and source material were preserved.

## 2. Audit basis and method

Reviewed the live `main` versions of:
- All twelve integrated concept reader pages, DNAI-001–012.
- All twelve canonical topic blueprints.
- `KNOWLEDGE_ARCHITECTURE.md`, including the four learning movements, eleven transition contracts, prerequisite policy and Part 1 → Part 2 hand-off.
- `COMPANION_NARRATION_STANDARD.md`.
- The Pass 04 narration-development report and its source reconciliation.
- Author-approved `parts/part-01-overview.md` and `parts/part-01-recap.md`.
- The four integrated sequence pages: Nine-Part Journey, Part 1 Coverage Map, Part 1 Recap and Part 2 Preview.

Each concept was checked for definition accuracy, explanatory reasoning, example validity, scope/exclusion compliance, qualifications, boundary discipline and transition logic. Sequence pages were checked for factual framing, distinct reader purpose and hand-off consistency.

This was a subject-matter and textual audit. It was not a fresh external-source verification or pixel-level artwork review.

## 3. Concept-by-concept findings

| Concept | SME judgement | Finding |
|---|---|---|
| DNAI-001 — Reality, Events and Observations | Pass | Reality, event and observation are correctly distinguished. The garden/rain example and partial-observation qualification follow the blueprint. No measurement, recording or later concepts are prematurely taught. |
| DNAI-002 — Observation and Measurement | Pass | Measurement is correctly described as determining or estimating an attribute's value by a method and, where relevant, a unit. Qualitative observations are not subordinated to measurement; limitations and error are acknowledged without over-teaching metrology. |
| DNAI-003 — Entities, Attributes and Relationships | Pass with minor refinement | Definitions and library example are accurate. Add events to the examples of what may count as an entity in an appropriate description; see proposal SME-05-01. |
| DNAI-004 — Data | Pass | The definition matches the approved blueprint. Values, observations, events and states are appropriately represented; the transaction record is not mistaken for the transaction or complete reality. No inference about intent or fraud is made. |
| DNAI-005 — Information | Pass | The definition and transaction example correctly show data interpreted in context for a question. The interpretation stays within the four supplied fields. Context and evidence are distinguished; no unsupported causal, behavioural or risk claim is made. |
| DNAI-006 — Context and Meaning | Pass | The bank and “12” examples show context-dependent interpretation. The narration correctly avoids saying that context always removes ambiguity or proves an interpretation. It deepens rather than repeats DNAI-005. |
| DNAI-007 — Knowledge | Pass | The gardener example connects information, checking, experience and prior understanding. The plant-care statement is conditional and plant-specific; revision and the limits of experience are explicit. |
| DNAI-008 — Data Types, Values and Units | Pass | Type, value and unit are distinct. The 24 cm / 0.24 m conversion is correct; the non-measurement examples and numeric 24 versus text “24” are appropriate. It correctly avoids implying a universal type system or that every number needs a physical unit. |
| DNAI-009 — Representation, Formats and Encoding | Pass with minor refinement | The date examples and ambiguity caution are sound; ISO 8601 is described as a date convention, not an encoding. The definitions are serviceable beginner working distinctions. A small non-binary encoding example would make the encoding concept more concrete; see SME-05-02. |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | Pass | The categories are distinguished by degree/form of predefined organisation, not by usefulness or quality. The qualifications that unstructured data can still be meaningful and that real resources may mix characteristics are correct. The narration does not turn JSON or file formats into a separate lesson. |
| DNAI-011 — Metadata | Pass | Metadata is correctly described as information about data/resources. The examples are explicitly illustrative; storage may be embedded, alongside or elsewhere. The warning that metadata can be incomplete or wrong is important and accurate. |
| DNAI-012 — Schemas, Semantics and Vocabularies | Pass | Expected structure, meaning and shared terms are clearly distinguished. The two-team example avoids assuming that different labels are equivalent or that matching labels prove shared meaning. It correctly states that structure and vocabulary do not guarantee truth or quality. |

## 4. Proposed refinements for author decision

### SME-05-01 — DNAI-003: include events as possible entities

**Current wording:**

> An entity does not have to be a physical object: an organisation or an abstract concept can also be treated as an entity when it matters to the description.

**Why refine:** The blueprint explicitly says that concepts and events can also be treated as entities in suitable contexts. The current sentence could leave a beginner with an unnecessarily narrow list, even though “thing or concept” is the general definition.

**Suggested replacement:**

> An entity does not have to be a physical object: an organisation, an event or an abstract concept can also be treated as an entity when it matters to the description.

**Scope:** One-sentence completeness improvement. No database modelling or event-modelling lesson is implied.

### SME-05-02 — DNAI-009: make encoding tangible without teaching binary

**Current state:** The narration defines encoding as rules that map information or symbols into a particular representation, but its worked example teaches only date representation and format.

**Why refine:** A beginner can understand the date-format examples without yet seeing what an encoding rule contributes. The blueprint explicitly permits a small secondary example showing “Maple” in ordinary text and as character codes, while excluding binary digits and character-encoding mechanics.

**Suggested addition (one sentence):**

> For example, a character encoding assigns agreed codes to characters, so the word “Maple” can be represented using a sequence of character codes rather than only the letters drawn on the page.

**Placement:** Immediately after the encoding definition, or as a short final sentence in the paragraph defining the three terms.

**Guardrail:** Do not list ASCII/Unicode details, show binary or bytes, or imply that a particular code sequence is universal without naming the encoding. Part 2 owns the mechanics.

## 5. Cross-concept boundary and sequence audit

The most important boundary pairs were checked explicitly:

- **DNAI-001 → 002:** noticing versus determining/estimating an attribute's value; not every observation is a measurement.
- **DNAI-002 → 003:** measurement method/unit versus identifying entities, attributes and relationships.
- **DNAI-003 → 004:** conceptual description versus recorded representation.
- **DNAI-004 → 005:** recorded data versus interpretation for a question.
- **DNAI-005 → 006:** information for a purpose versus deeper examination of how circumstances shape meaning.
- **DNAI-006 → 007:** context-supported interpretation versus developing understanding through information, evidence and experience.
- **DNAI-007 → 008:** knowledge versus the kind of value represented; the transition does not imply all data values are measurements.
- **DNAI-008 → 009:** type/value/unit versus representation/format/encoding.
- **DNAI-009 → 010:** expression conventions versus organisation of content.
- **DNAI-010 → 011:** organisation versus descriptive information about a resource.
- **DNAI-011 → 012:** metadata versus expected structure, semantics and shared vocabulary.

No boundary collapse or sequence defect requiring a structural change was found.

## 6. Four sequence pages

- **Nine-Part Journey:** accurate high-level orientation; it does not over-promise a strictly linear journey.
- **Part 1 Coverage Map:** faithfully summarises the four locked movements and the intended reader outcome. It does not introduce computer implementation prematurely.
- **Part 1 Recap:** accurately synthesises the concepts and retains the key cautions about representation, evidence, metadata and structure. Its purpose is distinct from the opening map.
- **Part 2 Preview:** correctly hands off from what data represents and means to how computers represent, store and process digital information. It previews bits, hardware, memory, software and algorithms without attempting to teach them.

No technical correction is required in these four pages.

## 7. Integrity, limitations and decisions preserved

- All sixteen pages remain `narration_status: author-approved`.
- No canonical reader-page copy, topic blueprint, architecture, example, artwork, selected image version or page/publication status was changed.
- No artwork was generated, edited, replaced or reselected.
- The selected PNGs are referenced by the pages, but their pixels were not available for direct inspection in this audit. This report makes no new claim about artwork–narration alignment, visual lettering, legibility or image-level accuracy. The separate visual gate remains open.
- No external-source verification was attempted for claims that would require a fresh primary-source check; this audit assessed the approved beginner-level concepts and examples against the repository's canonical source material.

## 8. Exit decision and next pass

**Pass 05 is complete: PASS — BOTH TARGETED REFINEMENTS ACCEPTED AND INTEGRATED.**

The author accepted SME-05-01 and SME-05-02. The event example was added to DNAI-003, and the concise character-encoding example was added to DNAI-009. Both changes were integrated into the canonical pages on main; the narration approval statuses and all unrelated copy, artwork, selected versions, blueprints and publication states were preserved.

**Recommended next:** Pass 06 — Beginner Comprehension and Teaching-Depth Audit. Review the same sixteen integrated pages as a novice-facing learning unit: terminology load, explanation depth, cognitive progression, visual/narration complementarity (textual only until PNGs are viewable), and retrieval/application opportunities.


## 9. Author decisions and canonical integration — 2 January 2027

The author explicitly accepted both proposed refinements. They have now been applied to the canonical reader pages:

- **SME-05-01 — DNAI-003:** the sentence now includes “an event” among the examples of non-physical entities.
- **SME-05-02 — DNAI-009:** one concise sentence now explains that character encoding assigns agreed codes to characters, using “Maple” as an example. It does not introduce binary, bytes, ASCII/Unicode specifics or character-set mechanics.

Both page updates were committed directly to main:
- DNAI-003: 5f8453c50a82c5fd39d8f2e4f097a7880035e501.
- DNAI-009: fd7d96df6ab3fe676c46771315efde187f859e06.

The two edits are limited to the authorised wording. Both pages retain narration_status: author-approved; their artwork embeds, selected versions, page statuses, navigation and all other narration remain unchanged. The remaining fourteen narrations and all four sequence pages were not modified. The audit findings remain valid, with the two proposals now resolved and integrated.

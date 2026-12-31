# Part 1 Role Audit 02 — Data & AI Subject-Matter Expert

**Date:** 31 December 2026  
**Role:** Data & AI Subject-Matter Expert  
**Scope:** Technical and conceptual accuracy of DNAI-001–012; alignment between canonical topic blueprints and published reader copy; Part-level series map, coverage-map narration, recap and Part 2 preview; concept boundaries and hand-off.  
**Verdict:** **PASS WITH TARGETED REFINEMENTS — NO CRITICAL OR MAJOR TECHNICAL BLOCKER IDENTIFIED.**  
**Change policy:** This audit records findings and proposed wording only. It does not approve or silently apply content edits.

## 1. Executive finding

The twelve-concept learning architecture is technically coherent and suitable for a first-principles beginner introduction. The published pages generally preserve the boundaries defined in their blueprints. The progression from reality and observation, through recorded representations and interpretation, to expression, organisation and shared meaning is defensible.

The strongest technical quality is the repeated protection against common misconceptions:

- observations are partial and are not the whole of reality;
- measurement is not required for every observation;
- entities, attributes and relationships are conceptual descriptions, not database tables;
- data is a selective representation, not reality itself;
- interpretation must not claim more than a record supports;
- knowledge is revisable, not certainty;
- types, values and units are different;
- representation, format and encoding are related but not synonymous;
- unstructured does not mean meaningless;
- metadata does not prove truth;
- structural validity does not guarantee semantic agreement.

No concept should be added, removed, split, merged, renumbered or reordered.

The audit identifies **two moderate teaching-precision issues**, **four minor refinements**, and **two Part-level wording improvements**. These are not grounds to block the assembled reader build, but should be resolved before final editorial approval.

## 2. Evidence inspected

- `KNOWLEDGE_ARCHITECTURE.md` — Part 1 sequence, four learning movements, transition contract, prerequisites and Part 1 → Part 2 boundary.
- `PART_1_PUBLICATION_CHARTER.md` — audience, reader promise, teaching principles, publication scope and working-definition approach.
- All twelve canonical topic blueprints: `topics/DNAI-001` through `topics/DNAI-012`.
- All twelve published concept pages: `pages/001` through `pages/012`.
- Pass 04 first-principles technical audit and its T04-01–T04-06 proposed refinements.
- Pass 06 narration/Part-level draft package.
- New Part-level reader pages: Nine-Part Journey, Part 1 coverage map, Part 1 recap and Part 2 preview.

The actual PNG pixels were not available in a usable inspection channel for this role. This is a text-and-concept audit, not a fresh visual/artwork assessment. Artwork-to-explanation consistency and visual examples remain for Role Audit 04 — Visual Storytelling Director.

## 3. Severity definitions

- **Moderate:** the wording or missing example could leave a beginner with a materially incomplete or blurred mental model if not improved.
- **Minor:** technically acceptable, but a small precision or qualification would strengthen correctness.
- **Editorial:** a wording improvement that reduces ambiguity without changing the concept.

## 4. Findings by concept

| Concept | SME verdict | Finding |
|---|---|---|
| DNAI-001 — Reality, Events and Observations | **Pass** | Correctly separates the world, events and what an observer notices. The page avoids implying that different observations create different realities and acknowledges incomplete or mistaken observations. |
| DNAI-002 — Observation and Measurement | **Pass with moderate refinement** | The distinction is sound, but “agreed method” can imply social agreement is essential. “Defined method/procedure” is more technically appropriate. Measurement is a process for obtaining a value attributable to a specified quantity; it is not merely a more detailed observation. |
| DNAI-003 — Entities, Attributes and Relationships | **Pass** | Definitions and library example are sound. The blueprint and page correctly make entity status context-dependent and avoid prematurely teaching formal database modelling. |
| DNAI-004 — Data | **Pass** | The book's working definition — recorded representations of values, observations, events or states — is internally coherent and the transaction example makes selectivity tangible. Keep it explicitly as the book's practical working definition, not a universal disciplinary definition. |
| DNAI-005 — Information | **Pass with boundary watchpoint** | The working definition is defensible and the transaction interpretation stays within the record. The page correctly distinguishes context from evidence. Keep its context discussion attached to interpreting a record for a question; do not expand it into DNAI-006's broader treatment. |
| DNAI-006 — Context and Meaning | **Pass** | The “bank” example clearly demonstrates context-dependent meaning. The “12” example is sound. The page appropriately states that context narrows interpretations but does not prove them. |
| DNAI-007 — Knowledge | **Pass with minor qualification** | The practical definition is suitably qualified and knowledge is treated as revisable. Keep the plant-care conclusion explicitly hypothetical and specific to the plant in the example, not general horticultural advice. |
| DNAI-008 — Data Types, Values and Units | **Pass with minor refinement** | The 24 cm / 0.24 m example is correct. The type/value/unit distinction is clear. “Agreed quantity” is less precise than “defined reference quantity adopted by convention”; the beginner text should preserve the idea that a unit is a reference for comparing quantities of the same kind. |
| DNAI-009 — Representation, Formats and Encoding | **Pass with moderate teaching refinement** | The date-format example is correct and the text acknowledges terminology overlap. However, the page gives the beginner a concrete example of representation/format, but no concrete example of encoding. Encoding therefore remains the least tangible of the three ideas. Add one small, non-binary illustration of a mapping/code, or an equally clear explanatory analogy. |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | **Pass** | The categories are distinguished by predefined organisation, not usefulness or quality. The JSON-like example is appropriate as a labelled record; the page correctly notes that unstructured content can still have internal organisation and meaning. |
| DNAI-011 — Metadata | **Pass** | The photograph example is concrete. The page correctly states that metadata may be embedded, stored alongside or maintained separately, and that metadata does not prove the content is true. |
| DNAI-012 — Schemas, Semantics and Vocabularies | **Pass** | The three questions are meaningfully distinct. The two-team example shows why similar field names do not guarantee shared meaning. A valid schema is not presented as a guarantee of semantic correctness. |

## 5. Issue register — proposed refinements

### SME-02-01 — Measurement: defined method rather than agreed method

**Severity:** Moderate precision  
**Locations:** `topics/DNAI-002-observation-and-measurement.md`; `pages/002_observation-and-measurement.md`; DNAI-002 narration.

**Current wording:** “A measurement goes further … using an agreed method”; the definition also refers to an “agreed method and, where relevant, a unit.”

**Why refine it:** The VIM defines measurement as a process of experimentally obtaining one or more quantity values that can reasonably be attributed to a quantity. Its notes distinguish measurement from nominal properties and describe the need for an appropriate measurement procedure and measuring system. “Agreed method” is understandable but can suggest consensus is the defining feature. A method/procedure needs to be defined or specified for the intended measurement; agreement may be useful in a particular context but is not the core definition.

**Recommended beginner wording:**

> **Measurement:** Using a defined method to obtain a value for a particular quantity or attribute.

Then retain the plant example and the qualification that a unit is included where relevant to the quantity being expressed. Do not introduce calibration, uncertainty budgets or formal metrology in Part 1.

### SME-02-02 — Encoding needs one tangible example

**Severity:** Moderate teaching gap  
**Locations:** `topics/DNAI-009-representation-formats-and-encoding.md`; `pages/009_representation-formats-and-encoding.md`; DNAI-009 narration.

**Current position:** The page defines representation, format and encoding, but the date example demonstrates written representations and date conventions only. It does not show what an encoding rule actually does.

**Why refine it:** A beginner may leave understanding representation and format while treating encoding as another word for format. This is particularly important because Part 2 will introduce digital representation and bits/bytes.

**Recommended treatment:** Add one tiny non-binary mapping example, such as the familiar Morse-code mapping of a letter to a signal pattern, clearly labelled as an analogy for encoding. Alternatively, use a carefully checked character-to-code example, but do not introduce Unicode/UTF-8 byte mechanics here. Explain that the mapping rule is the encoding; the resulting coded form is the encoded representation. Avoid claiming that every representation requires a separate encoding layer.

**Boundary:** Do not teach binary, bytes, character sets, code points, serialisation or file formats in this page. The purpose is to make the idea tangible, not to pre-teach Part 2.

### SME-02-03 — Unit: reference quantity adopted by convention

**Severity:** Minor precision  
**Locations:** `topics/DNAI-008-data-types-values-and-units.md`; `pages/008_data-types-values-and-units.md`; DNAI-008 narration.

**Current wording:** “An agreed quantity used to express a measurement” and “in what agreed quantity is the measurement expressed?”

**Recommended beginner wording:**

> **Unit:** A defined reference quantity, adopted by convention, used to express and compare measurements of the same kind.

A shorter page-friendly version is acceptable if it preserves the reference/comparison idea. For example: “A unit is a standard reference used to express a measured quantity.”

The SI/VIM definition is more formal: a unit is a real scalar quantity, defined and adopted by convention, with which another quantity of the same kind can be compared. Do not burden the beginner page with this full formal wording.

### SME-02-04 — Knowledge example: keep it explicitly plant-specific

**Severity:** Minor qualification  
**Locations:** `topics/DNAI-007-knowledge.md`; `pages/007_knowledge.md`; DNAI-007 narration.

The current page already says “this plant” and uses “tends to”, and it correctly warns that the understanding is not a universal rule. Retain that qualification in all companion narration and any visual labels.

**Optional improvement:**

> In this example, the gardener has learned that this particular plant tends to do better when its soil is kept lightly moist, but not waterlogged.

This is a fictional teaching example, not a general plant-care recommendation. Do not add botanical claims or species-specific advice without a source.

### SME-02-05 — Working definitions: make the editorial convention visible once

**Severity:** Minor conceptual framing  
**Locations:** Part 1 opening/orientation or an introductory note; DNAI-004, DNAI-005 and DNAI-007 narration.

“Data”, “information” and “knowledge” have different definitions and emphases across disciplines. The selected definitions are appropriate for this book's learning journey and are internally coherent. The charter already frames the work as a practical beginner mental model.

Add one short orientation sentence, rather than repeating caveats on three concept pages:

> In this book, we use practical working definitions of data, information and knowledge to build a consistent first understanding. Other fields may use these words in more specialised ways.

This protects against presenting a useful teaching convention as a universal philosophical or disciplinary settlement.

### SME-02-06 — Measurement recap: qualify the unit

**Severity:** Minor consistency  
**Location:** `book-pages/015-part-1-recap.md`.

**Current wording:** “Sometimes we measure an attribute using a defined method and unit.”

The concept page correctly says a unit is included where relevant. Keep that qualification in the recap:

> Sometimes we measure a quantity or attribute using a defined method and express the result with an appropriate unit.

This avoids suggesting that every observation or every measurement-like description must always be accompanied by a unit.

### SME-02-07 — Part 1 coverage-map opening: avoid implying data begins directly in reality

**Severity:** Editorial precision  
**Location:** `book-pages/002-part-1-coverage-map.md`.

**Current wording:** “Data does not begin as rows in a table or numbers on a screen. It begins with a world…”

The intended message is sound, but the wording can make it sound as though data arises directly from reality. The sequence teaches that observers notice selected aspects and those aspects may then be recorded.

**Recommended wording:**

> To understand data, begin with the world it is intended to represent—not with rows in a table or numbers on a screen. Things exist, events happen, and people notice selected aspects of what is happening.

This preserves the engaging opening while protecting the distinction between reality, observation and recorded representation.

### SME-02-08 — Part 2 preview: describe computer operation without anthropomorphic ambiguity

**Severity:** Editorial precision  
**Location:** `book-pages/016-part-2-preview.md`.

**Current wording:** “A computer cannot rely on human understanding alone.”

This is rhetorically understandable, but could imply computers possess or lack human-like understanding. The more useful bridge is that computers operate on digital representations according to instructions.

**Recommended wording:**

> Computers do not work with the world directly. They work with digital representations and carry out operations on them according to instructions.

Keep the rest of the preview high-level. Do not explain binary, hardware or programming here.

## 6. Part-level content verdicts

### Nine-Part Journey

The accompanying text gives an appropriate high-level account of the learning journey and correctly positions Part 1 as the foundation. The text does not list all nine Part titles; verify that the artwork itself uses the canonical titles from `KNOWLEDGE_ARCHITECTURE.md` during the later pixel-level visual audit. No textual factual correction is required in this SME pass.

### Part 1 coverage map

The four learning movements accurately summarise DNAI-001–012. The only proposed refinement is SME-02-07, to make clear that data represents selected aspects of reality rather than emerging directly from reality without observation and recording.

### Part 1 recap

The recap accurately synthesises all twelve concepts and preserves the key distinctions. Apply SME-02-06 to keep the measurement/unit wording consistent. Reuse of the coverage-map artwork is a visual-storytelling question, not a technical content defect; Role Audit 04 must determine whether the image supports recap/synthesis rather than simply repeating the opening.

### Part 2 preview

The transition is conceptually correct: Part 1 explains what data represents and how people interpret it; Part 2 asks how computers represent, store and process digital data. Apply SME-02-08 for greater precision without introducing Part 2 teaching prematurely.

## 7. Cross-concept boundary audit

| Boundary | Result | Evidence / safeguard |
|---|---|---|
| Reality vs observation vs measurement | **Pass** | Observation is selective; measurement is a defined process for obtaining a value. |
| Measurement vs entity/attribute/relationship | **Pass** | DNAI-002 uses height as an example; DNAI-003 owns the full conceptual model. |
| Conceptual description vs recorded data | **Pass** | DNAI-003 avoids database notation; DNAI-004 defines recorded representation. |
| Data vs information | **Pass** | DNAI-005 interprets selected record fields for a question without adding unsupported facts. |
| Information vs context and meaning | **Pass with watchpoint** | DNAI-005 needs context for interpretation; DNAI-006 owns the broader explanation of how circumstances shape meaning. |
| Information vs knowledge | **Pass** | DNAI-007 adds evidence, experience and existing understanding; it does not present an automatic conversion. |
| Type vs value vs unit | **Pass** | DNAI-008 separates roles and explicitly says not every value has a physical unit. |
| Representation vs format vs encoding | **Pass with teaching gap** | The definitions are separated, but encoding needs a tangible beginner example. |
| Expression vs organisation | **Pass** | DNAI-009 explains expression; DNAI-010 explains how content is organised. |
| Organisation vs metadata | **Pass** | DNAI-010 describes content organisation; DNAI-011 describes the resource. |
| Metadata vs schema vs semantics vs vocabulary | **Pass** | DNAI-012 assigns distinct questions to expected structure, meaning and shared terms. |
| Part 1 → Part 2 | **Pass** | Part 1 stops at conceptual representation and shared interpretation; computer implementation is deferred. |

## 8. External technical references checked

1. **BIPM/JCGM, International Vocabulary of Metrology (VIM), 2.1 — Measurement.** Defines measurement as experimentally obtaining quantity values reasonably attributable to a quantity; notes that measurement does not apply to nominal properties and presupposes an appropriate procedure and measuring system.  
   https://jcgm.bipm.org/vim/en/2.1.html

2. **BIPM/JCGM, VIM, 1.9 — Measurement unit.** Defines a unit as a real scalar quantity defined and adopted by convention, used to compare quantities of the same kind.  
   https://jcgm.bipm.org/vim/en/1.9.html

3. **ISO, ISO 8601 — Date and time format.** Confirms the year-month-day order YYYY-MM-DD as the unambiguous date representation.  
   https://www.iso.org/iso-8601-date-and-time-format.html

4. **ISO, ISO 8601-1:2019.** Specifies representations of Gregorian calendar dates and 24-hour-clock times as character strings for information interchange; its abstract explicitly says it does not address character encoding. This supports the Part 1 boundary between date representation/format and character encoding.  
   https://www.iso.org/standard/70907.html

The book should paraphrase these ideas in its own beginner language; do not reproduce standard text verbatim.

## 9. Decisions and non-changes

- **No critical or major technical defect identified.**
- The twelve-concept sequence remains unchanged.
- SME-02-01 through SME-02-08 are proposed refinements, not author-approved edits.
- No reader page, topic blueprint, narration, artwork, image version, approval state or publication status was modified.
- No artwork was generated or visually approved.
- The Part 1 narration drafts remain editorial drafts.
- The three approved Part-level artworks remain author-approved; this report does not certify their visual content or spelling because their pixels were not inspected in this role.
- Existing Pass 04 issue IDs T04-01–T04-06 remain historical; this report carries forward their unresolved substance under the new SME-02 issue IDs.

## 10. Exit decision and next gate

**Role Audit 02 — Data & AI Subject-Matter Expert: COMPLETE.**

**Result: PASS WITH TARGETED REFINEMENTS.** The technical foundation is sound enough to proceed to the next role. Resolve the proposed wording/example changes through author review before final publication copy is frozen.

**Next: Role Audit 03 — Beginner Educator / Instructional Designer.** Assess cognitive load, hidden prerequisites, example progression, reading difficulty, explanation depth, and whether the visual-note/narration pair can teach each idea to a reader with no prior technical knowledge. This next role should not silently implement the SME proposals; it should evaluate the learner impact and may prioritise them.

The author retains final approval of all proposed changes.

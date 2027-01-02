# Pass 03 — Representative Companion Narration Prototypes

**Project:** The Visual Handbook of Data & AI — From Data To Decisions  
**Scope:** DNAI-001 and DNAI-008  
**Branch:** `main`  
**Pass outcome:** COMPLETE — two prototypes drafted and critically evaluated; author review required  
**Date:** 2 January 2027  
**Governing standard:** [Companion Narration Editorial Standard](../COMPANION_NARRATION_STANDARD.md)

## 1. Objective and selection

This pass tests the Part 1 companion narration standard against two contrasting teaching challenges:

- **DNAI-001 — Reality, Events and Observations:** a foundational, low-jargon concept. The test is whether the narration can establish a clear mental model without restating every visual label or expanding into later concepts.
- **DNAI-008 — Data Types, Values and Units:** a denser concept with three related but distinct ideas. The test is whether the narration can explain the distinctions, handle non-measurement values and prevent common misconceptions without becoming a mini-lesson on programming or encoding.

These are the two concepts recommended at the end of Pass 02. The selection is retained.

## 2. Evidence reviewed

For both concepts, reviewed:
- The current published reader page and its existing narration.
- The canonical topic blueprint, including purpose, core teaching, examples, exclusions and approved visual intent.
- The historical Part 1 Pass 06 narration draft.
- The Companion Narration Editorial Standard v1.0.
- The selected-artwork paths and approval/version metadata in `assets/README.md`.

Selected artwork references:
- DNAI-001: `assets/reality-events-and-observations-v04.png`.
- DNAI-008: `assets/data-types-values-and-units-v03.png`.

**Visual evidence limitation:** the connected repository interface provided the asset register and image paths but did not expose the PNG pixels for direct inspection in this pass. The prototypes are therefore aligned to the approved visual intent recorded in the blueprints, not certified against the actual image composition, lettering or reading hierarchy. Direct image inspection remains a required gate in Pass 07. No claim of fresh image-level review or approval is made.

## 3. Comparative diagnosis

### DNAI-001

The current published narration is accurate and already has a strong three-part explanation and garden/rain example. The historical Pass 06 draft has a more immediate opening and a useful observer contrast. Both contain some explanation that could be made more economical.

The prototype combines the strengths:
- Starts with the familiar scene, but avoids inventorying every visible object.
- Defines the three ideas once, in plain language.
- Explains that observations are partial and may be mistaken.
- Preserves the important point that different perspectives do not make the underlying world different.
- Avoids measurement, recording, data, information and knowledge, in accordance with the blueprint.
- Keeps the next-page transition brief and optional.

### DNAI-008

The current published narration has a clear type/value/unit explanation and useful qualifications. The historical Pass 06 draft adds a stronger explanation of what a unit does, but its definition risks being more formal than a beginner needs. Both versions can make the distinction between the measured quantity and the written value more explicit.

The prototype:
- Uses the approved 24 cm plant-height example as the organising example.
- Separates type, value and unit by the question each answers.
- Explains the equivalent 24 cm and 0.24 m expressions.
- Distinguishes a measurement from text, Boolean and date examples.
- Clarifies that a number may be a count or identifier and need not have a physical unit.
- Explains numeric 24 versus text “24” without teaching encoding.
- Qualifies the examples as common teaching categories rather than a universal taxonomy.
- Leaves formats, representation, encoding, schemas and programming-language type systems to later concepts.

## 4. Prototype A — DNAI-001: Reality, Events and Observations

**Reader job:** Help the reader distinguish the world that exists, what happens in it and what an observer notices—without implying that observation creates reality or is complete.

### Proposed narration

Imagine two people standing in the same garden while it rains. One notices raindrops on a leaf. The other hears the rain hitting the roof. They are experiencing the same situation, but each is paying attention to a different part of it.

This helps us separate three connected ideas. **Reality** is the world as it exists, whether or not anyone notices it. An **event** is something that happens or changes in that world. An **observation** is an aspect of a thing, condition or event that someone notices.

An observation gives us a view of reality, not the whole of it. What we notice depends partly on where we are, what we pay attention to and what we are able to sense. We may also overlook something or misunderstand what we notice. Two people can therefore make different observations of the same situation without the underlying world being different.

Why begin here? Because any description of the world is selective. Before asking what someone has noticed, we should remember that the situation itself is larger than any one person's view of it.

**Remember:** Reality is what exists; events happen within it; observations are the parts someone notices.

**Optional transition:** Next, we look at how noticing something differs from measuring it.

### Editorial notes

- The scene supplies a concrete entry point; the text does not narrate every visual object.
- The three definitions are explicit and parallel.
- The qualification about differing perspectives prevents a common misconception.
- No later concept is taught prematurely.
- The optional transition is not part of the core explanation and may be omitted if page navigation already makes the sequence clear.

## 5. Prototype B — DNAI-008: Data Types, Values and Units

**Reader job:** Make type, value and unit distinct through one measured example, then show why not all values are measurements.

### Proposed narration

Consider a plant that is **24 centimetres tall**. The measurement contains three parts that answer different questions.

- **Type — Number:** What kind of value is it?
- **Value — 24:** Which particular value was recorded?
- **Unit — centimetres (cm):** In what unit is the measured length expressed?

The type tells us what kind of value we are dealing with. The value is the particular content. The unit gives a shared reference for expressing a measured quantity. A unit is important because a number alone may not tell us what has been measured.

For example, **24 cm** and **0.24 m** express the same length in different units. But **24 cm** and **24 m** do not describe the same length. Changing the unit changes how the quantity is expressed, not the length itself.

Not every value is a physical measurement. “Maple” is text, and “true” is a Boolean value. A date identifies a calendar day. A number may also be a count, score or identifier rather than a measured quantity. These values do not need units such as centimetres or kilograms.

Values can look alike but still be different kinds of thing. Numeric **24** and text **“24”** may appear identical on a page, but one is a number and the other is text. Different technologies may classify values in different ways, so these examples are common categories, not a universal type system.

**Remember:** Type tells us what kind; value tells us which one; unit tells us how a measured quantity is expressed.

**Optional transition:** Next, we look at how values and other content are represented and expressed.

### Editorial notes

- The approved 24 cm example carries the explanation from beginning to end.
- The conversion is mathematically correct: 24 cm = 0.24 m.
- The text distinguishes unit from type and value.
- Non-measurement examples prevent the misconception that every value is a number with a physical unit.
- The number/text contrast is conceptual; no encoding or storage mechanics are introduced.
- The closing takeaway reinforces the three-part distinction without introducing a new claim.

## 6. Prototype evaluation

| Evaluation criterion | DNAI-001 | DNAI-008 |
|---|---|---|
| Beginner entry | Strong: familiar scene, no prerequisites | Strong: concrete measurement before terminology |
| Core concept clarity | Three ideas are distinct | Three questions are answered separately |
| Explanatory depth | Partial observation and differing perspectives explained | Unit equivalence, non-measurement values and look-alike values explained |
| Example discipline | One continuous garden scene | One continuous plant-height example with small supporting contrasts |
| Concept boundaries | Avoids measurement and data concepts | Avoids formats, encoding, schemas and implementation details |
| Artwork complementarity | Designed to add perspective/limitations beyond the visual model | Designed to add qualifications and reasoning beyond the central 24 cm visual |
| Proportionality | Shorter treatment suits the foundational concept | Longer treatment justified by the greater number of distinctions |
| Status | Prototype draft; not author-approved | Prototype draft; not author-approved |

Word counts are intentionally not treated as targets. DNAI-001 is shorter because its teaching job is narrower. DNAI-008 requires more explanation to prevent multiple predictable misunderstandings.

## 7. Standard validation and refinements

The two prototypes support the editorial standard's central decisions:

1. **The non-binding word range is appropriate.** A simple concept should not be padded; a dense concept needs room for distinctions and qualifications.
2. **The six teaching responsibilities are useful as questions, not a template.** Both prototypes orient, explain, use examples, establish significance and qualify; transitions are optional.
3. **One main example is more effective than multiple unrelated examples.** Supporting contrasts should be introduced only when they resolve a likely misconception.
4. **A takeaway is useful only when it crystallises the idea.** It should not mechanically repeat a diagram label or paragraph.
5. **The narration should not explain the next concept.** A one-sentence bridge is enough where useful.
6. **Artwork alignment cannot be certified from the asset filename or approval register.** Direct inspection is mandatory in the later visual-alignment pass.

No change to Companion Narration Editorial Standard v1.0 is justified by these two prototypes. Its flexibility is working as intended. The standard remains unchanged.

## 8. Author-review questions

Please evaluate the prototypes for:
- Whether the voice feels right for the book: simple, natural and adult-friendly.
- Whether the text adds enough beyond the visual without becoming a conventional textbook explanation.
- Whether the depth of DNAI-008 feels proportionate to DNAI-001.
- Whether the optional transitions and “Remember” lines should remain.
- Whether any sentence feels too formal, repetitive or unnecessarily explanatory.

The prototypes are presented for author review. They are not yet approved copy.

## 9. Scope and non-changes

- Only DNAI-001 and DNAI-008 were prototyped.
- The other ten narrations were not drafted or changed in this pass.
- Existing reader pages and canonical topic blueprints were not modified.
- The historical Pass 06 draft package remains unchanged.
- Selected artwork, binary assets, versions, approval states and publication states remain unchanged.
- No new artwork was generated or revised.
- No layout, page count, print format or two-page spread decision was made.
- No narration has been integrated into the published reader pages.

## 10. Pass completion and handoff

**Pass 03 exit criteria:** two contrasting concepts selected; current published narration, canonical blueprint and historical draft compared; two prototype narrations produced; technical and beginner-facing distinctions evaluated; word-count flexibility tested; standard reviewed for required changes; author-review gate and non-changes documented. All criteria are met.

**Next:** Pass 04 — Part 1 Companion Narration Development (DNAI-001–DNAI-012).

After the author reviews these prototypes, use the accepted direction to develop/refine the complete twelve-concept narration set. Reuse the two prototypes as the starting copy for DNAI-001 and DNAI-008, incorporating any author feedback. Compare the existing reader-page copy and historical Pass 06 drafts for the remaining ten concepts; do not blindly replace stronger existing explanations. Present the full set for review before integration. The actual selected artwork must be made available for the later Pass 07 alignment audit.


---

## Author decision and expanded Part 1 scope — 2 January 2027

The author has reviewed the two representative prototypes and stated: **“Narration looks good to me.”** This is recorded as approval of the prototype direction and proposed narration copy for DNAI-001 and DNAI-008 as the starting text for the full Part 1 set. The two narrations are approved as editorial content for the next development pass; they are not yet integrated into the canonical published reader pages. Integration remains subject to the full-set review, artwork-alignment audit and explicit page-integration gate.

The author also requested that narration cover the other related Part 1 reader pages, not only the twelve concept pages.

### Confirmed expanded scope for Pass 04

The reader-facing Part 1 sequence contains **16 Markdown reader pages**:

**Twelve concept pages in `pages/`:**
- `pages/001_reality-events-and-observations.md` through `pages/012_schemas-semantics-and-vocabularies.md`.

**Four Part 1 sequence pages in `book-pages/`:**
- `book-pages/001-nine-part-series-map.md` — whole-book orientation used at the start of the Part 1 reader journey.
- `book-pages/002-part-1-coverage-map.md` — Part 1 scope and four-movement orientation.
- `book-pages/015-part-1-recap.md` — synthesis of the Part 1 learning journey.
- `book-pages/016-part-2-preview.md` — transition from Part 1 into Part 2.

The author-approved source documents `parts/part-01-overview.md` and `parts/part-01-recap.md` are additional editorial inputs for the overview and recap. They are **not extra reader pages to duplicate**. Pass 04 must compare these source documents with the corresponding reader-facing `book-pages/` copy, preserve their approved substance and resolve overlap deliberately. Do not create duplicate pages or a second narration repository.

### Editorial treatment

- Concept pages retain the established companion-narration approach.
- The series map, coverage map, recap and preview each have a different reader job; their copy should be refined for that purpose, not forced into the concept-page template or word range.
- A page may need only a concise orientation, caption-like explanation or transition rather than a full concept narration.
- Existing artwork, paths, page IDs, navigation, publication states and approved source documents remain protected until their respective approval gates.
- All sixteen reader-facing Markdown pages are the expanded Part 1 narration-development scope. The final approved text remains in each page's existing canonical location.

**Next:** Pass 04 — Part 1 Companion Narration Development (12 concept pages + 4 Part 1 sequence pages). Reuse the approved DNAI-001 and DNAI-008 prototypes; develop/refine the other ten concept narrations; and review/refine the four related Part 1 sequence pages using the approved `parts/` source documents. Present the complete sixteen-page content set for author review before changing any canonical reader page.

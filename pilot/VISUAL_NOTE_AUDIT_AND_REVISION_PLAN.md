# Visual note audit and revision plan

**Project:** The Visual Handbook of Data & AI  
**Audit scope:** First eight concepts, all uploaded visual-note variants, and the current cover direction  
**Decision date:** 26 December 2026  
**Purpose:** Convert the visual review into a repeatable production and revision workflow.

> **Historical audit record.** The recommendations below describe the state and decisions on 26 December 2026. The first-eight image revisions and reader pages have since been completed. Use the current selected-asset table below, `assets/README.md`, the Project Bible and the Visual Production Plan for current instructions. Do not treat the original four-image batch as still pending.

## Current state reconciliation — 27 December 2026

All eight opening concepts now have author-approved visual notes and published companion pages. The selected assets are:

| Topic | Current selected asset | Current state |
|---|---|---|
| DNAI-001 | `reality-events-and-observations-v03.png` | Uploaded and author-approved; earlier versions preserved |
| DNAI-002 | `observation-and-measurement-v01.png` | Retained unchanged; author-approved |
| DNAI-003 | `entities-attributes-and-relationships-v02.png` | Uploaded and author-approved; v01 preserved |
| DNAI-004 | `data-v01.png` | Retained unchanged; author-approved |
| DNAI-005 | `information-v02.png` | Selected and author-approved; v01 preserved |
| DNAI-006 | `context-and-meaning-v02.png` | Selected and author-approved; v01 preserved |
| DNAI-007 | `knowledge-v02.png` | Uploaded and author-approved; v01 preserved |
| DNAI-008 | `data-types-values-and-units-v02.png` | Uploaded and author-approved; v01 preserved |

The corresponding published pages embed these versions. The four revised visual notes originally identified for DNAI-001, DNAI-003, DNAI-007 and DNAI-008 have been uploaded and selected. No further image generation for the opening eight is pending under this audit.


## 1. Executive decisions

The book's learning architecture, concept order, one-concept-per-page model, hand-drawn educator's-notebook identity, landscape format and separation between topic blueprints, reader pages and approved assets remain unchanged.

The audit identifies an editorial improvement, not a new art direction:

**The visual note establishes the central mental model. The companion reader page carries nuance, qualifications, additional examples and depth.**

Do not force every useful sentence from a blueprint onto the image. Do not remove a necessary qualification merely to hit a word count. The image should be understandable quickly, while remaining technically accurate.

### Audit verdicts

| Concept | Preferred asset / status | Decision |
|---|---|---|
| DNAI-001 — Reality, Events and Observations | v02 base → v03 approved brief | Retain v02's composition and add the single annotation: “Different observers may notice different aspects.” The v03 text brief is approved; v01 and v02 remain preserved. |
| DNAI-002 — Observation and Measurement | v01 | Keep unchanged. Strong distinction, example and legibility. |
| DNAI-003 — Entities, Attributes and Relationships | v01 | Revise composition: retain the library scene, three entities, one attribute each and two labelled relationships; remove duplicate explanatory/diagram regions. |
| DNAI-004 — Data | v01 | Keep unchanged. Current benchmark for clarity, content and visual restraint. |
| DNAI-005 — Information | v02 | Prefer v02. It improves title hierarchy and the question-to-interpretation flow. Check transaction-field legibility at normal page size. |
| DNAI-006 — Context and Meaning | v02 | Prefer v02. The two BANK settings communicate context efficiently; retain the caution that context guides but does not guarantee interpretation. |
| DNAI-007 — Knowledge | v01 | Regenerate. Simplify around the gardener's learning journey; remove the repeated ambiguity example and redundant side panels. Correct all text artefacts. |
| DNAI-008 — Data Types, Values and Units | v01 | Regenerate. Centre the page on the 24 cm example; simplify supporting examples and restore exact identity text. |

The cover asset `assets/data-ai-handbook-cover-v01.png` is a promising visual direction, not a locked final cover. Confirm final book title and subtitle before final cover production.

**Asset approval rule remains in force:** correctly named PNGs manually uploaded to `assets/` are author-approved. The audit's preferred-version recommendations do not silently revoke that approval. Keep existing variants; do not delete or overwrite them. A newly revised image receives the next available version number and is added only after author approval.

## 2. Step-by-step production and revision plan

### Phase 1 — Lock the editorial standard

1. Keep `KNOWLEDGE_ARCHITECTURE.md` as the single Table of Contents and learning map.
2. Keep each topic blueprint as the source of truth for definitions, examples, claims, limits and scope boundaries.
3. Keep one worthwhile concept per visual note and one reader-facing Markdown page per concept.
4. Apply the visual-note / companion-page division: image for the central idea and essential explanation; reader page for deeper nuance.
5. Preserve the established hand-drawn style, warm paper, restrained pastel palette, natural linework, hand lettering, adult-friendly tone and 16:9 landscape format.
6. Keep composition flexible. Consistency comes from identity and craft, not identical panels or layouts.

### Phase 2 — Revise the first eight concept notes in a controlled order

Work in this order to strengthen the opening sequence and avoid unnecessary image generation:

1. **DNAI-001:** select v02 as the preferred existing composition. If revising, add only the concise point that two observers may notice different aspects of the same situation. Do not restore v01's density.
2. **DNAI-002:** retain v01 unchanged.
3. **DNAI-003:** use the approved v02 composition brief. One coherent library scene; Reader, Book and Library; one attribute per entity; two labelled relationships. Remove duplicate diagrams and repeated explanatory panels.
4. **DNAI-004:** retain v01 unchanged and use it as the primary visual benchmark.
5. **DNAI-005:** select v02. Check the transaction fields and the distinction between the record, question and interpretation remain readable.
6. **DNAI-006:** select v02. Keep the two BANK contexts and the short context/meaning distinction. Do not reintroduce the optional 12 example unless a future review identifies a genuine gap.
7. **DNAI-007:** use the approved v02 brief around one gardener's learning journey: information about dry soil/drooping leaves → checking evidence and drawing on experience → a practical, conditional understanding of the plant. Keep explicit/tacit nuance in the companion page; no garbled or pseudo-text is acceptable.
8. **DNAI-008:** use the approved v02 brief centred on one enlarged plant-height measurement: Type = Number; Value = 24; Unit = cm. Retain 24 cm = 0.24 m, three small non-measurement examples and the reminder that not every value has a physical unit. Remove the full notebook table and redundant callouts.

### Phase 3 — Text-first approval before image generation

For each item marked revise or regenerate:

1. Re-read the topic blueprint and the immediately previous and next blueprints.
2. Write a compact composition brief before generating anything.
3. State the exact title, exact part/ID label, central message, primary example, reading path, essential labels, takeaway and explicit omissions.
4. Check that the brief does not reteach the previous concept or introduce a later concept prematurely.
5. Review the brief against the quality gates in `PROJECT_BIBLE.md` and `templates/VISUAL_NOTE_PROMPT.md`.
6. Approve the text brief before spending an image generation.
7. Generate one final image only. Do not create exploratory variations.

### Phase 4 — Image inspection and approval

Inspect every candidate:
- At full resolution for factual accuracy, spelling, text artefacts and legibility.
- At normal page size for comfortable reading.
- As a thumbnail for immediate comprehension, title hierarchy and visual dominance.
- Beside its previous and next concept to check sequence, overlap and visual consistency.

If wording is malformed, correct it before approval; do not accept pseudo-text. If a small annotation is unreadable, remove or simplify it rather than shrinking it. If the page is dense, remove secondary content before reducing text size.

Only after author approval should the revised PNG be uploaded to `assets/` under the next version number and embedded in its reader page. Update the topic blueprint's status and planned asset path consistently. Preserve older variants.

### Phase 5 — Close the loop

1. Update the relevant reader page to display the selected approved asset.
2. Check TOC, previous and next navigation.
3. Update the topic blueprint with the selected version, review decision and status.
4. Update README and this handoff only when the overall project status changes.
5. Review the opening sequence DNAI-001 to DNAI-008 together before declaring the Part 1 visual pilot complete.

## 3. Shared quality gates

A visual note passes only when all essential gates pass:

### Identity
- Exact part/series label and zero-padded topic ID, as specified by the topic blueprint and approved part convention.
- Full exact topic title, prominent and clearly the largest text.
- No invented or shortened title; no decorative subtitle unless approved by the blueprint.

### Teaching
- One central concept is immediately understandable to a beginner.
- The main illustration teaches the concept rather than merely decorating it.
- The primary example and all values/labels match the blueprint.
- Important limitations are not contradicted or lost.
- No unsupported claims and no premature teaching of adjacent topics.

### Composition
- One dominant visual idea and one clear reading path.
- Usually two to four purposeful supporting annotations; fewer are welcome.
- One memorable takeaway.
- Neither unfinished nor overcrowded.
- No duplicate explanations, decorative filler or competing focal points.
- The image and companion page have complementary jobs.

### Legibility and craft
- Text is spelled correctly and readable at normal page size.
- No pseudo-text, garbled labels or invented lettering presented as factual wording.
- Strong contrast, comfortable spacing and safe margins.
- Warm paper, hand-drawn pencil/fineliner, restrained pastel colour and coherent lettering.
- Landscape PNG at exactly 16:9.

### Sequence and publication
- Reviewed alongside the previous and next concepts.
- Reader page embeds the correct approved asset.
- Navigation to TOC, previous and next concept works.
- Only approved assets are published in `assets/`.

**Word-count guidance:** roughly 40–70 meaningful words excluding title and ID can be a useful starting point, not a quota or pass/fail test. Conceptual clarity, accuracy and legibility take priority.

## 4. What must not change

- The nine-part learning architecture and its concept order.
- The first-principles progression from reality to data, intelligence and AI.
- One worthwhile concept per sketch-note page.
- Topic blueprints as the content authority.
- The companion Markdown page for each concept, with image and navigation.
- The shared hand-drawn visual identity and 16:9 landscape format.
- Flexible, concept-led composition; no rigid universal layout.
- The author-approval rule for correctly named manual uploads.
- The root-level separation of `topics/`, `pages/` and `assets/`.
- Direct commits to `main`; avoid unnecessary branches, folders and process documents.

## 5. Historical open decision — resolved

At the time of this audit, the Part 2 label convention had not yet been confirmed. The author subsequently confirmed `COMPUTERS & SOFTWARE • DNAI-XXX` in Pass 6, and it is now recorded in `PROJECT_BIBLE.md`. This is a historical decision trace, not an open blocker.

## 6. Immediate next actions at the time of the original audit (historical; completed)

The original next actions were to finish the revised briefs, generate the four selected revisions and then review the opening sequence together. Those actions have since been completed. The current selected versions are listed in the reconciliation table above and in `assets/README.md`.


## 7. Opening sequence text approval — DNAI-001 to DNAI-008

**Editorial decision:** The opening eight concepts have been reviewed together on 26 December 2026. The text briefs are approved for the next image-production stage, subject to the concept-specific gates above. Approval of text does not approve any newly generated image; each candidate must still pass visual inspection and author approval.

### Sequence and teaching hand-offs

| Concept | Teaching responsibility | Sequence check |
|---|---|---|
| DNAI-001 — Reality, Events and Observations | The world exists; events happen; observers notice aspects. | Establishes the world independently of any one observer. The approved v03 annotation restores the point that observers may notice different aspects without implying different realities. |
| DNAI-002 — Observation and Measurement | Noticing versus determining a value for an attribute by a method and unit. | Builds directly on observation. Its 24 cm example introduces measurement without turning into a data-types lesson. Keep v01 unchanged. |
| DNAI-003 — Entities, Attributes and Relationships | Identify the things, their characteristics and their connections. | Moves from noticing a situation to describing what is in it. The library scene remains distinct from measurement and database modelling. |
| DNAI-004 — Data | Recorded representations of values, observations, events or states. | Explains how selected aspects are recorded; it must not drift into interpretation. Keep v01 unchanged and use it as the visual benchmark. |
| DNAI-005 — Information | Data interpreted in context to address a question or purpose. | Reuses the transaction record and adds a question-led interpretation. It must not claim more than the record supports. Prefer v02; retain its context/evidence distinction. |
| DNAI-006 — Context and Meaning | Surrounding circumstances guide what a representation signifies. | Deepens the role of context without repeating DNAI-005's information definition. The BANK scenes are sufficient; do not add the optional “12” example. Prefer v02. |
| DNAI-007 — Knowledge | Information connected with evidence, experience and existing understanding, open to checking and revision. | Moves beyond interpretation to a practical, conditional understanding. The gardener story must not imply information automatically becomes knowledge or experience is infallible. |
| DNAI-008 — Data Types, Values and Units | Type, value and unit answer different questions. | Formalises a distinction first encountered lightly in DNAI-002. Reusing 24 cm is intentional reinforcement: DNAI-002 teaches measurement; DNAI-008 teaches how to classify and express its result. |

### Cross-sequence decisions

- **Reality and observation stay separate from representation.** DNAI-001 ends with what observers notice; DNAI-002 explores measurement; neither should introduce recorded data.
- **Description precedes recording.** DNAI-003 names entities, attributes and relationships; DNAI-004 explains recorded representations. Keep database structures out of DNAI-003.
- **Recording precedes interpretation.** DNAI-004 must not teach information; DNAI-005 must show what interpretation adds without inventing facts.
- **Information and context are related but not interchangeable.** DNAI-005 teaches interpretation for a question; DNAI-006 isolates how surrounding circumstances shape meaning.
- **Knowledge is a further step, not a synonym for information.** DNAI-007's evidence-and-experience stage and conditional plant-care statement make that progression visible; uncertainty remains explicit.
- **Type, value and unit are formalised after their earlier use.** DNAI-002 may use attribute/value/unit as a simple measurement example; DNAI-008 owns the explicit distinction. Reusing 24 cm creates continuity rather than a duplicate lesson.
- **Companion pages carry qualifications.** Keep nuanced limitations and secondary examples in reader-facing text rather than crowding the visual notes.

### Final selected-asset disposition

| Concept | Current selected image |
|---|---|
| DNAI-001 | `reality-events-and-observations-v03.png` |
| DNAI-002 | `observation-and-measurement-v01.png` |
| DNAI-003 | `entities-attributes-and-relationships-v02.png` |
| DNAI-004 | `data-v01.png` |
| DNAI-005 | `information-v02.png` |
| DNAI-006 | `context-and-meaning-v02.png` |
| DNAI-007 | `knowledge-v02.png` |
| DNAI-008 | `data-types-values-and-units-v02.png` |

All eight are author-approved and embedded in their published reader pages. Earlier versions remain preserved.

# Part 1 — Artwork and Visual Teaching Audit

**Pass:** 07 — Artwork and Visual Teaching Audit  
**Date:** 31 December 2026  
**Book:** The Visual Handbook of Data & AI  
**Part:** Part 1 — Understanding the World and Data  
**Author:** Ankit Rathi  
**Brand:** FROM DATA TO DECISIONS  
**Branch:** main  
**Status:** Documentary teaching/brief audit complete; fresh pixel-level review not reviewable because the repository connector did not expose PNG image content for visual inspection.  
**Governing inputs:** Part 1 Publication Charter; Knowledge Architecture; Project Bible / VISUAL-IDENTITY v1.1; Visual Reference Standard / VISUAL-REFERENCE-LOCK v1.2; Visual Acceptance and Drift-Control Rubric; Passes 04–06; current selected-artwork register; twelve published Part 1 reader pages; Pass 06 draft package.

---

## 1. Executive outcome

Pass 07 completed the evidence that could be reliably established from the live repository:

1. Reconciled the twelve currently selected Part 1 artwork paths against the live asset register and the image references embedded in all twelve published reader pages.
2. Confirmed that the twelve selected assets remain author-approved and that no candidate, old version or unrelated artwork has been substituted.
3. Audited the intended teaching responsibility of each concept visual against the locked learning architecture, published reader-page explanation and Pass 06 companion-narration draft.
4. Identified concept-specific visual watchpoints to use in the later image-level review.
5. Prepared five separate Part-level visual briefs: the cover, nine-Part series map, Part 1 coverage map, Part 1 recap visual and Part 2 preview visual. Also prepared the visual/layout guidance for the how-to-use orientation.
6. Preserved all artwork, selected versions, author-approval states, reader pages and publication states.

**Important limitation:** a fresh image-level comparison could not be performed. The GitHub connector returned the PNG inventory and binary metadata, but did not expose the PNG pixels in a usable visual-inspection channel. Attempts to retrieve image bytes through the connector did not yield a usable rendered image. Consequently, this report does not claim to have compared the twelve images with DNAI-002 at full resolution, normal reading size or thumbnail. Per the governing rubric, those images are **NOT REVIEWABLE for fresh pixel-level QA in this pass**. This does not revoke or downgrade the author's existing approvals.

No artwork was generated, edited, replaced, selected, newly approved or released.

## 2. Repository and approval reconciliation

The live asset register and published reader-page frontmatter/embed references agree on these selected assets:

| Concept | Current selected artwork | Reader-page image reference | Repository disposition |
|---|---|---|---|
| DNAI-001 — Reality, Events and Observations | `assets/reality-events-and-observations-v04.png` | Matches selected asset | Author-approved; selected |
| DNAI-002 — Observation and Measurement | `assets/observation-and-measurement-v02.png` | Matches selected asset | Author-approved; selected; locked master |
| DNAI-003 — Entities, Attributes and Relationships | `assets/entities-attributes-and-relationships-v03.png` | Matches selected asset | Author-approved; selected |
| DNAI-004 — Data | `assets/data-v02.png` | Matches selected asset | Author-approved; selected |
| DNAI-005 — Information | `assets/information-v03.png` | Matches selected asset | Author-approved; selected |
| DNAI-006 — Context and Meaning | `assets/context-and-meaning-v03.png` | Matches selected asset | Author-approved; selected |
| DNAI-007 — Knowledge | `assets/knowledge-v03.png` | Matches selected asset | Author-approved; selected |
| DNAI-008 — Data Types, Values and Units | `assets/data-types-values-and-units-v03.png` | Matches selected asset | Author-approved; selected |
| DNAI-009 — Representation, Formats and Encoding | `assets/representation-formats-and-encoding-v02.png` | Matches selected asset | Author-approved; selected |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | `assets/structured-semi-structured-and-unstructured-data-v02.png` | Matches selected asset | Author-approved; selected |
| DNAI-011 — Metadata | `assets/metadata-v02.png` | Matches selected asset | Author-approved; selected |
| DNAI-012 — Schemas, Semantics and Vocabularies | `assets/schemas-semantics-and-vocabularies-v01.png` | Matches selected asset | Author-approved; selected |

The selected version register, not an older historical audit table, is the authority for the current selected versions. Earlier versions remain preserved. The Part 1 reader pages remain published and continue to carry their existing author-approved visual status.

### 2.1 Reference master

The required master remains:

- **DNAI-002 — Observation and Measurement**
- `assets/observation-and-measurement-v02.png`
- Immutable commit: `a2ad8facc687ca5826ad94e05d26596d68bfe69a`
- Git blob SHA-1: `af71f4889f0915c73d85a17c76d7fa67677f65d5`

The master lock is unchanged. The other six images in the foundational reference set remain secondary exemplars, not alternative master authorities. No new image-generation session was initiated, so no claim is made that the master was supplied to a generator.

### 2.2 What repository evidence proves—and what it does not

The audit establishes asset existence, canonical filename, selected-version status, page-reference consistency and prior author-approval status. It does **not** establish the current image's exact lettering, title spelling, diagram direction, semantic relationships, safe margins, visual hierarchy, pixel quality, legibility at print size or visual similarity to the master. Those require direct inspection of the actual image.

No automated checksum, image-dimension or PNG-decoding result is presented as a substitute for visual review. No missing or inconsistent Part 1 asset path was identified in the selected register/page references checked.

## 3. Visual teaching audit — twelve concept units

This is a **teaching-responsibility and narration-complementarity audit**, not a pixel-level score. The visual responsibility describes what the selected note must make immediately understandable. The watchpoint is what a later image reviewer must verify in the actual artwork.

| Concept | Primary visual teaching responsibility | Narration's complementary role | Image-level watchpoint for the later review |
|---|---|---|---|
| **DNAI-001 — Reality, Events and Observations** | Establish the distinction between the world, what happens in it and what an observer notices. | Add perspective, selective attention and the limitation that observations are partial. | Ensure the visual does not imply that reality is created by observation, or that every event is necessarily observed. Avoid a rigid three-step causal pipeline. |
| **DNAI-002 — Observation and Measurement** | Show observation as broad and measurement as a defined method for determining a value for a selected attribute. | Explain method, quantity/attribute, unit, consistency and possible error; retain qualitative observations. | Check that measurement is not reduced to “putting a number on anything”; verify any units, scale, starting point and comparison. This is the identity master as well as a teaching page. |
| **DNAI-003 — Entities, Attributes and Relationships** | Make things/concepts, their characteristics and the connections between them distinct and tangible. | Explain that entity selection depends on purpose and that entities need not be physical objects. | Check that attributes attach to the correct entity and relationships connect the intended entities. Avoid making this look like a technical database schema lesson. |
| **DNAI-004 — Data** | Communicate data as a recorded representation of selected values, observations, events or states—not the reality itself. | Explain selection, omission, recording purpose and the limits of a record. | Ensure the visual does not equate data only with numbers, tables or raw/unprocessed facts. The record must remain distinct from the event/object represented. |
| **DNAI-005 — Information** | Show recorded data interpreted for a question or purpose. | Walk through the transaction example and make the evidence boundary explicit: what the record supports versus what it does not establish. | Ensure information is not shown as merely “more data”, a chart, or an automatic transformation that guarantees truth. The question/purpose should be visible in the logic. |
| **DNAI-006 — Context and Meaning** | Show how the same expression/value can signify different things in different circumstances. | Explain context as the surrounding situation and clarify that plausible interpretation is not proof. | The contrast must be genuinely the same expression/value under different contexts. Avoid implying context licenses arbitrary interpretation. |
| **DNAI-007 — Knowledge** | Communicate organised understanding developed by connecting information with evidence, experience and prior understanding. | Add the plant-care example, its plant-specific qualification and the need to revise understanding when conditions/evidence change. | Avoid a deterministic “data → information → knowledge” conveyor belt, a certainty badge or the implication that experience alone proves a rule. |
| **DNAI-008 — Data Types, Values and Units** | Make type, particular value and unit answer three different questions. | Use 24 cm; contrast text “24” with numeric 24; explain that not every value has a physical unit. | Check the value/type/unit assignments carefully. A unit must not be presented as a property of every data value; do not imply a single universal type system. |
| **DNAI-009 — Representation, Formats and Encoding** | Separate the content being expressed from its representation, organising conventions and encoding rules. | Use the same date in different written forms; explain ambiguity and keep implementation mechanics for Part 2. | Ensure the three terms are distinguishable rather than used as synonyms. Any date example must preserve the same date and make ambiguity clear. |
| **DNAI-010 — Structured, Semi-Structured and Unstructured Data** | Compare different degrees/forms of explicit organisation while keeping the subject/content comparable. | Use the Maple plant examples; explain that unstructured content can still have rich internal structure and meaning. | Check that the categories concern organisation—not quality, usefulness or presence/absence of meaning. Avoid presenting the categories as perfectly rigid or mutually exclusive in all real systems. |
| **DNAI-011 — Metadata** | Make the distinction between a resource/content and information describing that resource tangible. | Use the photograph example; explain find/understand/use and the limits of incomplete or incorrect metadata. | Ensure metadata labels describe the photograph/resource rather than becoming a second version of the content. Do not imply metadata proves provenance, truth or accuracy. |
| **DNAI-012 — Schemas, Semantics and Vocabularies** | Make expected structure, intended meaning and shared terms three related but distinct agreements. | Explain the two-team plant record example and the danger of assuming similar field names mean identical concepts. | The three questions must remain visibly distinct: expected shape, what elements mean, and agreed terms. Do not collapse all three into “data standards”. |

### 3.1 Cross-page visual continuity

The twelve notes should read as one coherent educational publication, not twelve copies of one composition. The intended continuity is in the shared visual identity—warm paper, confident hand-lettering, organic pencil/fineliner linework, restrained pastel palette, readable hierarchy, meaningful illustration, breathing room and the exact brand/title treatment.

The concept-specific composition should vary where the teaching demands it:
- contrasts and paired scenes for DNAI-001/002 and DNAI-005/006;
- connected entities for DNAI-003;
- a record/representation metaphor for DNAI-004;
- an evidence-and-understanding relationship for DNAI-007;
- a clear three-way distinction for DNAI-008/009/012;
- comparable forms for DNAI-010;
- a resource with descriptive annotations for DNAI-011.

Do not force identical panel counts, layout grids, visual metaphors, character use or reading direction. Mechanical similarity to the master is not the goal; recognisable identity and accurate teaching are.

### 3.2 Narration and artwork pairing risks

The Pass 06 narration package adds depth beyond the visual note. The highest-risk pairs to test in Pass 08 and the eventual visual inspection are:

1. **DNAI-005 and DNAI-006:** avoid repeating the same “data in context” explanation. DNAI-005 is interpretation for a question; DNAI-006 examines how circumstances shape meaning.
2. **DNAI-007:** keep the garden example explicitly specific to the plant and open to revision; do not visually overstate a universal care rule.
3. **DNAI-008 and DNAI-009:** protect type/value/unit versus representation/format/encoding. A single crowded diagram could collapse these distinctions.
4. **DNAI-010–012:** protect organisation versus metadata versus schema/semantics/vocabulary. The final three pages need a clear progression without suggesting that the terms are interchangeable.
5. **DNAI-004–007:** avoid a simplistic, inevitable pipeline from reality to data to information to knowledge. The reader should understand a set of related but qualified ideas, not a guarantee of truth or certainty.

### 3.3 Current acceptance disposition

| Evidence dimension | Pass 07 result |
|---|---|
| Asset identity and selected version | Reconciled for all 12 |
| Reader-page image path | Reconciled for all 12 |
| Existing author approval | Preserved for all 12 |
| Teaching responsibility and concept boundaries | Audited against architecture and reader/narration text |
| Narration complementarity | Audited at brief/content level |
| Exact spelling, labels, arrows, values and units inside PNGs | Not reviewable in this pass |
| DNAI-002 master comparison at full resolution | Not reviewable in this pass |
| Intended reading-size legibility | Not reviewable in this pass |
| Thumbnail recognition and visual sequence | Not reviewable in this pass |
| Print-safe margins, resolution and proof | Not assessed; deferred to production/proof stages |

**No rubric score or APPROVE / MINOR CORRECTION / REVISE / REJECT decision is assigned to any of the twelve images in this pass.** The rubric requires direct access to the candidate and master. Assigning numerical scores without that evidence would be misleading.

## 4. Part-level visual briefs

These are production briefs for author review and later design/generation planning. They are not artwork, final copy approval, layout approval or generation authorisation. The five assets have different jobs and must remain distinct.

### 4.1 BM-COVER-01 — Part 1 front cover

**Purpose:** Give Part 1 a recognisable identity and communicate its promise: understanding the world and how selected aspects of it become data that people can interpret.

**Required reader-facing wording:**
- *The Visual Handbook of Data & AI*
- *Part 1 — Understanding the World and Data*
- Author: **Ankit Rathi**
- Brand: **FROM DATA TO DECISIONS**

Use the final typography hierarchy and punctuation consistently at design time. Do not add an invented subtitle, edition claim, publisher, ISBN, endorsement or publication date.

**Visual concept:** An original, coherent hand-drawn scene that moves from an observable everyday world (for example, a garden or familiar environment) through noticing/describing/recording towards interpretation. It should suggest the Part's intellectual journey without becoming a literal 12-step flowchart. A few carefully chosen visual motifs may connect the scene; avoid generic AI imagery such as robot heads, glowing brains, circuit-board backgrounds or floating dashboards.

**Style:** Retain the warm-paper, pencil/fineliner, restrained-colour and educator's-notebook sensibility. The cover can be more expressive and composed than an individual concept note, but must feel like the same publication family and remain adult, clear and distinctive at thumbnail size.

**Composition guidance:** Establish one dominant visual idea, a strong title hierarchy and quiet space for exact text. Do not cram all twelve concept titles onto the cover. Do not use DNAI IDs, internal Part codes or page metadata as artwork decoration.

**Dependencies / open decisions:** Final trim, orientation, cover wrap, spine width, bleed, safe area, back-cover treatment and printer/publisher requirements remain deferred until Passes 08–10 and supplier evidence. The existing `data-ai-handbook-cover-v01.png` is only an exploration; it was not visually inspected in this pass and is not approved by this brief.

**Acceptance questions:** Is the title readable at thumbnail? Does the cover communicate the actual Part 1 promise rather than generic “AI”? Does it belong to the same visual world as DNAI-002? Is the text exact and free of unverified publication claims?

### 4.2 BM-FRONT-10 — Nine-Part series map

**Purpose:** Orient the reader within the whole nine-Part journey and show where Part 1 sits. It is a series-level map, not a detailed contents page and not a lesson about later Parts.

**Canonical Parts and concise scope:**
1. **Understanding the world and data** — describe the world, record selected details and interpret them.
2. **Understanding computers and software** — the digital foundations that represent, store and process data.
3. **Working with data** — acquire, prepare, transform, query and work with data.
4. **Organising data** — structure, model, manage and govern data.
5. **Learning from data** — use mathematics, statistics and analytical reasoning to learn from evidence.
6. **Machine learning** — learn patterns from data and evaluate predictive systems.
7. **Generative AI** — understand models that generate content and the ideas behind their use.
8. **Agents and AI applications** — connect models, tools and workflows into useful applications and agentic systems.
9. **Trustworthy data and AI** — address quality, risk, privacy, security, responsibility and trust.

These are orientation-level descriptions, not replacement Part titles or detailed curricula. Reconfirm wording against the canonical architecture during final design.

**Visual concept:** One clear nine-stage route or landscape. Highlight Part 1 as the reader's current location; show Parts 2–9 as the onward journey. The route can feel connected, but must not imply that every topic is a strict prerequisite for every later topic or that progress is automatic.

**Composition guidance:** Use a single readable map with nine distinct, ordered stops and concise labels. The visual should work at the intended page size and remain understandable when reduced. Do not turn it into nine miniature infographics. Avoid excessive technical icons and explanatory text. Keep the Part 1 highlight clear without making later Parts visually dominant.

**Boundary:** This map answers “Where does this Part sit in the book?” It does not explain the twelve concepts of Part 1, recap their relationships or preview the mechanics of Part 2 in detail.

**Acceptance questions:** Are all nine Parts present and correctly ordered/titled? Is Part 1 unmistakably highlighted? Can a beginner understand the overall journey quickly? Are later Parts described without unsupported detail?

### 4.3 BM-PART1-01 — Part 1 coverage map

**Purpose:** Show what the reader will learn in this Part and how the twelve concepts build across four learning movements.

**Canonical four movements:**
1. **Understand the world** — DNAI-001–003: reality, events, observations, measurement, entities, attributes and relationships.
2. **Understand records and meaning** — DNAI-004–007: data, information, context and meaning, knowledge.
3. **Understand values and expression** — DNAI-008–009: data types, values, units, representation, formats and encoding.
4. **Understand organisation and shared interpretation** — DNAI-010–012: structuredness, metadata, schemas, semantics and vocabularies.

**Visual concept:** A four-movement learning landscape with twelve clearly represented concept stops grouped into the correct movement. The reader should see the progression from describing the world, through recording and interpreting, to expressing/organising data and supporting shared interpretation.

**Composition guidance:** Prefer four strong zones or connected movements with concise concept labels. Show relationships and progression without turning the sequence into a deterministic pipeline. Include a clear start and finish and a restrained “what you will be able to do” outcome. Keep full concept titles available in nearby text or contents if fitting all twelve titles would make the visual unreadable.

**Boundary:** This map answers “What does Part 1 cover, and how is it organised?” It is not the nine-Part series map, the detailed recap or a second copy of the table of contents.

**Acceptance questions:** Are all twelve concepts represented exactly once and in order? Are the four movement groupings correct? Are the boundaries between data/information/knowledge, type/value/unit, expression/organisation and metadata/schema/semantics/vocabulary visible? Does the map avoid suggesting that a record becomes true merely by moving through stages?

### 4.4 BM-PART1-02 — Part 1 recap visual

**Purpose:** Consolidate the mental model the reader should retain after completing all twelve concepts. This is a synthesis, not a miniature reproduction of all twelve pages.

**Core message:** **Data is a representation of selected aspects of the world—not the world itself.** Understanding data responsibly requires knowing what was noticed and described, what was recorded, what values and forms represent, how content is organised, and what context/definitions are needed to interpret it.

**Visual concept:** A compact synthesis organised around the central message and the four learning movements. Use a central representation/interpretation relationship with the four groups as supporting lenses, or another composition that makes the same relationships clear. Keep the visual selective: a few key distinctions are more valuable than twelve tiny diagrams.

**Must preserve these distinctions:**
- observation is broader than measurement;
- entities/things, attributes/characteristics and relationships/connections;
- reality is not the same as its recorded representation;
- data is not automatically information;
- interpretation for a question differs from broader context shaping meaning;
- knowledge is developed understanding, not certainty;
- type, value and unit are different;
- representation, format and encoding are related but distinct;
- structuredness concerns organisation, not quality;
- metadata describes a resource;
- schema, semantics and vocabulary address different aspects of shared structure and meaning.

**Composition guidance:** Avoid a straight conveyor belt or a simplistic reality → data → information → knowledge ladder. Use relationships, qualifications and cross-links where needed. Keep the recap legible and memorable, not exhaustive. The existing approved recap text remains the content authority unless the author approves changes.

**Acceptance questions:** Does it reinforce the central message? Does it synthesise rather than repeat? Are the key distinctions accurate? Does it avoid implying truth, certainty, completeness or automatic causality?

### 4.5 BM-PART1-03 — Part 2 preview / transition visual

**Purpose:** Create a clear forward bridge from Part 1's understanding of data as representation to Part 2's question: how do computer systems represent, store and process digital data?

**Visual concept:** Carry one familiar representation from Part 1 (for example, a written plant record or date) towards a computer system, suggesting that digital systems need ways to represent, store and process information. The image should create curiosity about what happens inside the computer without teaching the mechanisms.

**Preview scope:** Part 2 introduces bits, hardware, memory, software and algorithms. These are signposts only; the detailed explanation belongs to Part 2.

**Composition guidance:** One transition scene, not a miniature Part 2 infographic. A visible boundary between the familiar human-readable record and the computer system can provide the visual hook. Keep the same hand-drawn identity. Avoid binary strings, processor architecture, memory hierarchy, code or algorithm steps beyond a brief visual hint; these would start teaching Part 2 prematurely.

**Boundary:** This asset answers “What question comes next?” It is not the nine-Part map, not a recap and not an early lesson in binary or hardware.

**Acceptance questions:** Is the bridge natural and motivating? Does it accurately represent the Part 1 → Part 2 hand-off? Does it avoid introducing unexplained technical detail? Does it leave a meaningful question for the next Part?

### 4.6 BM-FRONT-06 — How to use this book (orientation guidance)

This is a concise orientation page. A small restrained diagram may be useful, but a separate elaborate illustration is not required. Explain:
1. Each concept is a learning unit with a plain-language narration and a sketch note.
2. Read the narration to establish the idea and example; study the visual to see the central relationships; move between them when needed.
3. Use the concept sequence and navigation to build understanding in order, while revisiting earlier pages when a connection is unclear.
4. Treat the visual and narration as complementary, not as a test in which one replaces the other.
5. Use the recap to consolidate and the Part 2 preview to see where the journey continues.

Do not lock left/right placement, page orientation, page-turn direction or a universal reading sequence before Pass 08 tests representative spreads. Keep instructions short, friendly and practical. Do not imply that a reader must understand every annotation before moving on.

## 5. Part-level asset differentiation

| Asset | Reader's question | Primary content | What it must not become |
|---|---|---|---|
| Cover | What is this publication and what is Part 1 about? | Identity, title, author, visual promise | A crowded contents page or generic AI poster |
| Nine-Part map | Where does Part 1 sit in the full book? | Nine Parts and overall journey | Twelve-concept map or detailed later-Part curriculum |
| Part 1 coverage map | What will I learn in this Part? | Four movements and twelve concepts | Nine-Part map or full recap |
| How-to-use orientation | How should I use the paired learning material? | Reading method and navigation | A complex workflow diagram or a layout decision made too early |
| Part 1 recap | What should I understand and remember now? | Central mental model and essential distinctions | A second contents page or twelve miniature lessons |
| Part 2 preview | What question comes next? | Transition to computer representation/storage/processing | A Part 2 lesson or another whole-series map |

The series map, Part 1 coverage map, recap and Part 2 preview must remain four distinct visual purposes. The cover and how-to-use page also serve different reader jobs.

## 6. Priority list for the later visual inspection

When the actual PNGs are available for direct visual inspection, review in this order:

**Priority 1 — teaching and semantic accuracy**
- DNAI-002 measurement method, attribute and unit.
- DNAI-003 entity/attribute/relationship attachment and direction.
- DNAI-005 question-to-interpretation relationship and evidence boundary.
- DNAI-007 evidence/experience/understanding without certainty.
- DNAI-008 type/value/unit.
- DNAI-009 representation/format/encoding.
- DNAI-010 organisation categories without quality implications.
- DNAI-011 content versus metadata.
- DNAI-012 schema versus semantics versus vocabulary.

**Priority 2 — sequence and boundary clarity**
- DNAI-001 observation is partial; reality is not created by observation.
- DNAI-004 record is not the thing/event represented.
- DNAI-005 and DNAI-006 remain distinct.
- DNAI-009 and DNAI-010 separate expression from organisation.
- DNAI-010, DNAI-011 and DNAI-012 separate organisation, descriptive metadata and shared structure/meaning agreements.

**Priority 3 — shared identity and practical legibility**
- Exact brand: FROM DATA TO DECISIONS.
- Exact concept title; no DNAI identifier, Part label, sequence/page number or repository metadata on concept artwork.
- Landscape 16:9; warm paper; restrained palette; organic linework; clear natural reading path; readable annotations; intentional whitespace.
- Full resolution, intended page size and thumbnail.
- Exact arrows, labels, symbols, values, units, safe inset, spelling and clipping.
- Compare against the actual locked DNAI-002 master; do not copy its composition.

No existing artwork should be revised merely to make the twelve pages mechanically uniform. Any defect must be documented against the relevant concept brief and routed through the author approval gate.

## 7. Decisions and controls preserved

- All twelve selected Part 1 assets remain unchanged and selected.
- All twelve reader pages remain published and retain their current author-approved visual status.
- DNAI-002 remains the locked primary style master; no reference-lock version changed.
- Existing approved overview and recap content remains approved.
- Pass 06 narrations remain editorial drafts pending author review; this pass does not approve their copy.
- The five new Part-level visual briefs are drafts for author review, not approved generation prompts.
- The existing cover exploration remains unapproved.
- No image was generated, edited, replaced, renamed, deleted, selected, promoted or newly approved.
- No new candidate was moved into `assets/`.
- No page layout, page orientation, trim, binding, print specification or paired-spread design was locked.
- No artwork-generation batch was authorised.

## 8. Repository changes and validation

**New report:** `pilot/PART_1_PASS_07_ARTWORK_AND_VISUAL_TEACHING_AUDIT.md`

Supporting updates:
- `BOOK_DEVELOPMENT_ROADMAP.md` — Pass 07 result and Pass 08 next step.
- `book-pages/README.md` — Part-level asset brief status and report link.
- `CONTEXT_HANDOFF.md` — latest Part 1 publication checkpoint and evidence limitation.

Validation required after commit:
- Re-fetch all changed Markdown files.
- Confirm the twelve selected image references and approval states were not changed.
- Confirm the Part 1 programme reports Pass 07 complete and Pass 08 next.
- Run repository-integrity CI and report its actual conclusion.

## 9. Exit decision and next pass

**Pass 07 is complete for repository reconciliation, teaching-responsibility review and Part-level brief development. Fresh pixel-level artwork QA remains explicitly NOT REVIEWABLE because the actual PNG image content was not available to inspect.** This is an evidence limitation, not a rejection of author-approved artwork.

**Next: Pass 08 — Page Architecture and Two-Page Spread Experiment.** Prototype narration-left / sketch-note-right against a one-page or hybrid alternative using one simple concept, one medium concept and one complex concept. Use DNAI-001, DNAI-004 and DNAI-008 as the representative set unless the author changes the selection. Evaluate reading comfort, artwork scale, narration length, page turns, visual hierarchy and digital/print usability. Test how the cover, maps, orientation, recap and Part 2 preview fit into the reader journey. Do not lock the format before prototype evidence and author review.

**Artwork-generation gate remains unchanged:** no generation is required or authorised by Pass 07. After Pass 08 and Pass 09, explicitly notify the author of the exact approved artwork batch, briefs, required actual reference images and acceptance criteria. Generate only after explicit author authorisation.

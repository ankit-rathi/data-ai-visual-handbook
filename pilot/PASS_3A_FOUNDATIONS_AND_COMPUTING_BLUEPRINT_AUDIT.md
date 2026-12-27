# Pass 3A — Topic blueprint audit: FND-01 to FND-18

**Date:** 27 December 2026  
**Status:** Complete for this topic range  
**Scope:** Teaching purpose, concept boundaries, sequence, examples, prerequisites, visual-brief state, selected artwork references and production metadata for FND-01–18.

## 1. Overall assessment

The opening 18 concepts form a coherent route from the world and its representation into the foundations of computing and software. The teaching is generally aligned with the book's first-principles, beginner-friendly intent.

The opening progression is especially clear:

- FND-01–02: reality, events, observation and measurement.
- FND-03–04: what can be described and how aspects of the world become recorded data.
- FND-05–07: interpretation, context, meaning and developing knowledge.
- FND-08–12: types and values, representation, organisation, metadata, schemas and shared meaning.
- FND-13–18: binary representation, hardware, memory/storage, operating systems, programming languages and algorithms.

No topic addition, removal or sequence change is recommended for this range.

## 2. Teaching-content findings

### FND-01–08 — Foundations

The central distinctions are sound and appropriately scoped:

- FND-01 distinguishes the world, events and what observers notice without implying that observation creates reality.
- FND-02 distinguishes noticing from measuring and correctly avoids implying that every observation should be quantified.
- FND-03 establishes entities, attributes and relationships without prematurely teaching database modelling.
- FND-04 treats data as recorded representations, not as inherently raw, meaningless or unstructured material.
- FND-05 explains information as data interpreted in context for a question or purpose.
- FND-06 distinguishes context from meaning and correctly cautions that context cannot justify inventing facts.
- FND-07 presents knowledge as developing understanding informed by evidence and experience, while remaining open to correction.
- FND-08 distinguishes type, value and unit, and avoids claiming that every value has a physical unit or that all systems share one universal type taxonomy.

The use of garden, library and transaction examples varies without forcing one metaphor across every concept. The hand-offs are understandable and no major duplication was found in the reviewed teaching responsibilities.

### FND-09–12 — Representation and description

The four concepts are related but have distinct jobs:

- FND-09: representation, format and encoding conventions.
- FND-10: degree and form of predefined organisation in structured, semi-structured and unstructured data.
- FND-11: descriptive information about data or a resource.
- FND-12: expected structure, meaning and shared vocabulary.

The drafts correctly avoid equating unstructured data with meaningless data, metadata with proof of correctness, or schema validity with semantic correctness.

**Watchpoint:** FND-12 groups three related concepts on one page. Keep the three questions distinct and make sure the companion explanation does not become a formal ontology or standards catalogue. Its breadth is not, by itself, a reason to split the concept.

### FND-13–17 — Computing foundations

The sequence from bit patterns to hardware, memory/storage, operating systems/processes and programming languages is suitable for beginners. The explanations avoid claiming that:
- a bit is literally a tiny physical switch;
- a byte always represents one character;
- all computers have identical hardware layouts;
- memory is simply a faster form of storage;
- every process has a dedicated processor;
- all programming languages use one compilation, interpretation or runtime model.

The examples and exclusions keep these topics conceptual rather than turning them into hardware-buying advice, an operating-systems internals course or a coding tutorial.

### FND-18 — Algorithms

The teaching model is appropriate: problem → input → ordered steps and decisions → output → stopping condition. The tallest-plant example demonstrates comparison, conditional update and repetition without becoming a sorting lesson. Correctness and practical efficiency are introduced without formal complexity theory.

One prerequisite defect was corrected: an algorithm does not require prior knowledge of binary representation, an operating system or a programming language. The blueprint now states that there is no formal technical prerequisite; FND-17 provides sequence context, but algorithms can be described without a programming language or computer.

The uploaded v01 artwork remains author-approved and preserved. Its known series-label defect remains documented: it displays `FOUNDATIONS • FND-18` instead of the confirmed `COMPUTERS & SOFTWARE • FND-18`. Do not overwrite it. Correct the label only in a future author-approved revision.

## 3. Metadata and asset-reference corrections

The repository's selected images and the opening blueprints had drifted out of sync. The following corrections were made without changing or regenerating any artwork:

| Topic | Selected image | Correction |
|---|---|---|
| FND-01 | `reality-events-and-observations-v03.png` | Recorded v03 as uploaded and author-approved, rather than still awaiting generation |
| FND-03 | `entities-attributes-and-relationships-v02.png` | Recorded v02 as uploaded and selected; retained v01 |
| FND-05 | `information-v02.png` | Corrected stale v01 planned-image and asset references |
| FND-06 | `context-and-meaning-v02.png` | Corrected stale v01 planned-image and asset references |
| FND-07 | `knowledge-v02.png` | Recorded v02 as uploaded and selected; retained v01 |
| FND-08 | `data-types-values-and-units-v02.png` | Recorded v02 as uploaded and selected; retained v01 |
| FND-11 | Future image path | Corrected malformed `assets/pages/metadata-v01.png` to `assets/metadata-v01.png` |
| FND-12 | Future image path | Corrected malformed `assets/pages/schemas-semantics-and-vocabularies-v01.png` to `assets/schemas-semantics-and-vocabularies-v01.png` |
| FND-18 | `algorithms-v01.png` | Changed image-generation status to reflect the already uploaded, author-approved image and retained the label defect warning |

FND-02 and FND-04 already referenced their selected v01 artwork correctly. FND-05 and FND-06 now identify the manually uploaded v02 image as selected without inventing a separate v02 visual brief or claiming an additional review event.

## 4. Status and template observations

The FND-01–17 files use an older, lighter blueprint structure, while FND-18 uses the more developed teaching-responsibility, boundary, companion-page and approval structure. This is a real consistency difference, but forcing every older file into identical headings would create unnecessary editing and could obscure useful approved material.

The next blueprint-audit subpasses should apply a common minimum information standard—identity, purpose, teaching responsibility, core explanation, example, boundaries, visual brief, companion-page intent and truthful approval state—without requiring identical wording or page layout.

FND-09–17 remain text blueprints without approved visual notes. Their reader-page files are editorial placeholders. This pass did not authorise image generation or publication.

## 5. Files changed

- `topics/FND-01-reality-events-and-observations.md`
- `topics/FND-03-entities-attributes-and-relationships.md`
- `topics/FND-05-information.md`
- `topics/FND-06-context-and-meaning.md`
- `topics/FND-07-knowledge.md`
- `topics/FND-08-data-types-values-and-units.md`
- `topics/FND-11-metadata.md`
- `topics/FND-12-schemas-semantics-and-vocabularies.md`
- `topics/FND-18-algorithms.md`

No approved artwork, reader page, topic ID or canonical sequence was changed.

## 6. Remaining topic-blueprint audit work

- **Pass 3B:** FND-19–43, including consistency of approval metadata and alignment with Pass 7/8 decisions.
- **Pass 3C:** FND-111/112 and their relationship to the future FND-113–132 topics.
- After these reviews, align the minimum blueprint information standard and check the remaining architecture positions as future topics are authored.

## 7. Pass outcome

**Pass 3A is complete.** The FND-01–18 teaching sequence remains intact; stale selected-image statuses and two malformed asset paths have been corrected; FND-18's unnecessary technical prerequisites have been removed. The review found no reason to reopen the approved teaching scope or regenerate approved visuals.

This is not completion of the entire topic-blueprint audit. FND-19–43 and FND-111/112 remain for the next subpasses.

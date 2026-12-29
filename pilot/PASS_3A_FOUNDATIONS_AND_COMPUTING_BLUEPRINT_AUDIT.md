# Pass 3A — Topic blueprint audit: DNAI-001 to DNAI-018

**Date:** 27 December 2026  
**Status:** Complete for this topic range  
**Scope:** Teaching purpose, concept boundaries, sequence, examples, prerequisites, visual-brief state, selected artwork references and production metadata for DNAI-001–18.

## 1. Overall assessment

The opening 18 concepts form a coherent route from the world and its representation into the foundations of computing and software. The teaching is generally aligned with the book's first-principles, beginner-friendly intent.

The opening progression is especially clear:

- DNAI-001–02: reality, events, observation and measurement.
- DNAI-003–04: what can be described and how aspects of the world become recorded data.
- DNAI-005–07: interpretation, context, meaning and developing knowledge.
- DNAI-008–12: types and values, representation, organisation, metadata, schemas and shared meaning.
- DNAI-013–18: binary representation, hardware, memory/storage, operating systems, programming languages and algorithms.

No topic addition, removal or sequence change is recommended for this range.

## 2. Teaching-content findings

### DNAI-001–08 — Foundations

The central distinctions are sound and appropriately scoped:

- DNAI-001 distinguishes the world, events and what observers notice without implying that observation creates reality.
- DNAI-002 distinguishes noticing from measuring and correctly avoids implying that every observation should be quantified.
- DNAI-003 establishes entities, attributes and relationships without prematurely teaching database modelling.
- DNAI-004 treats data as recorded representations, not as inherently raw, meaningless or unstructured material.
- DNAI-005 explains information as data interpreted in context for a question or purpose.
- DNAI-006 distinguishes context from meaning and correctly cautions that context cannot justify inventing facts.
- DNAI-007 presents knowledge as developing understanding informed by evidence and experience, while remaining open to correction.
- DNAI-008 distinguishes type, value and unit, and avoids claiming that every value has a physical unit or that all systems share one universal type taxonomy.

The use of garden, library and transaction examples varies without forcing one metaphor across every concept. The hand-offs are understandable and no major duplication was found in the reviewed teaching responsibilities.

### DNAI-009–12 — Representation and description

The four concepts are related but have distinct jobs:

- DNAI-009: representation, format and encoding conventions.
- DNAI-010: degree and form of predefined organisation in structured, semi-structured and unstructured data.
- DNAI-011: descriptive information about data or a resource.
- DNAI-012: expected structure, meaning and shared vocabulary.

The drafts correctly avoid equating unstructured data with meaningless data, metadata with proof of correctness, or schema validity with semantic correctness.

**Watchpoint:** DNAI-012 groups three related concepts on one page. Keep the three questions distinct and make sure the companion explanation does not become a formal ontology or standards catalogue. Its breadth is not, by itself, a reason to split the concept.

### DNAI-013–17 — Computing foundations

The sequence from bit patterns to hardware, memory/storage, operating systems/processes and programming languages is suitable for beginners. The explanations avoid claiming that:
- a bit is literally a tiny physical switch;
- a byte always represents one character;
- all computers have identical hardware layouts;
- memory is simply a faster form of storage;
- every process has a dedicated processor;
- all programming languages use one compilation, interpretation or runtime model.

The examples and exclusions keep these topics conceptual rather than turning them into hardware-buying advice, an operating-systems internals course or a coding tutorial.

### DNAI-018 — Algorithms

The teaching model is appropriate: problem → input → ordered steps and decisions → output → stopping condition. The tallest-plant example demonstrates comparison, conditional update and repetition without becoming a sorting lesson. Correctness and practical efficiency are introduced without formal complexity theory.

One prerequisite defect was corrected: an algorithm does not require prior knowledge of binary representation, an operating system or a programming language. The blueprint now states that there is no formal technical prerequisite; DNAI-017 provides sequence context, but algorithms can be described without a programming language or computer.

The uploaded v01 artwork remains author-approved and preserved. Its known series-label defect remains documented: it displays `FOUNDATIONS • DNAI-018` instead of the confirmed `COMPUTERS & SOFTWARE • DNAI-018`. Do not overwrite it. Correct the label only in a future author-approved revision.

## 3. Metadata and asset-reference corrections

The repository's selected images and the opening blueprints had drifted out of sync. The following corrections were made without changing or regenerating any artwork:

| Topic | Selected image | Correction |
|---|---|---|
| DNAI-001 | `reality-events-and-observations-v03.png` | Recorded v03 as uploaded and author-approved, rather than still awaiting generation |
| DNAI-003 | `entities-attributes-and-relationships-v02.png` | Recorded v02 as uploaded and selected; retained v01 |
| DNAI-005 | `information-v02.png` | Corrected stale v01 planned-image and asset references |
| DNAI-006 | `context-and-meaning-v02.png` | Corrected stale v01 planned-image and asset references |
| DNAI-007 | `knowledge-v02.png` | Recorded v02 as uploaded and selected; retained v01 |
| DNAI-008 | `data-types-values-and-units-v02.png` | Recorded v02 as uploaded and selected; retained v01 |
| DNAI-011 | Future image path | Corrected malformed `assets/pages/metadata-v01.png` to `assets/metadata-v01.png` |
| DNAI-012 | Future image path | Corrected malformed `assets/pages/schemas-semantics-and-vocabularies-v01.png` to `assets/schemas-semantics-and-vocabularies-v01.png` |
| DNAI-018 | `algorithms-v01.png` | Changed image-generation status to reflect the already uploaded, author-approved image and retained the label defect warning |

DNAI-002 and DNAI-004 already referenced their selected v01 artwork correctly. DNAI-005 and DNAI-006 now identify the manually uploaded v02 image as selected without inventing a separate v02 visual brief or claiming an additional review event.

## 4. Status and template observations

The DNAI-001–17 files use an older, lighter blueprint structure, while DNAI-018 uses the more developed teaching-responsibility, boundary, companion-page and approval structure. This is a real consistency difference, but forcing every older file into identical headings would create unnecessary editing and could obscure useful approved material.

The next blueprint-audit subpasses should apply a common minimum information standard—identity, purpose, teaching responsibility, core explanation, example, boundaries, visual brief, companion-page intent and truthful approval state—without requiring identical wording or page layout.

DNAI-009–17 remain text blueprints without approved visual notes. Their reader-page files are editorial placeholders. This pass did not authorise image generation or publication.

## 5. Files changed

- `topics/DNAI-001-reality-events-and-observations.md`
- `topics/DNAI-003-entities-attributes-and-relationships.md`
- `topics/DNAI-005-information.md`
- `topics/DNAI-006-context-and-meaning.md`
- `topics/DNAI-007-knowledge.md`
- `topics/DNAI-008-data-types-values-and-units.md`
- `topics/DNAI-011-metadata.md`
- `topics/DNAI-012-schemas-semantics-and-vocabularies.md`
- `topics/DNAI-018-algorithms.md`

No approved artwork, reader page, topic ID or canonical sequence was changed.

## 6. Remaining topic-blueprint audit work

- **Pass 3B:** DNAI-019–43, including consistency of approval metadata and alignment with Pass 7/8 decisions.
- **Pass 3C:** DNAI-111/112 and their relationship to the future DNAI-113–132 topics.
- After these reviews, align the minimum blueprint information standard and check the remaining architecture positions as future topics are authored.

## 7. Pass outcome

**Pass 3A is complete.** The DNAI-001–18 teaching sequence remains intact; stale selected-image statuses and two malformed asset paths have been corrected; DNAI-018's unnecessary technical prerequisites have been removed. The review found no reason to reopen the approved teaching scope or regenerate approved visuals.

This is not completion of the entire topic-blueprint audit. DNAI-019–43 and DNAI-111/112 remain for the next subpasses.

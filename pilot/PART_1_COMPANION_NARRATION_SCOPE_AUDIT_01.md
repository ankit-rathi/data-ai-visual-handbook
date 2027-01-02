# Pass 01 — Part 1 Companion Narration Scope and Repository Audit

**Project:** The Visual Handbook of Data & AI — From Data To Decisions  
**Scope:** Part 1 — Understanding the World and Data (DNAI-001–DNAI-012)  
**Branch:** `main`  
**Pass outcome:** COMPLETE — scope and baseline established  
**Date:** 2 January 2027

## 1. Executive decision

Part 1 is ready for a focused companion-narration improvement programme. All twelve concepts already have published reader pages, author-approved selected artwork, canonical topic blueprints and a defined learning sequence. Existing reader-page explanations are substantial enough to form a useful baseline; this is not a blank-page writing exercise.

**Decision:** retain the existing reader-page architecture and improve the current narration in place. Do not create a parallel narration directory, separate narration files, duplicate approved copies or a new publication layer.

The editorial objective is not to maximise word count. It is to make the artwork and its narration function as one complete beginner learning unit: the visual makes relationships and ideas visible; the narration supplies the explanation, qualifications, context and connections that the visual cannot economically carry.

## 2. Repository evidence inspected

The audit inspected the current `main` versions of:

- `README.md` and `KNOWLEDGE_ARCHITECTURE.md` for the reader sequence, canonical concept boundaries and publication architecture.
- `PART_1_PUBLICATION_CHARTER.md`, `PART_1_ARTWORK_GENERATION_PLAN.md`, `BOOK_PAGE_PRODUCTION_SYSTEM.md` and `VISUAL_ACCEPTANCE_RUBRIC.md` for production and approval constraints.
- `assets/README.md` for selected artwork, version history and author-approval status.
- `parts/part-01-overview.md` and `parts/part-01-recap.md` for Part-level framing and synthesis.
- All twelve Part 1 reader pages under `pages/`.
- The twelve corresponding canonical topic blueprints under `topics/`.

The repository states that published reader pages combine author-approved artwork with supporting explanation; the canonical learning architecture defines the nine-Part, 132-concept journey; and the image plus companion text form one learning unit. The README also establishes that approved reader-facing copy belongs in the canonical page file, not in competing draft copies.

## 3. Confirmed Part 1 scope and asset baseline

All twelve Part 1 concept pages are currently marked `page_status: published` and `visual_status: author-approved`. Each embeds the selected image and links to its topic blueprint.

| Order | Concept | Current selected artwork | Baseline observation |
|---:|---|---|---|
| 1 | DNAI-001 — Reality, Events and Observations | `reality-events-and-observations-v04.png` | Existing narration clearly distinguishes reality, events and observations; garden/rainfall example is established. |
| 2 | DNAI-002 — Observation and Measurement | `observation-and-measurement-v02.png` | Clear noticing-versus-measuring explanation; plant-height example; qualitative observations protected. |
| 3 | DNAI-003 — Entities, Attributes and Relationships | `entities-attributes-and-relationships-v03.png` | Clear three-part mental model; library example; context-dependent entity boundary retained. |
| 4 | DNAI-004 — Data | `data-v02.png` | Strong recorded-representation definition; examples cover values, observations, events and states. |
| 5 | DNAI-005 — Information | `information-v03.png` | Strong data-to-interpretation example; potential overlap with DNAI-006 around context requires deliberate editorial separation. |
| 6 | DNAI-006 — Context and Meaning | `context-and-meaning-v03.png` | Clear word “bank” and value “12” examples; should deepen context rather than repeat the definition of information. |
| 7 | DNAI-007 — Knowledge | `knowledge-v03.png` | Useful gardener example connects information, evidence and experience; avoids presenting knowledge as certainty. |
| 8 | DNAI-008 — Data Types, Values and Units | `data-types-values-and-units-v03.png` | Clear type/value/unit distinction; protects non-measurement values and technology-specific type systems. |
| 9 | DNAI-009 — Representation, Formats and Encoding | `representation-formats-and-encoding-v02.png` | Date example and three definitions; technical boundaries with Part 2 and DNAI-010 are explicit. |
| 10 | DNAI-010 — Structured, Semi-Structured and Unstructured Data | `structured-semi-structured-and-unstructured-data-v02.png` | Shared plant example supports comparison; correctly treats categories as broad and not quality rankings. |
| 11 | DNAI-011 — Metadata | `metadata-v02.png` | Photograph and descriptive-label example; clear distinction between content and descriptive information. |
| 12 | DNAI-012 — Schemas, Semantics and Vocabularies | `schemas-semantics-and-vocabularies-v01.png` | Strong team-exchange example; distinguishes expected shape, intended meaning and shared terms. |

Earlier approved image versions are retained according to the asset register. This pass does not alter, replace or re-approve any artwork.

## 4. Learning architecture and sequence audit

The established four-movement structure is suitable and should remain unchanged during narration development:

1. **Understand the world (DNAI-001–003):** reality, events, observations, measurement, entities, attributes and relationships.
2. **Understand records and meaning (DNAI-004–007):** data, information, context, meaning and knowledge.
3. **Understand values and expression (DNAI-008–009):** types, values, units, representation, formats and encoding.
4. **Understand organisation and shared interpretation (DNAI-010–012):** data organisation categories, metadata, schemas, semantics and vocabularies.

The sequence builds from the world to descriptions, records, interpretation, expression and shared understanding. The canonical transition contract already identifies the key boundaries. Narration work should strengthen these transitions briefly, not add new lessons or move concepts around.

## 5. Existing narration baseline — findings

### Strengths to preserve

- Most pages already begin with a concise concept statement.
- Familiar examples recur coherently, especially the garden, plant and plant-care records.
- The text generally explains why the concept matters rather than merely listing definitions.
- Important qualifications are already present: observations may be incomplete; measurement may be imperfect; records are selective; interpretations can be uncertain; knowledge can be revised; categories do not guarantee quality.
- The current writing usually protects the distinction between neighbouring concepts.
- Existing “Remember” statements give readers a concise takeaway.
- The reader-page footer and image placement are already established.

### Editorial opportunities for later passes

1. **Artwork-aware editing:** decide sentence by sentence what the image already communicates and what the narration uniquely contributes. Avoid duplicating labels and obvious visual relationships.
2. **Neighbouring concept boundaries:** particularly sharpen DNAI-005 versus DNAI-006, DNAI-008 versus DNAI-009, DNAI-009 versus DNAI-010, and DNAI-011 versus DNAI-012.
3. **Purposeful examples:** retain familiar running examples where they build understanding; avoid adding new examples merely for variety.
4. **Explanatory depth:** ensure each page explains at least the essential mechanism, implication or limitation that a beginner cannot safely infer from a definition alone.
5. **Transitions:** add only short bridges where they improve the reader's mental progression. Do not re-teach the preceding page.
6. **Terminology discipline:** explain technical terms when needed, but do not introduce later technical detail prematurely.
7. **Sentence economy:** remove repeated definitions, repeated takeaways and prose that simply narrates visible artwork.
8. **Page consistency:** use a consistent editorial voice without forcing every page into the same headings, paragraph count or word count.

### Specific boundary risks to carry into Pass 03 and Pass 04

- **DNAI-005 / DNAI-006:** DNAI-005 should teach interpretation of recorded data for a question or purpose; DNAI-006 should examine how surrounding circumstances shape what an expression or value signifies. Keep evidence claims appropriately qualified.
- **DNAI-006 / DNAI-007:** context supports interpretation; knowledge is developed by connecting information with evidence, experience and existing understanding. Avoid treating experience as proof.
- **DNAI-008 / DNAI-009:** a value, its type and any unit are distinct from the form used to express it. Do not let encoding mechanics leak into the conceptual explanation.
- **DNAI-009 / DNAI-010:** representation and conventions are not the same question as the degree/form of predefined organisation.
- **DNAI-010 / DNAI-011:** organisation categories are not metadata; metadata describes a resource or data item.
- **DNAI-011 / DNAI-012:** descriptive information about a resource is not the same as an expected structural definition, semantic meaning or shared vocabulary.

## 6. Artwork and narration relationship — audit boundary

The repository provides selected artwork filenames, author-approval status, topic visual briefs and image references on all twelve reader pages. This establishes a reliable production inventory.

**This pass did not certify the visual content, legibility or artwork-to-text alignment of the twelve PNGs by direct image inspection.** The visual acceptance system requires actual image access and multi-scale inspection; filenames, Markdown image embeds and approval metadata are not substitutes for seeing the images. The artwork–narration comparison is therefore explicitly reserved for Pass 07, when the actual selected PNGs must be inspected alongside their reader-page text. No artwork defect is inferred from this limitation.

## 7. Recommended narration treatment by concept

The following is the editorial assignment for the next passes, not final narration copy.

| Concept | Narration should uniquely contribute |
|---|---|
| DNAI-001 | Explain the distinction and the limits of any observer's perspective; avoid introducing measurement or data. |
| DNAI-002 | Explain what makes an activity a measurement: chosen attribute, method and relevant unit; preserve qualitative observation. |
| DNAI-003 | Explain how things, characteristics and connections help organise a description; avoid formal database modelling. |
| DNAI-004 | Explain why records are selective representations and what they can represent; distinguish record from reality. |
| DNAI-005 | Walk through how a record is interpreted to answer a specific question, and what the record does not support. |
| DNAI-006 | Show how surrounding situation and conventions disambiguate meaning without licensing unsupported assumptions. |
| DNAI-007 | Explain how understanding develops and is revised through information, evidence, experience and prior understanding. |
| DNAI-008 | Make type, value and unit distinct; explain why look-alike values may differ and why not every value has a physical unit. |
| DNAI-009 | Separate intended content, representation, format and encoding at a conceptual level; leave digital mechanics for Part 2. |
| DNAI-010 | Explain the basis of the three organisation categories and why they do not rank data quality or usefulness. |
| DNAI-011 | Explain how descriptive details support discovery, interpretation and appropriate use, without implying they guarantee truth. |
| DNAI-012 | Explain why structure, meaning and shared terms must be considered separately when exchanging data. |

## 8. Scope decisions

**Included**
- The twelve concept reader pages DNAI-001–DNAI-012.
- Existing reader-page narration and its relationship to the canonical topic blueprint.
- Selected artwork inventory and approval metadata.
- Sequence, concept boundaries, examples, qualifications and transition needs.
- Editing and integration within the existing reader pages.

**Excluded**
- Part overview, recap, coverage-map, series-map and Part preview narration; these are separate publication-page editorial work.
- New concept artwork, artwork regeneration or visual identity changes.
- Rewriting canonical topic blueprints unless a genuine scope or accuracy conflict is found and separately justified.
- Changes to the nine-Part, 132-concept architecture.
- Narration for Parts 2–9.
- Audio, video, worksheets, quizzes or separate downloadable narration products.

## 9. Decisions and hand-off

- Retain the current `pages/` files as the sole canonical home for approved companion narration.
- Do not create a separate narration directory or maintain competing approved text.
- Preserve the selected images and all earlier artwork versions.
- Treat current narration as a strong but not yet artwork-audited baseline; edit selectively rather than rewrite mechanically.
- Establish the editorial standard in Pass 02.
- Prototype two contrasting concepts in Pass 03 before scaling to all twelve.
- Complete the actual image-plus-text alignment review in Pass 07.
- Integrate only approved final wording into the reader pages during the final integration pass.

**Pass 01 exit criteria:** all twelve concepts inventoried; current reader pages and blueprints reviewed; selected artwork/version status recorded; sequence and boundary risks identified; scope and exclusions agreed; repository architecture decision made. All criteria are met.

**Next pass:** Pass 02 — Companion Narration Editorial Standard and Writing Rules.

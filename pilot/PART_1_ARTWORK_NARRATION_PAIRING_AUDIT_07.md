# Pass 07 — Artwork–Narration Pairing and Visual Teaching Audit

**Programme:** Part 1 Companion Narration Improvement Programme  
**Date:** 3 January 2027  
**Scope:** Twelve concept artwork/narration pairs (DNAI-001–012); four sequence pages considered for their editorial role  
**Outcome:** **NOT REVIEWABLE — TEXTUAL PAIRING AUDIT COMPLETE; PIXEL-LEVEL ARTWORK GATE BLOCKED BY MISSING IMAGE ACCESS**

## 1. Executive decision

Pass 07 was started and the available repository evidence was audited. The twelve selected artwork identities, version paths, reader-page embeds, approved topic blueprints, compressed narrations, companion-narration policy, visual identity, master-reference standard and visual acceptance rubric were reviewed.

The repository provides reliable selected-image metadata and text descriptions of intended compositions. It does **not** provide a rendered view of the twelve PNGs in the current review environment. Although the GitHub file connector can return PNG content as base64 text, that payload could not be rendered or inspected as image pixels. A filename, Git blob SHA, written visual brief or statement that an image is author-approved is not a substitute for actual visual access.

The governing `VISUAL_ACCEPTANCE_RUBRIC.md` explicitly requires actual visual access to both candidate and locked DNAI-002 master, with comparison at full resolution, normal intended page size and thumbnail. It directs the reviewer to classify the image as **NOT REVIEWABLE** when the master or candidate cannot be inspected. Accordingly, this audit does not invent observations, assign visual scores or claim artwork–narration complementarity has been verified.

**Pass 07 is complete as an evidence and pairing-readiness audit, but it is not a visual acceptance pass.** No artwork or narration has been changed, rejected or silently approved.

## 2. Evidence reviewed

- All twelve current concept reader pages, including selected-image frontmatter paths, Markdown image embeds, compressed narration and status metadata.
- All twelve topic blueprints, including purpose, core teaching, examples, exclusions and intended visual composition.
- `assets/README.md`, which identifies the currently selected, author-approved image version for each concept.
- `PROJECT_BIBLE.md`, especially the shared identity and the complementary responsibilities of visual note and companion page.
- `VISUAL_REFERENCE_STANDARD.md` v1.2, including the seven-image foundational corpus and locked DNAI-002 master.
- `VISUAL_ACCEPTANCE_RUBRIC.md`, including mandatory image evidence and inspection scales.
- `COMPANION_NARRATION_STANDARD.md` v1.1 and the Pass 06 compression record.

### Locked visual evidence register

| Role | Asset | Git blob SHA |
|---|---|---|
| Primary style master | `assets/observation-and-measurement-v02.png` | `af71f4889f0915c73d85a17c76d7fa67677f65d5` |
| DNAI-001 | `assets/reality-events-and-observations-v04.png` | `47e2282925c3b2c06036c614e2cd499d7085f342` |
| DNAI-002 | `assets/observation-and-measurement-v02.png` | `af71f4889f0915c73d85a17c76d7fa67677f65d5` |
| DNAI-003 | `assets/entities-attributes-and-relationships-v03.png` | `a266d130450913705f9fdbaf333f783d4ae2ffea` |
| DNAI-004 | `assets/data-v02.png` | `b9b79906c56ff3bcee3e5d8e9137f151df773182` |
| DNAI-005 | `assets/information-v03.png` | `c75dc1fce464932e80740d8361d7c2a9b74eaec9` |
| DNAI-006 | `assets/context-and-meaning-v03.png` | `6ae137a8e3f06cce8e1bf1d36b1a0f3eb3d0035b` |
| DNAI-007 | `assets/knowledge-v03.png` | `4d2884d8ffa2c1748c5f7c565e1967811a2a9245` |
| DNAI-008 | `assets/data-types-values-and-units-v03.png` | Register confirms selected filename; pixel comparison pending |
| DNAI-009 | `assets/representation-formats-and-encoding-v02.png` | Register confirms selected filename; pixel comparison pending |
| DNAI-010 | `assets/structured-semi-structured-and-unstructured-data-v02.png` | Register confirms selected filename; pixel comparison pending |
| DNAI-011 | `assets/metadata-v02.png` | Register confirms selected filename; pixel comparison pending |
| DNAI-012 | `assets/schemas-semantics-and-vocabularies-v01.png` | Register confirms selected filename; pixel comparison pending |

The Git blob SHA is an integrity identifier (Git object SHA-1), not a SHA-256 checksum or visual review result. The exact locked master is DNAI-002 v02.

## 3. Pairing audit — expected teaching contract and pixel checks

The following is a **brief-to-narration alignment review**, not a claim about what the PNGs actually contain. “Inspect for” items are mandatory checks when the images are available.

| Pair | Visual must carry (per approved brief) | Narration should add | Pixel-level pairing checks still required |
|---|---|---|---|
| DNAI-001 — Reality, Events and Observations | One coherent garden in rain; whole scene as reality, rainfall as event, observers noticing different aspects. | Different observations are partial; perspective does not create a different underlying reality. | Confirm the same scene reads as one reality; event and observations are distinguishable; observer cues are clear; narration does not repeat labels or imply measurement/data. |
| DNAI-002 — Observation and Measurement | A person notices two plants, then measures height with a ruler; a clear height/value/unit example. | Measurement depends on attribute, method and unit; qualitative observations remain useful. | Confirm noticing and measuring are visually distinct; ruler/value/unit are correct and legible; narration does not duplicate a full visual explanation. This is also the style master. |
| DNAI-003 — Entities, Attributes and Relationships | One coherent library scene; reader, book and library; attributes attached to the right entity; labelled borrow/belongs-to relationships. | Definitions and qualifications that entities may be abstract or events, attributes need not uniquely identify, relationships need not be permanent or one-to-one. | Confirm entity/attribute/relationship grammar is unambiguous; lines attach to correct entities; event qualification does not contradict the illustration; check for redundant restatement. |
| DNAI-004 — Data | Several examples of recorded values/observations/events/states and a legible transaction slip; data as representation. | A record is not the transaction itself; recording selects details and leaves aspects out; data need not be raw. | Verify exact transaction fields/values against blueprint; visual distinction between event and record; no implication the record is the complete reality; identify repeated examples between visual and text. |
| DNAI-005 — Information | Reuse the same transaction slip from DNAI-004, reduce to relevant fields, place a question lens over it, show interpretation and uncertainty. | A question gives the record a purpose; the answer is limited to what the fields support. | Confirm continuity with DNAI-004's transaction and values; no new unsupported facts; question and interpretation agree; visual/text do not each repeat the full transaction. |
| DNAI-006 — Context and Meaning | One BANK expression interpreted in river and town/financial settings; optional small “12” example only if unobtrusive. | Context narrows interpretation but does not license invention; ambiguity may need evidence or clarification. | Check BANK is the dominant example and both scenes clearly disambiguate it; if “12” appears, ensure it is supporting not competing; ensure narration's second example is not an unnecessary third focal point. |
| DNAI-007 — Knowledge | One gardener's learning journey: information, checking evidence/experience, practical understanding and possible revision. | Knowledge combines information with evidence and experience; practical understanding is conditional, not a universal rule; confidence is not proof. | Confirm a single coherent progression rather than unrelated panels; evidence/experience are visible; revision caveat is legible; explicit/practical knowledge does not overload the visual. |
| DNAI-008 — Data Types, Values and Units | One plant-height measurement; 24 cm prominent; type, value and unit visibly separated; compact non-measurement examples and 24 cm = 0.24 m. | Similar-looking number and text differ; not every value has a physical unit; categories vary across technologies. | Verify numeric values, unit conversion and labels exactly; confirm type/value/unit are not conflated; assess whether text repeats the visual's examples; inspect dense labels at normal size. |
| DNAI-009 — Representation, Formats and Encoding | Intended date and two written forms; format convention and ambiguity; concise three-term distinction; optional character-code teaser, no binary mechanics. | Representation, format and encoding are distinct; “Maple” can be mapped to character codes; date convention and file extension limitations. | Verify date strings and ISO order; ensure encoding is not depicted as binary/bytes or taught prematurely; check “Maple” example is accurate and legible; highest density review. |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | Same Maple plant information shown as table, labelled/keyed record and free-form note/photo; broad organisation continuum. | Categories concern degree/form of predefined organisation, not usefulness or quality; real data can mix traits. | Confirm all three examples describe comparable facts; semi-structured example has genuine cues; unstructured is not depicted as meaningless; ensure continuum is not falsely absolute; check narration does not repeat all visual text. |
| DNAI-011 — Metadata | One plant photograph as data, descriptive tag as metadata, connecting cues and small find/understand/use benefits. | Metadata can be embedded, alongside or separate; can be incomplete/outdated/mistaken; it does not prove content truth. | Confirm photograph vs descriptive metadata is visually clear; metadata fields truly describe the resource; any provenance/trust cue is appropriately qualified; dense metadata label remains readable. |
| DNAI-012 — Schemas, Semantics and Vocabularies | Two teams exchanging plant records with different field names; three distinct lenses/questions; ambiguous “condition” and shared terms. | Structure, meaning and shared terms solve related but different problems; shared labels/structure do not guarantee truth or quality. | Confirm schema/semantics/vocabulary answer visibly different questions; “condition” ambiguity is clear; team records are not implied equivalent without checking; verify no ontology/database syntax drift. |

## 4. Cross-page sequence and two-page spread findings

These are sequence-level checks derived from approved briefs and narration, not pixel findings:

1. **DNAI-004 → DNAI-005:** the same transaction is intentionally reused. The visual pair must make the shift from recorded representation to question-led interpretation obvious, not merely show two versions of the same slip.
2. **DNAI-005 → DNAI-006:** information is interpretation for a purpose; context is the surrounding frame that helps determine meaning. The artwork must not collapse these into the same concept.
3. **DNAI-006 → DNAI-007:** context helps interpret; knowledge additionally connects information with evidence, experience and prior understanding.
4. **DNAI-008 → DNAI-009:** type/value/unit must remain distinct from representation/format/encoding.
5. **DNAI-009 → DNAI-010:** how content is expressed must remain distinct from how data is organised.
6. **DNAI-010 → DNAI-011:** organisation categories must not be confused with descriptive metadata.
7. **DNAI-011 → DNAI-012:** metadata describes a resource; schemas, semantics and vocabularies establish expectations and shared interpretation. Do not visually suggest metadata is itself a schema or vocabulary.
8. **DNAI-001–003:** retain the progression from the world and observation to a way of describing entities and relationships. Do not introduce database notation prematurely.

For the proposed physical/digital spread, artwork on the right and narration on the left, the layout itself is not encoded in the Markdown source. A real spread proof is required to judge gutter, line length, type size, whitespace, heading placement, image scale and whether readers must repeatedly turn their eyes between text and image. The current 100–155-word concept narrations are within policy, but word count alone cannot certify legibility or balance.

## 5. Three representative spread tests — test plan, not results

The prior recommendation selected DNAI-001 (simple), DNAI-004 (medium) and DNAI-008 (dense). The test protocol is:

- **Thumbnail:** identify the concept and dominant visual in a few seconds; no competing focal points.
- **Full resolution:** inspect exact wording, values, units, arrows, boundaries, label attachment, clipping and small defects.
- **Normal page size:** read all essential labels comfortably; check whitespace and hierarchy.
- **Paired spread:** read artwork first, narration first, then both together. The second page must add understanding rather than duplicate the first.
- **Narration-only check:** the prose should remain coherent, but must not become a standalone chapter that repeats every visible item.
- **Visual-only check:** the artwork should introduce the central mental model without relying on the narration to repair a misleading diagram.

No test result is claimed because the selected PNG pixels and actual spread layout were not viewable.

## 6. Findings and required action

### Findings established from repository text

- All twelve concept pages reference the selected version registered in `assets/README.md`; the image paths are explicit and concept-specific.
- All twelve blueprints define a distinct central teaching job and provide a visual composition brief.
- The compressed narrations preserve the approved core examples and qualifications.
- The most important potential redundancy checks are DNAI-004/005 (shared transaction example), DNAI-006 (two contextual examples), DNAI-008/009/010 (dense labelled comparisons), DNAI-011 (metadata fields) and DNAI-012 (three related definitions).
- No text-only contradiction between the current narrations and the stated blueprint teaching contracts was established in this pass. This is not evidence that the actual PNGs are free of contradictions.

### Blocking evidence still required

Provide the twelve selected PNGs as actual image attachments accessible for visual inspection, together with the locked master if it is not among them (DNAI-002 v02 is both a selected page image and the master). The required files are listed in Section 2.

Then perform:
- Full-resolution proofread and semantic diagram audit.
- Normal-size legibility and whitespace review.
- Thumbnail hierarchy and concept-recognition review.
- Side-by-side DNAI-002 master comparison.
- Twelve artwork/narration pairing decisions and three representative paired-spread tests.

Until then, do not change selected artwork, mark any candidate as visually rejected, revise narration to compensate for an unseen image, or declare final spread readiness.

## 7. Status and preservation

- No canonical reader page, topic blueprint, artwork binary, selected image version, narration, approval field or publication state was changed.
- All twelve selected image references remain unchanged.
- All sixteen Pass 06 narration approvals remain unchanged.
- No image generation or artwork revision was initiated.

## 8. Exit decision

**Pass 07 outcome: NOT REVIEWABLE for visual acceptance; textual pairing/readiness audit complete.**

This is the correct result under the repository's mandatory visual-evidence rubric. It is not a PASS and not a FAIL of the artwork. The actual visual teaching and artwork–narration complementarity remain unjudged until the image pixels and representative spread proofs can be inspected.

**Next action:** make the twelve selected PNGs available as image attachments in the conversation. Then complete the pixel-level review without changing approved artwork or narration unless a specific, evidenced mismatch is found and separately authorised.

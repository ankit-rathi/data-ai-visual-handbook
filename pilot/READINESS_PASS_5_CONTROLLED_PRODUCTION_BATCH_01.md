# Readiness Programme — Pass 5: Controlled Production Batch 01 (Part 1)

**Project:** The Visual Handbook of Data & AI  
**Date:** 29 December 2026  
**Branch:** `main`  
**Status:** Non-image readiness complete; external candidate generation and independent image review pending  
**Released standards:** VISUAL-IDENTITY v1.0; VISUAL-PROMPT v1.0

## 1. Purpose and scope

Pass 5 begins controlled visual production without making image generation a dependency for the rest of the book-development programme. The first batch is a coherent four-concept sequence from Part 1:

- DNAI-009 — Representation, Formats and Encoding
- DNAI-010 — Structured, Semi-Structured and Unstructured Data
- DNAI-011 — Metadata
- DNAI-012 — Schemas, Semantics and Vocabularies

All four have author-approved teaching text and visual briefs. Part 1's exact series label is confirmed as `FOUNDATIONS • DNAI-XXX`. The batch uses the author-accepted VISUAL-IDENTITY v1.0 and matching VISUAL-PROMPT v1.0.

This pass completes the non-image preparation and release checks for the batch. It does **not** claim that any candidate has been generated, reviewed, accepted or published. Those gates remain open until the author supplies the generated images for independent inspection.

## 2. Why this batch

The four topics form a useful sequence while testing distinct visual storytelling demands:

| Topic | Primary visual story | Critical teaching distinction |
|---|---|---|
| DNAI-009 | One intended calendar date shown in two written forms, with an ambiguous numeric form as caution | Content/value vs representation; representation vs format vs encoding |
| DNAI-010 | The same plant-care information represented as a table, labelled record and free-form note | Degree and form of predefined organisation; categories are not quality rankings |
| DNAI-011 | A plant photograph with a descriptive metadata tag | Data/resource vs metadata; description does not guarantee truth |
| DNAI-012 | Two garden teams exchanging records, using three lenses/questions | Expected structure vs meaning vs shared terms |

This sequence also checks whether the visual language can remain coherent while changing from a date-based explanation to a three-way comparison, a central-object annotation story and a communication/mapping story.

## 3. Non-image readiness audit

### Editorial and sequence

- The four teaching texts and visual briefs are author-approved in the canonical topic files.
- Their canonical order is DNAI-009 → DNAI-010 → DNAI-011 → DNAI-012.
- Previous/next page links are present and resolve to the expected adjacent pages, including DNAI-008 and DNAI-013 at the batch boundaries.
- The teaching progression is sound: representation/conventions → organisation → descriptive context → explicit structure and shared meaning.
- The boundaries are explicit:
  - DNAI-009 does not teach binary or character-encoding mechanics (DNAI-013).
  - DNAI-010 does not become a JSON/file-format tutorial or teach metadata (DNAI-011).
  - DNAI-011 does not teach schemas, semantics or vocabularies (DNAI-012).
  - DNAI-012 does not drift into formal ontology languages, database syntax or data contracts.

### Technical checks on the approved visual briefs

- **DNAI-009:** `26 Dec 2026` and `2026-12-26` refer to the same intended date; `03/04/2026` is an ambiguity example, not an invalid date. Encoding remains a practical beginner-level distinction, not a universal formal taxonomy.
- **DNAI-010:** the table, JSON-like labelled record and free-form note describe broadly comparable plant facts. Height remains numeric and unit remains separate. Semi-structured data has explicit organisational cues; unstructured content is not portrayed as meaningless or impossible to analyse.
- **DNAI-011:** the photograph is the data and its descriptive tag is metadata. Metadata fields are illustrative, not claims about an actual photograph. The page must not imply metadata proves accuracy or trustworthiness.
- **DNAI-012:** schema, semantics and vocabulary answer different questions. Field-name similarity does not prove semantic equivalence; a vocabulary includes intended meanings, not labels alone.

No blocking teaching contradiction was found in this four-topic batch review. The approved topic files remain the authorities for exact wording, examples and exclusions.

### Visual identity and prompt

- Identity version: **VISUAL-IDENTITY v1.0**.
- Prompt version: **VISUAL-PROMPT v1.0**.
- The Project Bible and reusable prompt now use the same version references.
- The prompt's accidental literal newline escape sequences were corrected; headings and checklist items render as actual separate lines.
- The prompt uses the released cream-paper, charcoal/navy linework, restrained pastel, upper-left series-label, exact-title, dominant-visual and takeaway identity.
- Composition and density remain concept-led. No fixed word, panel or annotation quotas are introduced.
- Candidate files must stay outside `assets/` until independent review and author acceptance.

## 4. Candidate generation brief

Generate exactly one candidate per concept, landscape PNG, exactly 16:9. Use the exact series label and full title. Do not add content beyond the approved topic blueprint.

| Topic | Evaluation candidate filename | Composition direction |
|---|---|---|
| DNAI-009 | `representation-formats-and-encoding-candidate-v01.png` | One coherent plant-care date story; two equivalent date representations; one small ambiguity caution; concise three-term distinction |
| DNAI-010 | `structured-semi-structured-and-unstructured-data-candidate-v01.png` | One shared Maple plant record shown in three organisation forms; comparison should be immediately visible; avoid a rigid card-grid aesthetic |
| DNAI-011 | `metadata-candidate-v01.png` | One dominant plant photograph with a connected descriptive tag; distinguish content from description; small “Metadata describes; it does not guarantee” caution |
| DNAI-012 | `schemas-semantics-and-vocabularies-candidate-v01.png` | Two garden teams and their differing field names; three distinct questions/lenses; zoom in on ambiguous “condition”; show shared terms with plain-language definitions |

These are candidate names, not approved asset filenames. Do not upload them to `assets/` or update reader-page visual status before review.

## 5. Independent image-review gates

When candidates are supplied, review each one at full resolution, normal reading size and thumbnail. Review the four together and in sequence with DNAI-008 and DNAI-013.

Each candidate must pass:

1. **Identity:** exact series label, DNAI ID, full title and VISUAL-IDENTITY v1.0.
2. **Standalone teaching:** a beginner can understand the central idea without opening the companion text.
3. **Technical accuracy:** all definitions, examples, values, units and distinctions match the approved blueprint.
4. **Semantic fidelity:** arrows, grouping, relationships, visual hierarchy and spatial placement make no false claims.
5. **Scope control:** no earlier concept is unnecessarily retaught and no later concept is prematurely introduced.
6. **Legibility and craft:** no pseudo-text, malformed syntax, spelling errors, unreadable labels, cramped content or decorative filler.
7. **Sequence and coherence:** the four pages look like one book without repeating one composition.
8. **Companion fit:** the image is complete in itself; the reader page can deepen it rather than repair it.

A candidate may be marked **pass**, **pass after precise correction**, or **fail/rework required**. Do not call an image approved merely because it is visually attractive or because its filename is correct. Any material technical error is a blocking failure.

## 6. Repository and production audit

- Canonical topic files remain in `topics/`; reader-facing placeholders remain in `pages/`; the knowledge architecture remains the single canonical sequence.
- The four pages are still editorial placeholders. This pass does not turn them into published companion pages.
- No candidate or unreviewed image is added to `assets/`.
- Existing approved artwork and all earlier versions remain untouched.
- No new folder, template, dashboard or duplicate inventory is required.
- The Project Bible owns the identity; the reusable prompt operationalises it; the Visual Production Plan owns production gates; the Roadmap owns live status; this record preserves Pass 5 evidence.

## 7. Pass 5 outcome and remaining work

**Completed:** identity and prompt version alignment; Part 1 batch selection; approved-blueprint/series-label checks; topic boundary and technical-brief audit; candidate-specific visual direction; candidate naming; independent review gates; repository-integrity checks.

**Pending:** external generation of four candidates; full-resolution/normal-size/thumbnail inspection; sequence comparison; precise corrections; author acceptance; only then, integration of accepted artwork and reader-page updates.

Pass 5 is therefore complete for its non-image readiness scope, but the controlled batch is **not closed**. The batch remains open until the actual images pass review and are accepted. Editorial and other non-image readiness passes should continue in parallel.

## 8. Repository audit and continuation

The recurring repository audit found no reason to redesign the existing structure. The current separation of `topics/`, `pages/`, `assets/`, `parts/`, canonical standards and historical `pilot/` records remains appropriate.

Next:
1. Continue non-image work under Readiness Pass 6 while candidates are generated separately.
2. When the four candidate images are ready, attach them for independent review or provide a verifiable repository location outside `assets/`.
3. Do not treat candidate generation as acceptance. Integrate only after review and explicit author approval.

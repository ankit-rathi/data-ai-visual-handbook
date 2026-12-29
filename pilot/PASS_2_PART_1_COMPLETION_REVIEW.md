# Pass 2 — Part 1 Completion Review and Author Checkpoint

**Date:** 27 December 2026  
**Status:** Complete — author accepted the editorial review and Part 1 overview/recap drafts on 27 December 2026. No topic approval has been inferred or changed.  
**Scope:** DNAI-001–DNAI-012 and the Part 1 overview/recap drafts.

## 1. Purpose and completion rule

This pass checks the complete Part 1 learning journey, with focused review of DNAI-009–DNAI-012, which remain marked **ready for author review**. The eight earlier concepts have author-approved teaching and visual work; this review does not reopen their approved artwork or silently change their status.

Part 1 is not yet complete. The four final blueprints require the author's review and approval, and the Part overview and recap remain editorial drafts until that checkpoint is resolved.

## 2. Sequence review: DNAI-001–DNAI-012

The sequence is coherent and should remain unchanged:

1. **DNAI-001–03 — Establish what is being described:** reality, events and observations; observation and measurement; entities, attributes and relationships.
2. **DNAI-004–07 — Move from records to understanding:** data; information; context and meaning; knowledge.
3. **DNAI-008–10 — Describe values and their expression/organisation:** types, values and units; representation, formats and encoding; structured, semi-structured and unstructured data.
4. **DNAI-011–12 — Make resources and exchanges interpretable:** metadata; schemas, semantics and vocabularies.

The hand-offs are sensible:
- DNAI-003 → DNAI-004: a description of the world can be recorded as data.
- DNAI-004 → DNAI-005 → DNAI-006 → DNAI-007: records are interpreted in context and connected into understanding.
- DNAI-007 → DNAI-008: understanding needs precise descriptions of values and measured quantities.
- DNAI-008 → DNAI-009: a value is distinct from the form used to express it.
- DNAI-009 → DNAI-010: representation is distinct from how content is organised.
- DNAI-010 → DNAI-011: recognising data forms leads to describing and identifying resources.
- DNAI-011 → DNAI-012: descriptive metadata is distinct from explicit agreements about expected structure and meaning.

**Architecture decision:** no new concept, split, merge or reorder is justified by this review.

## 3. Focused review of DNAI-009–DNAI-012

### DNAI-009 — Representation, Formats and Encoding

**Assessment:** Strong teaching purpose and a useful date example. It correctly separates the intended calendar date from its written forms and keeps binary mechanics for Part 2.

**Author review points:**
- The definition of **encoding** is deliberately broad. Please confirm that the beginner-level wording is acceptable: “rules that map information or symbols into a particular representation.” If retained, the companion explanation should make clear that computing uses specific encoding schemes and that an encoding is not simply another name for a format.
- The distinction between representation and format is sound as a teaching simplification, but the text correctly acknowledges that usage overlaps across technical fields. Preserve that qualification.
- The ISO 8601 example is appropriate; retain the exact date and avoid expanding into timestamps, time zones or parsing.

**Recommendation:** approve with the current conceptual scope; no structural rewrite is indicated.

### DNAI-010 — Structured, Semi-Structured and Unstructured Data

**Assessment:** The definitions are balanced and correctly focus on the degree/form of predefined organisation, not usefulness or quality. The same-plant example makes the comparison concrete.

**Author review points:**
- Retain the qualification that real data can mix characteristics; avoid presenting the three categories as mutually exclusive boxes.
- Keep the JSON-like example illustrative. Do not let syntax or file-format details become the lesson.
- The unstructured example (a diary paragraph or photograph) should not imply that such content has no internal organisation or cannot be analysed.

**Recommendation:** approve with the current boundaries and example.

### DNAI-011 — Metadata

**Assessment:** Clear, beginner-friendly definition and a strong photograph-plus-descriptive-tag example. The blueprint correctly notes that metadata may be embedded, stored alongside content or maintained separately.

**Author review points:**
- Keep the distinction functional: metadata describes a resource; it does not prove that the resource is accurate or trustworthy.
- The optional second dataset example is not essential. Use it only if the single photograph example does not make the generality clear; avoid adding it merely for completeness.
- Keep provenance, lineage, catalogues and governance for their later topics.

**Recommendation:** approve with the single photograph example as the dominant teaching device.

### DNAI-012 — Schemas, Semantics and Vocabularies

**Assessment:** The three questions—expected shape, intended meaning and shared terms—are distinct and form a suitable Part 1 conclusion. The two-team example exposes why matching field names or structures alone do not guarantee shared meaning.

**Author review points:**
- Preserve the distinction between a vocabulary and a bare list of labels: the terms need agreed meanings.
- Avoid implying that schemas, semantics and vocabularies must always be separate technical artefacts. They are conceptual responsibilities that may be implemented in different ways.
- One useful nuance for the companion explanation: a schema can itself function as descriptive information about a dataset, but its particular role here is to express expected structure. This avoids implying that “metadata” and “schema” are mutually exclusive categories.
- Keep database syntax, ontology languages and formal semantic technologies out of this introduction.

**Recommendation:** approve with the current conceptual scope and the above nuance available for the companion explanation.

## 4. Part overview and recap review

### Overview

The draft follows the actual DNAI-001–12 sequence and gives the reader a useful route through four learning movements. It does not pre-teach the concepts. Its hand-off to Part 2 is appropriate.

**Minor editorial point:** the phrase “information as data interpreted in context for a purpose” is a useful shorthand. Keep the full distinction between information and knowledge in the concept pages; the overview should remain an orientation, not a second explanation.

### Recap

The recap synthesises the Part around a strong central idea: data represents selected aspects of the world, not the world itself. The grouped mental model and distinction table are useful retrieval aids.

**Minor editorial points:**
- Keep “information addresses a question” as a practical shorthand rather than a complete universal definition.
- Preserve the qualification that measurements, metadata and schemas can be incomplete or misleading; the recap already does this well.
- The recap should not expand into a new technical explanation of encoding or schemas.

**Decision:** both pages are suitable editorial drafts. Do not mark them approved until the author accepts DNAI-009–DNAI-012 and the Part 1 synthesis.

## 5. Visual-production readiness

DNAI-009–DNAI-012 are **not eligible** for image generation yet because their teaching text and visual briefs are not author-approved. No image should be generated for them at this stage.

The existing approved artwork for DNAI-001–DNAI-008 remains untouched. Their approved versions must not be regenerated merely to complete a sample set.

## 6. Author decision

The author accepted the four topic blueprints and the Part 1 overview/recap drafts on 27 December 2026. DNAI-009–DNAI-012 are now recorded as author-approved for teaching text and visual briefs. This does not authorise book-wide image production.

The recommendations below remain part of the editorial decision history:

- [ ] **DNAI-009 — Representation, Formats and Encoding:** approve as written, or request changes.
- [ ] **DNAI-010 — Structured, Semi-Structured and Unstructured Data:** approve as written, or request changes.
- [ ] **DNAI-011 — Metadata:** approve as written, or request changes.
- [ ] **DNAI-012 — Schemas, Semantics and Vocabularies:** approve as written, or request changes.
- [ ] **Part 1 overview and recap:** accept as the basis for finalisation, or request changes.

The author approval has been recorded in the four topic files and both Part 1 pages.

## 7. Completion criteria and next work

Once the author checkpoint is resolved:
1. Apply only the accepted text changes and record approval in the relevant topic files.
2. Finalise the Part 1 overview and recap and update `parts/README.md`.
3. Close Pass 2 with a short completion record.
4. Move to the next content work: Part 2 and Part 3 overview/recap pages, followed by the first new blueprint batch DNAI-044–DNAI-050.
5. At the next suitable boundary, select one or two topics randomly from the currently eligible approved pool for independent visual-system evaluation. Keep candidates outside `assets/` until the author accepts and uploads them.

**Pass 2 is complete.** The Part 1 content sequence and Part pages are accepted; visual production remains independently gated.

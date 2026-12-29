# Holistic Review Pass 01 — Publication and Repository Control Baseline

**Date:** 29 December 2026  
**Branch:** `main`  
**Purpose:** Establish a verified starting point for a multi-pass, whole-repository editorial, technical, visual-storytelling and production review. This is a baseline and control pass, not a declaration that the whole book has passed final quality assurance.

## 1. Author decision and DNAI-013 publication

The author approved the work completed to date and explicitly authorised publication of DNAI-013. The companion page was promoted from `editorial-draft` to `published`; its visual remains `author-approved`. The topic blueprint now records approval of the teaching text, visual brief and visual note.

The published page retains:
- The distinctions among bit, byte and binary.
- The exact eight-bit definition of a byte.
- The correct place-value example `101₂ = 5₁₀`.
- The qualification that `01000001` represents A under ASCII-compatible character encoding, not that every byte represents one character.
- The photograph-to-bits magnification as a conceptual illustration, not a literal complete encoding.
- The distinction between the abstract 0/1 model and physical hardware implementation.

The image binary `assets/bits-bytes-and-binary-v01.png` was not edited or replaced.

## 2. Repository-wide live inventory

The GitHub recursive tree was fetched after the publication updates. The response was complete (`truncated: false`).

| Item | Live count |
|---|---:|
| Tree entries | 257 |
| Markdown files | 219 |
| Topic blueprints | 112 |
| Reader-page files | 23 |
| Part files (overview/recap plus index) | 15 |
| Pilot/audit records | 54 |
| Templates | 5 |
| Root-level Markdown documents | 8 |
| PNG files in `assets/` | 31 |

Reader-page status, reconciled from the live repository:
- **19 published:** DNAI-001–015, plus DNAI-025, DNAI-028, DNAI-037 and DNAI-044.
- **2 editorial placeholders:** DNAI-016 and DNAI-017.
- **2 editorial placeholders:** DNAI-016 and DNAI-017.
- **2 blocked:** DNAI-018 and DNAI-112.
- Total: 23 reader-page files.

## 3. Publication-control verification

The following current-main files were checked after the update:
- `pages/013_bits-bytes-and-binary.md`
- `topics/DNAI-013-bits-bytes-and-binary.md`
- `assets/README.md`
- `README.md`
- `BOOK_DEVELOPMENT_ROADMAP.md`
- `CONTEXT_HANDOFF.md`
- This publication pass record.

Verified:
- DNAI-013 front matter says `page_status: published` and `visual_status: author-approved`.
- The reader page contains no draft-only notice.
- Its image and topic-blueprint paths are the expected relative paths.
- The topic blueprint records teaching-text, visual-brief and visual-note approval and links to the published page.
- DNAI-013 appears in the selected-artwork index and its binary register entry says selected for the published reader page.
- The root README lists DNAI-013 among published pages and no longer lists DNAI-012 or DNAI-013 as unpublished placeholders.
- Roadmap and handoff current counts have been updated.
- The live tree contains all expected files and 31 PNG assets.

A stale README state was discovered during this verification (18 published pages; DNAI-012 incorrectly listed as an editorial placeholder). It was corrected before this pass was closed.

## 4. Existing high-priority controls carried forward

These are known issues from earlier recorded audits and are not silently resolved by this pass:
1. **DNAI-018 and DNAI-112:** two preserved v01 image files depict the opposite concepts from their filenames. Both remain unselected and publication-blocked. Do not rename, overwrite, delete or embed them.
2. **DNAI-054:** the visual must distinguish operational/behavioural signals from lineage and dependency context used for diagnosis and impact analysis.
3. **DNAI-064:** the visual must distinguish the gradient (steepest local increase) from the negative-gradient direction used for minimisation.
4. **DNAI-016/017:** reader-page placeholders remain without selected production artwork.
5. **Embedded legacy identifiers:** a later controlled artwork-only pass is needed to reconcile visible FND labels inside images with permanent DNAI identifiers. This must not alter approved illustration or silently change concept meaning.
6. **Print readiness:** image pixel dimensions, effective print resolution, paper stock, colour reproduction, binding comfort, page count and cover/spine remain unproven by physical prototypes.

## 5. Multi-pass holistic review programme

The programme is intentionally separated into passes so each review has a clear unit of work, evidence and exit criteria. Completed historical audits are reused as evidence, not falsely presented as fresh final approval.

| Pass | Review focus | Planned coverage | Exit evidence |
|---|---|---|---|
| 01 | Publication and repository control baseline | Live tree, publication states, DNAI-013 integration, known blockers | This report; current inventory reconciled |
| 02 | Knowledge architecture and learning journey | Nine Parts, 132-concept sequence, prerequisite graph, concept boundaries, missing/duplicated responsibilities | Architecture/dependency audit with proposed corrections |
| 03 | Topic blueprint SME audit — foundations and computer/software concepts | DNAI-001–026, in small batches | Concept-by-concept accuracy, beginner comprehension, examples, limits and visual brief findings |
| 04 | Topic blueprint SME audit — working with data and organising data | DNAI-027–057 | Same gates; cross-concept overlap and dependency checks |
| 05 | Topic blueprint SME audit — analytics, mathematics and statistics | DNAI-058–075 | Same gates; mathematical notation, assumptions and conceptual sufficiency |
| 06 | Topic blueprint SME audit — machine learning | DNAI-076–093 | Same gates; model lifecycle, statistical validity and ML terminology |
| 07 | Topic blueprint SME audit — deep learning and generative AI | DNAI-094–112 | Same gates; model architecture, inference, retrieval, evaluation, operations and limitations |
| 08 | Reader-page editorial and technical audit | All 19 published pages plus 2 placeholders and 2 blocked-page records | Companion text deepens the visual, correct navigation, factual precision, no missing essential explanation |
| 09 | Visual storytelling and artwork audit | Every available topic PNG, selected versions, retained versions and cover exploration | Actual image inspection at thumbnail, intended page size and detail scale; semantic/layout/spelling/legibility findings |
| 10 | Cross-book coherence and repetition audit | Concepts, Parts, examples, terminology, running examples and hand-offs | Redundancy/gap map and consistent terminology without forced uniformity |
| 11 | Repository, links, assets and traceability audit | All Markdown references, image paths, IDs, statuses, indexes, templates and historical records | Automated and manual validation with reproducible checks |
| 12 | Production and physical prototype readiness | Print dimensions, resolution, colour, paper, binding, cover and page-count model | Evidence-based production specification and prototype acceptance criteria |
| 13 | Integrated release audit | Complete reader journey and all approved assets/pages | Release checklist, open-risk register and final author checkpoint |

### Review discipline

- Review in manageable batches and record exact file/concept coverage. Do not claim all 112 blueprints were line-edited when only a structural scan was performed.
- Reuse completed Readiness Pass 0–4, Integration Passes 02–04, asset audits and reader-page audits as evidence. Revalidate their current conclusions where later repository changes may have superseded them.
- Review each concept as a first-principles teacher and technical SME: definition, mechanism, assumptions, examples, limitations, prerequisites, neighbouring concepts and common misconceptions.
- Review each visual as an illustrator and visual storyteller: focal point, visual metaphor, spatial grammar, sequence, arrows, grouping, hierarchy, legibility, density, conceptual independence and whether the drawing teaches rather than decorates.
- Inspect actual rendered image binaries; a filename, author approval or metadata check is not a substitute for visual inspection. Author-approved artwork is not to be silently altered.
- Do not force a fixed word count, layout, visual metaphor or text-to-art ratio across unlike concepts.
- Keep durable source-of-truth documents clear and minimal. Avoid duplicative dashboards and cosmetic restructuring.
- For every pass, record completed coverage, findings, severity, proposed changes, changes actually made, verification method, limitations and next pass.
- Preserve approvals, historical records, all previous asset versions and the direct-to-`main` workflow. No destructive image operation or mass rewrite without evidence and a clear audit trail.

## 6. Scope limitations of Pass 01

This pass verifies publication metadata, key cross-file DNAI-013 references, repository inventory and the recorded blocker baseline. It does **not** claim:
- A line-by-line SME audit of all 112 topic blueprints.
- A fresh complete audit of all 132 concept positions and prerequisites.
- A full copy-edit of all 19 published reader pages.
- A new visual inspection of every PNG binary.
- A complete current exhaustive relative-link scan of all 219 Markdown files.
- Print-resolution or physical-prototype readiness.

These are explicit later pass responsibilities.

## 7. Next pass

**Pass 02 — Knowledge Architecture and Learning Journey Audit.** Re-read the canonical `KNOWLEDGE_ARCHITECTURE.md`, `PROJECT_BIBLE.md` and the relevant completed Readiness Pass 1–3 records. Then examine all 132 concept entries, Part boundaries, prerequisites and hand-offs as one connected curriculum. Identify true dependency gaps, premature concepts, duplicated teaching jobs, missing bridge concepts and unstable or trend-dependent framing. Do not renumber or restructure the nine-Part architecture unless the evidence demonstrates a material learning failure. Present the proposed changes and their rationale before applying any architecture changes.

---

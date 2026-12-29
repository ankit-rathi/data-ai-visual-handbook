# Pass 0 — Repository and Production Baseline

**Project:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi  
**Audit date:** 28 December 2026  
**Branch:** `main`  
**Baseline commit:** `c69bb4c6ec223f3bb719e4a09d0d9738621e3e36`  
**Status:** Complete — baseline verified; one inventory correction integrated

## 1. Purpose

Establish a reliable starting point for the World-Class Book Readiness Programme. This pass verifies the repository's current structure, inventories its major content families, checks that the main source-of-truth boundaries are understandable, identifies stale or conflicting status information, and defines recurring repository-quality checks for all subsequent passes.

This is a repository and production baseline. It is not the 132-concept editorial audit, a line-by-line review of every topic, a visual inspection of every PNG, or a print proof.

## 2. Verified repository inventory

The recursive Git tree at the baseline commit contains 231 entries, including directories.

| Area | Verified inventory | Notes |
|---|---:|---|
| Canonical learning architecture | 1 file | `KNOWLEDGE_ARCHITECTURE.md` |
| Planned concepts | 132 | Across nine Parts |
| Topic blueprints | 112 | Continuous coverage DNAI-001–DNAI-112 |
| Topic blueprints still to author | 20 | DNAI-113–DNAI-132 |
| Reader-facing Markdown pages | 23 | 14 published pages and 9 placeholders |
| Part overview/recap pages | 14 | Parts 1–7; Parts 8–9 remain |
| PNG assets | 24 | Includes one separate cover exploration; topic artwork and retained versions are catalogued in `assets/README.md` |
| Reusable templates | 5 | Topic, visual note, Part overview/recap and book page |
| Historical/review records | 35 | In `pilot/`; archive, not live dashboard |
| Root-level documents | 8 | Project orientation, architecture, standards, roadmap and handoff |

The 112 topic filenames cover every identifier from DNAI-001 through DNAI-112 without a missing number. The canonical architecture contains 132 planned concepts; therefore the remaining 20 blueprints are DNAI-113–132.

The 23 reader pages comprise 14 published pages and nine explicitly identified placeholders (DNAI-009–17). The 14 Part pages comprise overview/recap pairs for Parts 1–6 and drafts for Part 7.

## 3. Structure and source-of-truth assessment

The current directory structure is fundamentally sound and should be retained:

- `topics/` — concept teaching blueprints and visual briefs.
- `pages/` — reader-facing concept pages and clearly marked placeholders.
- `parts/` — Part-level orientation and synthesis pages.
- `assets/` — author-approved artwork and retained approved versions.
- `templates/` — reusable authoring and production templates.
- `book-pages/` — non-concept publication-page register.
- `pilot/` — historical evidence, audits and decision records.

The eight root documents have distinct stated responsibilities. The README and Context Handoff direct contributors to the canonical architecture, Project Bible, Roadmap and visual production plan. The Roadmap explicitly owns current editorial status; the pilot archive is not intended to be a second status dashboard.

**Decision:** Do not reorganise folders, introduce another project-management layer, or split the topic/page/assets structure. No evidence from this baseline justifies that complexity.

## 4. Findings and actions

### F0-01 — Stale teaching-blueprint inventory

**Finding:** `book-pages/README.md` stated that 104 teaching blueprints existed, while the live repository contains 112 topic files (DNAI-001–112).

**Impact:** A reader or contributor using the publication register would receive an incorrect project inventory.

**Action:** Corrected the count to 112. The architecture remains 132 concepts; 20 blueprints remain to be authored.

**Status:** Resolved in this pass.

### F0-02 — Repository has many historical records, but a clear archive boundary

**Finding:** `pilot/` contains 35 records. This is substantial, but the README and Context Handoff identify it as historical evidence rather than the live status dashboard.

**Decision:** Retain the records. Do not consolidate or delete them merely to reduce file count. Future work should add a pass record only when it captures decisions/evidence not already held in canonical files. The Roadmap remains the current status source.

**Status:** Accepted; monitor during recurring audits.

### F0-03 — Part 9 visual series label is unresolved

**Finding:** The Project Bible explicitly says the Part 9 series label is not confirmed and must not be invented.

**Action:** Preserve this as a production gate. Confirm centrally before Part 9 visual briefs are approved or images generated.

**Status:** Open dependency; no speculative label added.

### F0-04 — Book-wide image production is correctly gated

**Finding:** Editorial readiness and image-production release are separated in the Visual Production Plan. Existing approved images and versions are catalogued, and the DNAI-054/DNAI-064 required revisions plus optional DNAI-044 refinement are tracked separately.

**Decision:** Preserve the separation. Pass 0 does not release mass image production and does not change any artwork approval.

**Status:** Accepted; visual release remains pending.

### F0-05 — Reader-page and Part-page coverage is partial but visible

**Finding:** The repository has 14 published reader pages, nine placeholders and Part overview/recap coverage through Part 7. The indexes distinguish published, draft and planned material.

**Decision:** Keep placeholders clearly marked and do not imply that all 132 reader pages exist. Future navigation checks should verify links against the actual published sequence, not merely the planned architecture.

**Status:** Accepted; recurring check required.

### F0-06 — Publication format remains an unresolved upstream dependency

**Finding:** Page count, final pagination, spine, binding and print specifications are intentionally not fixed in the book-page register and publication system.

**Decision:** Do not invent page numbers, spine dimensions or print specifications. The print/digital division and physical prototype must be settled before final layout and pagination.

**Status:** Open; addressed in publication-design workstream.

## 5. Recurring repository-quality audit — applies to every subsequent pass

Every major pass must include a proportionate repository audit alongside its book-content audit. Check:

1. **Findability:** Can the author or a new collaborator identify the right starting point and the next action without reading every document?
2. **Single source of truth:** Does each important fact/status have one canonical home? Are other documents linking to it rather than maintaining competing copies?
3. **Structural simplicity:** Are folders, files, templates and registers necessary? Remove duplication, not evidence or useful context.
4. **Completeness:** Are all required topics, pages, assets, Part pages and publication elements represented in their proper inventories?
5. **Status integrity:** Do draft, approved, candidate, published and deferred states agree across the relevant files?
6. **Navigation:** Do README, indexes, internal links, previous/next links and image references resolve to the correct destinations?
7. **Production traceability:** Can an approved image be traced to its concept, version, visual brief and author approval? Are candidates kept separate?
8. **Maintainability:** Can the next contributor follow the workflow from the README and canonical instructions without relying on obsolete pilot records?
9. **Change discipline:** Are edits limited to the actual issue? Are approved content and artwork preserved? Are changes committed directly to `main` and verified?
10. **Reader usability:** Does the public-facing repository make it obvious what is published, what is supplementary, and what remains in development?

Do not create a separate audit document for every tiny check. Record findings in the active pass record and update the canonical document that owns the affected information. Create a distinct repository audit record only when the findings are substantial or reusable.

## 6. Baseline decisions

- Preserve the nine-Part, 132-concept architecture.
- Preserve the existing top-level folder structure.
- Keep `KNOWLEDGE_ARCHITECTURE.md` as the sole canonical learning sequence.
- Keep `BOOK_DEVELOPMENT_ROADMAP.md` as the sole current progress and next-action source.
- Keep `PROJECT_BIBLE.md` as the enduring teaching and identity standard.
- Keep `VISUAL_PRODUCTION_PLAN.md` as the image-production and release-gate standard.
- Keep `pilot/` as an evidence archive, not a live dashboard.
- Continue direct commits to `main`; do not create branches for routine project work.
- Preserve approved artwork and all earlier approved versions.

## 7. Scope limitations

This pass verified the complete recursive file inventory and inspected the main repository orientation, governance, architecture, production, asset and publication-register documents. It did not inspect all 112 topic files line by line, all 23 reader pages in full, all 35 historical records, every PNG at print size, or rendered GitHub pages in a browser. Those checks belong to the relevant editorial, visual, navigation and publication passes.

## 8. Completion

Pass 0 is complete. The baseline is established, the stale 104-versus-112 inventory has been corrected, and recurring repository-quality checks are now part of the programme.

**Next:** Pass 1 — complete editorial architecture audit, with a repository usability and source-of-truth check included.

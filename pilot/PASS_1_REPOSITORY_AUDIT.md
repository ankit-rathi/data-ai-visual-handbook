# Pass 1 — Repository-wide inventory and governance audit

**Date:** 27 December 2026  
**Status:** Complete  
**Scope:** Repository structure, document authority, current-state reporting, stale references and production governance. This pass does not claim that the teaching content, every visual brief or every image has been fully audited.

## 1. Repository baseline

The repository contains 103 tracked files at the start of this pass.

| Area | Files | Audit observation |
|---|---:|---|
| Root project documents | 6 | Clear separation of orientation, architecture, editorial principles, production workflow and handoff |
| `topics/` | 45 | Blueprints exist for DNAI-001–43 and DNAI-111–112 |
| `pages/` | 22 | 13 published reader pages and 9 editorial placeholders (DNAI-009–17) |
| `assets/` | 22 | README plus 21 PNGs, including selected artwork, earlier versions and one cover exploration |
| `templates/` | 2 | Topic blueprint and visual-note prompt |
| `pilot/` | 6 | Historical pilot and audit records plus Pass 5–8 records |

The canonical architecture contains 132 candidate concepts. Only 45 topic blueprints currently exist. DNAI-044–110 and DNAI-113–132 remain to be authored. This is an intentional work-in-progress, not a repository defect, but the distinction must remain explicit in project status.

## 2. Governance model — accepted

The repository has a sound source-of-truth structure:

- `KNOWLEDGE_ARCHITECTURE.md`: sole canonical Table of Contents, learning map and concept sequence.
- `PROJECT_BIBLE.md`: enduring teaching principles and shared visual identity.
- `VISUAL_PRODUCTION_PLAN.md`: readiness tracks, release gates and change control.
- `topics/`: concept-level teaching and visual-production blueprints.
- `pages/`: reader-facing explanations and navigation; placeholders are not published content.
- `assets/`: author-approved visual notes and retained versions.
- `templates/`: reusable authoring and image-generation instructions.
- `pilot/`: historical decisions, audits and completion records.
- `README.md`: project orientation and concise published-page index, not a competing TOC.

This model aligns with the book's principles and should be preserved. Later passes should fix content at its narrowest correct source rather than copying the same rules into more documents.

## 3. Material findings corrected in this pass

### A. Stale handoff document

**Finding:** `CONTEXT_HANDOFF.md` described DNAI-019–43 as drafts awaiting review, said DNAI-018 had no image, and described the Part 3 series label as unconfirmed. These statements contradicted Pass 6–8 approvals, the current assets and the Project Bible.

**Correction:** Rewrote the handoff around the current source-of-truth documents and verified project snapshot. It now distinguishes the 132-concept architecture from the 45 existing blueprints, lists the 13 published pages and selected artwork, records completed Part 2/3 and DNAI-111/112 approvals, and identifies DNAI-044 as the next editorial sequence.

### B. Incomplete asset index

**Finding:** `assets/README.md` listed only five visual notes even though 13 published reader pages select approved artwork. It therefore did not function as a reliable asset index.

**Correction:** Added all 13 selected artwork files and their exact versions. Earlier versions are explicitly retained as history. The cover exploration is separated from concept visual notes so it is not implicitly treated as a topic page.

### C. Obsolete pilot paths and instructions

**Finding:** `PILOT_PLAN.md` still referred to obsolete unnumbered paths `pages/data.md` and `pages/information.md`, and presented the original two-page pilot as if it were the current workflow.

**Correction:** Reframed it as a historical record, linked the current canonical pages DNAI-004 and DNAI-005, and directed all current production decisions to `VISUAL_PRODUCTION_PLAN.md`.

### D. Stale architecture status

**Finding:** `KNOWLEDGE_ARCHITECTURE.md` described DNAI-111/112 as unapproved drafts, repeated the 132-concept planning statement, and presented the original Data/Information pilot as current.

**Correction:** Updated DNAI-111/112 status to reflect Pass 6 approvals and DNAI-112's published page, removed the duplicate sentence, and renamed the original pilot section as historical.

### E. Production-plan sequencing contradictions

**Finding:** `VISUAL_PRODUCTION_PLAN.md` still instructed the project to complete the Part 3 final coherence review even though Pass 8 had completed it. It also placed pilot generation after the gate that the pilot itself is intended to test, and directed sequential authoring back to DNAI-019.

**Correction:** Updated immediate next work to begin Part 4 at DNAI-044, clarified that the representative evaluation pilot is the evidence for passing its gate, and corrected the status of DNAI-018/111/112 artwork.

## 4. Structural and editorial observations carried forward

These are not defects to solve by indiscriminate restructuring:

- The nine-part, 132-concept architecture remains the canonical plan. No sequence change is justified by this inventory pass.
- The current 45-blueprint coverage is concentrated in DNAI-001–43 plus DNAI-111/112. The un-authored ranges are substantial and should be completed in coherent editorial batches.
- The 9 DNAI-009–17 files are placeholders. They must not be presented as published pages or filled with invented explanations before their editorial and artwork gates.
- There are 13 published pages and 13 selected approved visuals. The asset folder also retains older versions; those should not be deleted merely to simplify the folder.
- The cover exploration needs a separate cover-development/approval decision. It is not part of the one-concept/one-visual-note inventory.
- The book-wide visual identity still has parameters explicitly awaiting representative-pilot validation. Do not describe the identity/prompt as frozen or authorise scaled production prematurely.
- The original Data/Information pilot and first-eight audit remain useful historical evidence, but their older instructions must not supersede the current production plan.

## 5. Deferred to later passes

| Pass | Work remaining |
|---|---|
| 2 — Learning architecture | Review all nine parts, prerequisites, topic boundaries, transitions, completeness and the un-authored concept ranges. |
| 3 — Topic blueprints | Audit the 45 existing blueprints for teaching quality, metadata, status, visual-brief completeness, terminology and coherence; then establish a controlled authoring standard for future topics. |
| 4 — Reader experience | Audit all 13 published explanations and 9 placeholders against their blueprints, images, sequence and navigation. |
| 5 — Visual production | Audit the Project Bible, prompt, templates, image naming/versioning and representative-pilot requirements as one operational system. |
| 6 — Pilot and decision records | Reconcile historical records, approval claims, open decisions and current status. |
| 7 — Integration | Verify all references, statuses, counts, navigation, selected assets and release-readiness claims across the repository. |

## 6. Files changed

- `CONTEXT_HANDOFF.md`
- `assets/README.md`
- `PILOT_PLAN.md`
- `KNOWLEDGE_ARCHITECTURE.md`
- `VISUAL_PRODUCTION_PLAN.md`
- `pilot/PASS_1_REPOSITORY_AUDIT.md` (this record)

## 7. Pass outcome

**Pass 1 is complete.** The repository's document authority and folder responsibilities are coherent. The material stale-state, incomplete-index and obsolete-path issues found during inventory have been corrected. No architecture, topic ID, approved image or published reader page was removed or reordered.

This is a governance and inventory pass only. It does not certify the 45 blueprints, 13 reader explanations, visual assets or the full 132-concept learning architecture as fully audited.

**Next:** Pass 2 — learning-architecture audit, followed by the topic-level and reader-experience audits.

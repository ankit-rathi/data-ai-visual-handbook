# Pass 5 — Visual production system audit

**Date:** 27 December 2026  
**Status:** Complete  
**Scope:** Project Bible, reusable visual-note prompt, topic blueprint template, visual production plan, asset-folder rules and consistency of the end-to-end image/reader-page workflow.

## 1. Overall assessment

The visual production system is fundamentally sound and aligned with the book's vision:
- one worthwhile concept receives one concept-led 16:9 visual note;
- the visual note teaches the central mental model;
- the companion reader page deepens the explanation;
- visual consistency is maintained through identity invariants, not a rigid repeated layout;
- teaching approval, visual-brief approval, evaluation pilots and book-wide production release are separate decisions;
- only author-approved images belong in `assets/`, and earlier versions are preserved.

The Project Bible remains the canonical visual and teaching standard. The reusable prompt operationalises it; the topic template captures concept-specific editorial decisions; the Visual Production Plan governs release gates and change control. No competing source of visual policy is needed.

## 2. Material inconsistencies corrected

### A. Reader-page filename mismatch in the topic template

**Finding:** `TOPIC_TEMPLATE.md` described reader pages as `pages/[slug].md`, but the actual repository convention is a three-digit architecture position, underscore and slug, for example `pages/018_algorithms.md`.

**Correction:** Updated the template to use `pages/NNN_slug.md` with examples. Added the same canonical naming rule to the Project Bible. The exact `DNAI-XXX` topic ID remains in front matter.

### B. Unconfirmed visual series labels for four parts

**Finding:** The Project Bible listed confirmed labels for Parts 1, 2, 3, 7 and 8, but did not explicitly state what to do for Parts 4, 5, 6 and 9.

**Correction:** Added an explicit rule: labels for Parts 4, 5, 6 and 9 are not yet confirmed. Do not invent them in future topic briefs or images. Confirm each label centrally before approving its visual briefs or generating artwork.

### C. Stale representative-pilot candidate set

**Finding:** The Visual Production Plan still described DNAI-018 Algorithms and DNAI-112 Human-Centred AI Applications as candidates for fresh pilot generation. Both already have author-approved images in `assets/`. DNAI-025, DNAI-028 and DNAI-037 also have approved images. Regenerating these concepts just to satisfy the pilot sequence would violate the preserve-approved-artwork rule and would not test an ungenerated candidate.

**Correction:** Replaced the stale examples with a proposed fresh evaluation set:
- DNAI-038 — Data Pipelines and Orchestration (process/system).
- DNAI-019 — Data Structures (abstract/relational).
- DNAI-111 — Deploying and Operating Generative AI Systems (GenAI lifecycle and Part 7 identity).

All three have approved teaching text, approved visual briefs and confirmed series labels, and none has an image yet. The set is explicitly a proposal requiring author confirmation and release before generation. Existing approved images remain references, not fresh candidates.

### D. Pilot/production revision version ambiguity

**Finding:** The reusable prompt correctly required evaluation-only filenames and no production asset version reservation in pilot mode, but its general revision instruction could be read as requiring a production version number for an evaluation candidate.

**Correction:** Clarified that evaluation candidates always use evaluation-only filenames and do not consume/reserve production versions; the exact next approved version number applies to production revisions.

### E. Topic template status and production traceability

**Finding:** The template did not offer an explicit “Evaluation candidate” image state, and its reader-page status vocabulary did not match the repository's `editorial-placeholder` / `published` distinction. The production plan also requires recording identity/prompt versions and generation details, but the topic template had no place for them.

**Correction:** Updated the template statuses and added an optional production-record section for execution mode, identity baseline, prompt revision, generation date, candidate location, selected approved image and approval date. The section is completed only when image work begins; it does not add a pre-production burden to every blueprint.

### F. Cover exploration exception in the asset index

**Finding:** The assets folder includes `data-ai-handbook-cover-v01.png`, which is not a topic visual note and should not be mistaken for an approved concept image.

**Correction:** Clarified in `assets/README.md` that this is a non-topic exception, separate from the selected approved concept-image index. Its cover approval/production status remains a separate decision.

## 3. System consistency review

### Project Bible

The following remain coherent and are retained:
- exact part label, topic ID and full concept title hierarchy;
- warm off-white paper, hand-drawn pencil/fineliner character and restrained pastels;
- flexible concept-led composition and a natural reading path;
- no filler, rigid panel counts, equal word counts or visual-density quotas;
- teaching accuracy before visual style;
- complementary visual-note and reader-page responsibilities;
- three-scale visual review and adjacent-concept comparison;
- manual-upload approval and version preservation;
- separate editorial and illustration readiness tracks.

The palette, lettering, line weight, paper texture, safe margins and print-size legibility thresholds remain provisional until the representative pilot is accepted. No production identity freeze is claimed.

### Reusable visual-note prompt

The prompt correctly separates EVALUATION PILOT from PRODUCTION. Pilot generation is allowed only for a topic with approved teaching, approved visual brief and confirmed series label; candidates remain outside `assets/`. Production mode requires explicit book-wide release, approved versions and a passed representative pilot.

No prompt rewrite was needed beyond version-number clarification.

### Topic blueprint template

The template captures identity, teaching responsibility, boundaries, visual brief, companion-page responsibilities and review/approval state. It now uses the canonical reader-page naming convention and can record production traceability when applicable.

### Visual Production Plan

The staged gates are internally consistent:
- complete teaching before visual briefs;
- approve briefs before generation;
- validate provisional identity through representative evaluation candidates;
- use the pilot to pass Gate 4, not wait for Gate 4 before starting it;
- freeze/version the production standard only after author acceptance;
- release controlled batches only after the production gate;
- preserve existing approved images and use new versions for revisions.

The fresh pilot candidate set is now aligned with the actual repository state.

### Asset folder

The selected image index lists all 13 published pages. Earlier approved versions remain preserved. Evaluation candidates and unapproved drafts must remain outside `assets/`.

## 4. Files changed

- `PROJECT_BIBLE.md`
- `templates/TOPIC_TEMPLATE.md`
- `templates/VISUAL_NOTE_PROMPT.md`
- `VISUAL_PRODUCTION_PLAN.md`
- `assets/README.md`
- `pilot/PASS_5_VISUAL_PRODUCTION_SYSTEM_AUDIT.md` (this record)

No artwork was generated, overwritten or removed. No production release or image approval was granted by this audit.

## 5. Remaining decisions

The following remain deliberately open:
1. Confirm the proposed DNAI-038 / DNAI-019 / DNAI-111 representative evaluation set before image generation.
2. Validate the remaining shared visual identity parameters through the pilot.
3. Confirm series labels for Parts 4, 5, 6 and 9 before visual-brief approval for those parts.
4. Make a separate cover design/approval decision; the cover exploration is not a topic visual note.
5. Decide final print size, paper and binding after the representative pilot.

## 6. Pass outcome

**Pass 5 is complete.** The visual production system now has consistent file naming, explicit future-series-label handling, a current proposed pilot set, unambiguous pilot/production versioning and optional traceability fields. Existing approved artwork and the provisional status of the visual identity are preserved.

**Next:** Pass 6 — pilot and decision-record audit, followed by Pass 7 — whole-repository integration and release-readiness verification.

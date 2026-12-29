# Whole-Book Readiness Pass 03 — Production Framework and Workflow Integrity

**Date:** 29 December 2026  
**Status:** Complete — production governance and workflow integrity review  
**Repository:** https://github.com/ankit-rathi/data-ai-visual-handbook  
**Branch:** main  
**Scope:** Visual production framework, editorial/illustration readiness, candidate and approval states, released identity/prompt versions, batch authorisation, image QA, asset versioning, publication integration, change control, historical pilot reconciliation and process simplicity.

## 1. Executive outcome

The production framework is **coherent and fit to continue**, with no need for a new workflow, separate dashboard, additional approval layer or image-generation campaign. The current core controls are correct:

- Teaching text and visual brief are author-approved before generation.
- Editorial readiness and illustration readiness are distinct.
- Project Bible owns the enduring visual policy; the reusable prompt operationalises it.
- Identity and prompt versions are released together.
- Evaluation candidates remain outside `assets/`.
- Only author-approved images are integrated as selected production artwork.
- Manual author-reviewed uploads are approved under the standing rule, subject to filename/content/technical exceptions.
- Previous image versions are preserved; revisions receive a new version.
- Global, series, concept and production defects are handled at the appropriate scope.
- Reader-page publication remains a separate integration/status decision.
- No image generation is authorised by this pass.

The main improvement is to make the **current operational checkpoint** explicit and prevent historical pilot records, earlier permissions or approved briefs from being mistaken for current batch release.

## 2. Governing workflow and source-of-truth map

| Concern | Canonical authority | Operational rule |
|---|---|---|
| Teaching accuracy, beginner comprehension, concept boundary and limits | Project Bible + author-approved topic blueprint | Content and teaching scope are settled before image composition |
| Exact concept identity and learning sequence | Knowledge Architecture | DNAI key/title and sequence are repository metadata; never render IDs/Part labels on new concept artwork |
| Shared visual identity | Project Bible | Enduring identity policy; change only through controlled, evidence-backed versioning |
| Prompt execution instructions | `templates/VISUAL_NOTE_PROMPT.md` | Must match and operationalise the Bible; never independently redefine identity |
| Eligibility, evaluation, batch gates, QA, versioning and production release | Visual Production Plan | Governs visual-note generation and integration |
| Current editorial progress and next author checkpoint | Book Development Roadmap | Sole live project-status source |
| Selected artwork, versions and asset exceptions | `assets/README.md` plus topic blueprint | Register and blueprint must agree; filename alone does not prove selection |
| Reader-page embedding/publication | Reader page front matter + Roadmap | Approved image does not automatically mean page publication is complete |
| Non-concept publication pages | Book Page Production System + register | Separate lifecycle; no concept-image process should be imposed on cover/front/back matter |
| Decision history and evidence | `pilot/` records | Dated evidence archive; not a live production permission dashboard |

No competing production authority was found that warrants structural redesign. Keep this hierarchy.

## 3. Production lifecycle audit

The current staged workflow is logically ordered and retained:

1. Complete and author-approve teaching text and concept boundaries.
2. Complete and author-approve visual brief.
3. Establish and release shared visual identity/prompt.
4. Audit the selected batch, adjacent concepts and relevant cross-topic relationships.
5. Run representative evaluation candidates and document findings.
6. Freeze/release a standard and a specifically named controlled batch.
7. Generate candidates in small batches with version/prompt metadata and quality inspection.
8. Author-accept artwork, preserve prior versions, select the approved image, integrate the reader page and reconcile current registers/status.

**Assessment:** gates are well placed. The process correctly avoids using generated artwork to decide what a concept means and avoids making visual production a blocker to ongoing editorial writing.

## 4. Identity and prompt version integrity

Current released versions are **VISUAL-IDENTITY v1.1** and **VISUAL-PROMPT v1.1**, author-approved 29 December 2026.

The governing standard and reusable prompt are aligned on the critical invariants:

- Landscape, exactly 16:9 for new final PNGs, with safe inset.
- Warm cream/off-white paper, restrained texture, pencil/fineliner and restrained pastel palette.
- Exact brand mark **FROM DATA TO DECISIONS** and exact full concept title.
- No DNAI key, Part number/title, series label, reading-order or page number on new concept artwork.
- Concept-led composition; no fixed grid, panel, word or annotation quotas.
- Beginner clarity without oversimplification; exact facts, values, units and essential qualifications.
- Meaning of arrows, direction, polarity, axes, grouping, sequence and feedback must be technically correct.
- The image teaches the central idea independently; companion text deepens rather than repeats it.
- Candidate inspection at full resolution, normal reading size and thumbnail, with adjacent concepts and companion page considered.

The Project Bible remains the policy source. The prompt remains execution guidance. Do not fork these into a third style specification.

## 5. Release and authorisation reconciliation

The current plan states that the first controlled production batch is **DNAI-009–012**, with non-image readiness recorded in Readiness Pass 5. Candidate generation and image review remain pending in the recorded checkpoint.

The author-selected five-topic evaluation set DNAI-044, 054, 064, 074 and 084 is a separate historical evaluation selection:
- DNAI-044, 054 and 064 v01 were manually uploaded and are author-approved under the standing upload rule.
- DNAI-054 and DNAI-064 require specific v02 semantic corrections before reader-page publication.
- DNAI-044 v02 remains optional.
- DNAI-074 and DNAI-084 remain ungenerated according to the current plan.
- The five-topic selection does not freeze the identity or release book-wide production.

The later proposed three-topic evaluation set (DNAI-038, DNAI-019, DNAI-111) has been partly exercised through prior evaluation work. Those candidates are not author-approved production assets unless separately accepted and integrated. DNAI-111 was reused from the Library; DNAI-019 has an evaluation candidate; DNAI-038 remains ungenerated. This history does not create a new batch release.

Earlier topic-specific image permissions and approved visual briefs do not override the current book-wide release gate. Correctly named, author-reviewed manual uploads remain a separate approval path already established in policy.

## 6. Candidate, approval and publication states

The following states must remain distinguishable:

- **Brief approved:** topic teaching and visual direction accepted.
- **Illustration eligible:** topic satisfies non-image readiness and is in an authorised batch.
- **Evaluation candidate:** generated for assessment; not a selected production asset.
- **Author-approved artwork:** author accepts the image or it qualifies under the explicit manual-upload rule.
- **Selected artwork:** canonical image chosen in blueprint and register for current use.
- **Reader-page published:** companion text, image, metadata and reader navigation are complete and the page is declared published.
- **Book-wide production released:** applicable global gates and author checkpoint permit broader generation/integration.

No automatic transition should be inferred from the presence of a PNG or from approval of the topic's text/brief.

## 7. Asset integrity, versioning and exception handling

The preservation and correction rules are strong:

- Never overwrite or delete prior approved versions.
- Use the next version number for a revision.
- Keep unapproved candidates outside `assets/`.
- Do not promote mismatched filename/content assets.
- Preserve DNAI-018 / DNAI-112 swapped v01 binaries and keep both pages blocked.
- DNAI-054 and DNAI-064 need their specified v02 corrections.
- DNAI-044 v02 is optional, not a blocking defect.
- Existing legacy embedded labels/IDs are not an automatic regeneration queue; revise only for a material accuracy, comprehension, identity or production defect.
- A global identity change requires central standard/prompt update and impact review of all affected briefs/assets, not indiscriminate regeneration.

These rules protect traceability and avoid unnecessary rework.

## 8. Quality assurance and defect routing

The prompt and production plan cover the main checks: fidelity, wording, values/units, diagram semantics, qualifications, title/brand, legibility, spelling, composition, identity and format.

Classify defects before repair:
- **Global:** shared style, lettering, palette, margins or prompt defect → standard/prompt update, impact analysis, affected brief review.
- **Series-level:** confirmed series convention → update only affected series briefs/assets.
- **Concept-level:** inaccurate relationship, example or boundary → correct topic brief and regenerate only if its image is affected.
- **Production-level:** crop, malformed text, illegible rendering or export issue → repair affected candidate/asset without altering teaching architecture.

A candidate should be rejected or held when a meaning-changing ambiguity cannot be resolved from the approved brief. Image QA must not silently author content.

## 9. Historical records and status drift

Historical evaluation reports, earlier pilot results, identity recommendations and author permissions remain useful evidence. They are not current global release authority unless the live plan explicitly says so.

Current governing documents should state:
- Released identity/prompt versions.
- The currently named batch.
- Whether candidate generation has started, candidates exist, author review is pending, or production acceptance is complete.
- Known corrections/exceptions.
- The next author checkpoint.

Historical reports should preserve their date, scope, candidates and decisions. Do not rewrite old reports to align their status with the present. Update the Visual Production Plan, Roadmap and Handoff when live status changes; update asset register/topic/page only when an asset or publication state changes.

## 10. Simplicity and efficiency recommendations

1. Keep the current eight-stage workflow; do not add a new gate or dashboard.
2. Use the named batch as the operational release boundary; topic-level brief approval alone is not generation permission.
3. Record candidate metadata consistently: topic ID/title, candidate/asset version, identity version, prompt version, generation date, review state and final disposition.
4. Keep candidate files outside `assets/`; only approved artwork is integrated.
5. Keep the author checkpoint explicit and stop after the pass; do not continue into Pass 04 or begin image generation automatically.
6. Continue text and reader-page work in parallel with image production.
7. Maintain a concise current checkpoint in the Roadmap and Handoff; detailed findings remain in the dated report.
8. Do not create an extra production tracker when the existing plan, Roadmap and asset register already cover the same facts.

## 11. Completion boundary

Pass 03 is complete as a **production framework and workflow integrity review**. The current policy and prompt were inspected for alignment; release boundaries, asset states, approval semantics, QA, versioning, historical permissions and efficiency were reconciled.

This pass did not:
- Generate, edit or inspect new candidate images.
- Approve any evaluation candidate.
- Release a new image-generation batch.
- Change a teaching text, topic visual brief, concept ID or Part sequence.
- Change any asset binary or selected artwork.
- Publish a reader page or change author approval.
- Conduct full pixel-level or print-proof QA across all 31 live PNG assets.

**Next:** Whole-Book Readiness Pass 04 — Knowledge Architecture and Learning Journey. Revalidate the canonical 132-concept sequence and Part transitions against the current topic blueprints, prerequisite relationships and reader experience. Preserve all approvals and stop for author review.

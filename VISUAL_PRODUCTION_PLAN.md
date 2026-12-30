# Visual Production Plan

**Project:** The Visual Handbook of Data & AI  
**Status:** VISUAL-IDENTITY v1.1, VISUAL-PROMPT v1.3 and VISUAL-REFERENCE-LOCK v1.2 current (brand-only artwork identity); Whole-Book Readiness Pass 01 complete; controlled image production remains governed by existing batch gates  
**Applies to:** All concepts and all new or revised visual-note images  
**Canonical companions:** [Project Bible](PROJECT_BIBLE.md), [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md), [Reusable Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md)

## Purpose

Image generation is a costly production operation. The project should therefore resolve teaching, visual direction and shared identity in text before committing to large-scale image production. The objective is to avoid discovering a global inconsistency after many images have been generated and then having to reproduce or revise them individually.

This plan changes the production sequence, not the book's editorial principles, learning architecture, topic order, one-concept-per-page model, companion-page model or established hand-drawn visual direction.

## Visual-reference lock — cross-account requirement

The canonical reference policy is [VISUAL_REFERENCE_STANDARD.md](VISUAL_REFERENCE_STANDARD.md), currently VISUAL-REFERENCE-LOCK v1.2. The seven DNAI-001–007 images form Foundational Reference Set v1.0. DNAI-002 — Observation and Measurement is the author-selected primary master. Every generation requires the actual master PNG as an image input. Previous/next approved images are optional continuity aids, not routine prerequisites; use them when they materially help with a specific cross-page visual requirement. Follow the [Cross-account Visual Generation Session Kit](VISUAL_GENERATION_SESSION_KIT.md). Repository access, filenames and URLs do not count as supplying the mandatory master image.

## Two independent readiness tracks

A topic can be editorially complete without being released for illustration.

- **Editorial readiness:** teaching text is accurate, appropriately scoped, connected to prerequisites and adjacent topics, and author-approved.
- **Illustration readiness:** its visual brief is approved, the concept's teaching content and boundaries are settled, the book-wide standards are frozen, and the relevant production batch has passed the release gate. Part/series labels are not an artwork prerequisite.

Do not use an image-generation result to decide what a concept means, what belongs in its teaching text or what the book-wide visual identity should be.

### Author-reviewed manual uploads are production approvals

A correctly named topic PNG that the author manually uploads to `assets/` after their own review is treated as author-approved production artwork, provided it actually depicts the named concept and is not explicitly labelled as a candidate. No separate approval message or evaluation-only downgrade is required. Integrate that image into the canonical topic blueprint, asset register and reader page; complete the companion explanation and reader-safe navigation; and update the Roadmap and handover. Preserve the uploaded binary and all earlier versions. A filename/content mismatch, known technical defect, corruption or explicit `candidate` designation remains an exception and must not be promoted automatically.

This rule applies to artwork the author has already generated, reviewed and uploaded. It does not release new image generation beyond the named controlled batch, change the global production gate or turn an evaluation candidate into an approved asset.

## Staged workflow and release gates

### Stage 1 — Complete the teaching architecture and blueprints

- Keep KNOWLEDGE_ARCHITECTURE.md as the single canonical Table of Contents and learning map.
- Complete the topic blueprints in the architecture's existing order.
- Review each topic against its prerequisites, previous and next concepts, related concepts elsewhere, teaching boundaries and part hand-offs.
- Apply the five teaching responsibilities in PROJECT_BIBLE.md: Understand, Connect, See it work, Recognise why it matters, Know its limits. These are review responsibilities, not fixed sections or quotas.
- Resolve overlap, gaps, premature teaching, terminology and example continuity in text.
- Author-approve teaching text before approving its visual brief.

**Gate 1 passes when:** the planned teaching scope is stable enough that image composition will not be used to resolve conceptual questions. A topic can still receive later editorial corrections when evidence warrants them; approval is not a ban on improvement.

### Stage 2 — Complete all topic visual briefs

For every concept intended to receive a visual note, define in text:
- Exact internal concept ID and title (repository metadata); render only the exact brand mark and concept title on the artwork.
- The central mental model and the single primary teaching responsibility of the image.
- Primary example or visual metaphor, with exact facts and values.
- Essential wording, labels, takeaway and natural reading path.
- Important qualifications that must remain visible to avoid misleading the reader.
- What belongs on the companion reader page.
- Explicit omissions: previous concepts not to reteach and later concepts not to introduce.
- Concept-specific composition freedom; no fixed panel count or mandatory layout.

Review each brief beside the previous and next concepts and against related concepts. Check the set for repeated metaphors, visual monotony, inconsistent terminology, contradictory claims and missing conceptual hand-offs.

**Gate 2 passes when:** every planned visual brief is approved against approved teaching text, and all known cross-topic conflicts have been resolved in text.

### Stage 3 — Establish the provisional shared visual identity

Use PROJECT_BIBLE.md as the canonical source for enduring identity rules. The reusable prompt operationalises those rules; it must not become a competing source of visual policy. The brand-only identity has been author-approved and released as VISUAL-IDENTITY v1.1 with VISUAL-PROMPT v1.3. It is the current baseline, not a provisional recommendation. Reopen it only through documented change control when evidence justifies a new version.

The frozen identity must make the following explicit:
- Page format and safe margins.
- Warm paper treatment and texture.
- Pencil/fineliner line character and level of hand-drawn irregularity.
- Restrained palette, including whether colours have consistent semantic roles.
- Lettering and typography hierarchy, including the brand mark, concept title, annotations and optional takeaway.
- Brand mark treatment and exact concept-title rendering. DNAI IDs and Part/series metadata are never rendered on concept artwork.
- Contrast, text size and legibility expectations at normal reading size.
- Illustration character, diagram conventions, arrows, symbols and visual metaphors.
- Rules for recurring characters/examples, including when not to use them.
- Composition flexibility: one dominant visual and a natural reading path, without forcing identical layouts.
- Rules for visual density, whitespace, annotations and the image/companion-page division.

Do not add decorative rules that do not improve clarity or coherence. Preserve the existing principles: simplicity without oversimplification, accuracy before style, no filler, flexible concept-led composition and no quotas for word count or visual elements.

**Versioning:** VISUAL-IDENTITY v1.1 and VISUAL-PROMPT v1.3 are the released versions. Record both in production metadata for every candidate; never render them on the artwork. A substantive global change requires a new identity version, matching prompt revision, impact review and author acceptance. A local concept correction does not automatically change the global identity.

### Stage 4 — Cross-book readiness audit

Before releasing a controlled batch, review the teaching texts, visual briefs and shared identity rules for that batch, its adjacent concepts and all known related topics. This batch-level gate allows approved concepts to proceed while later Parts are still being authored; it does not imply that the whole book has passed its final cross-book audit. Every candidate remains subject to independent review and author acceptance.

Audit for:
- Exact internal concept IDs and titles in repository metadata; verify that no ID, Part/series label or sequence/page number is required or rendered on the artwork.
- Consistent terminology, spelling and treatment of symbols/units.
- Contradictions between concepts or between teaching text and visual brief.
- Duplicate explanations, repeated visual metaphors and unnecessary composition repetition.
- Prerequisites, previous/next hand-offs and premature teaching.
- Claims or qualifications lost when moving from reader page to image.
- Meaning of arrows, direction, polarity, axes, grouping, feedback and other diagram relationships preserved from the approved teaching text.
- Distinction between operational signals and diagnostic context, where relevant.
- Appropriate division between image and companion explanation.
- Any global prompt instruction that conflicts with the Project Bible or a topic-specific brief.

Record each finding as **global**, **series-level**, **concept-level** or **production-level**. Fix it at the narrowest level that correctly resolves the issue. When a global rule changes, update the canonical standard first and propagate it to every affected brief before generating further images.

**Gate 3 passes when:** no known blocking cross-book inconsistency remains, all affected briefs have been updated, and the author accepts the readiness audit.

### Stage 5 — Representative pilot

Run a fresh representative pilot as a controlled set of evaluation candidates. It may overlap with ongoing editorial authoring, but each selected topic must independently pass its teaching-text and visual-brief review.

The original Data/Information pilot, first-eight image revisions and already-published images remain useful historical examples. They do **not** constitute the fresh representative pilot of the consolidated visual identity and prompt. In particular:
- DNAI-018 Algorithms already has author-approved v01 artwork; it is not an ungenerated pilot candidate. Its legacy embedded identifier/Part label is historical artwork content; do not revise it solely to remove metadata.
- The file named for DNAI-112 was found in Pass 4 to depict DNAI-018 Algorithms; it is preserved but is not valid DNAI-112 artwork. The DNAI-112 reader page is publication-blocked until a correct v02 visual is reviewed; preserve the mismatched v01 file.
- DNAI-025, DNAI-028 and DNAI-037 are also existing approved evaluation examples, not new evaluation candidates.

#### Separate author-selected five-topic evaluation set

The author separately selected DNAI-044, DNAI-054, DNAI-064, DNAI-074 and DNAI-084 for evaluation-only image generation. This five-topic selection is recorded in [the evaluation-pilot decision record](pilot/EVALUATION_PILOT_DNAI-044-054-064-074-084.md). As of 28 December 2026, DNAI-044, DNAI-054 and DNAI-064 v01 have been uploaded to `assets/` and are author-approved under the Project Bible's manual-upload convention; DNAI-074 and DNAI-084 have not yet been generated.

The DNAI-054 and DNAI-064 v02 corrections, optional DNAI-044 refinement and shared-identity findings are recorded in [the Visual Note RCA and Rework Register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). Preserve all uploaded v01 artwork. This five-topic set is a separate evaluation batch: it does not by itself freeze the consolidated visual identity or release book-wide production.

#### Proposed three-topic evaluation set

The following set is recommended because all three topics have author-approved teaching text and visual briefs, no image has yet been generated for them, and together they test different visual demands and part identities:

| Candidate | Visual demand | Why it is useful |
|---|---|---|
| **DNAI-038 — Data Pipelines and Orchestration** | Process/system with dependencies and controlled failure or retry | Tests a clear operational flow without becoming a tool diagram |
| **DNAI-019 — Data Structures** | Abstract/relational comparison | Tests whether an abstract concept can be made concrete without a catalogue or code tutorial |
| **DNAI-111 — Deploying and Operating Generative AI Systems** | Generative-AI system lifecycle; Part 7 identity | Tests a system lifecycle and a different confirmed part-series label |

This was a **proposed evaluation set**, not a production release. Readiness Pass 4 has since reviewed the existing DNAI-111 evaluation candidate from the Library and generated an DNAI-019 evaluation candidate. Neither is approved artwork or stored in `assets/`. DNAI-111 was reused rather than regenerated. DNAI-038 has not been generated; DNAI-037 was used as the approved process exemplar for the six-type identity assessment. A focused DNAI-038 dependency/failure-handling candidate may be considered later if the author or a subsequent audit finds it necessary.

#

#### Readiness Pass 4 outcome — 28 December 2026

The six representative visual demands (simple foundation, comparison, mathematics, system architecture, process and generative AI) have been assessed. Evidence and a provisional identity recommendation are recorded in [Readiness Pass 4](pilot/READINESS_PASS_4_VISUAL_IDENTITY_AND_PRODUCTION_PILOT.md).

- DNAI-019 evaluation candidate: generated in Pass 4; remains unapproved and outside `assets/`.
- DNAI-111 evaluation candidate: existing Library candidate re-opened and inspected; remains unapproved and was not regenerated.
- DNAI-004, DNAI-037 and DNAI-044: existing approved exemplars used without alteration.
- DNAI-064: existing v01 used as a mathematics example but fails the semantic direction check; required v02 remains open.
- DNAI-038: no image generated; DNAI-037 supplied the process exemplar for this identity comparison.

The author explicitly accepted the brand-only identity decision on 29 December 2026. It was released as VISUAL-IDENTITY v1.1, with matching VISUAL-PROMPT v1.2. The first controlled batch is DNAI-009–12 (Part 1 is repository context only; no Part label appears on artwork). This is not blanket approval of generated artwork or unrestricted book-wide scale-up. The DNAI-112 named asset mismatch found in Pass 4 remains documented; its reader page is publication-blocked until a correct visual is supplied.

### Historical evaluation sequence and current use

The provisional candidate sequence above records the earlier identity-assessment method; it is not a pending gate to repeat. As of the original release checkpoint, VISUAL-IDENTITY v1.1 and VISUAL-PROMPT v1.2 were already released. The current prompt is v1.3. Existing evaluation candidates remain unapproved and outside `assets/`; do not promote them without the author's review. Any future candidate must belong to an explicitly authorised batch and use the released versions. This release does not authorise unrestricted book-wide generation.

Inspect each candidate at:
- **Full resolution:** factual accuracy, exact wording, spelling, labels, malformed text, technical details and the semantic meaning of every important arrow, sign, direction, axis or relationship.
- **Normal page size:** comfortable legibility, contrast, spacing and reading flow.
- **Thumbnail:** immediate central idea, title hierarchy and dominant visual.
- **Sequence view:** beside previous/next concepts and as a three-image set, checking coherence without forced sameness.

Also verify the companion reader page and navigation remain complementary and intact. If no reader page exists yet, review the intended companion-page responsibilities in the blueprint rather than creating a premature published page.

**Batch gate passes when:** every candidate in the named batch satisfies the Project Bible's quality gates, the batch demonstrates a coherent identity without repetitive composition, corrections are incorporated at the right scope, and the author explicitly accepts the images. This releases only the named batch.
### Stage 6 — Freeze and release the production standard

The author approved the brand-only identity decision on 29 December 2026. VISUAL-IDENTITY v1.1 and VISUAL-PROMPT v1.2 were versioned together; the current prompt revision is v1.3. The first controlled batch is DNAI-009–12; its non-image readiness is recorded in [Readiness Pass 5](pilot/READINESS_PASS_5_CONTROLLED_PRODUCTION_BATCH_01.md). Candidate generation and image review remain pending.
- Update PROJECT_BIBLE.md and templates/VISUAL_NOTE_PROMPT.md with only the changes justified by pilot evidence.
- Assign the released identity and prompt versions.
- Re-audit and update all affected topic briefs.
- Record the author decision and the scope of the first production batch.
- Keep the current version stable during that batch unless a material accuracy or usability defect requires a controlled stop.

**No new image-generation scale-up beyond the named controlled batch before its review and author checkpoint.** Evaluation-only candidates may be created under Stage 5 for review, but they are not publishable assets and do not bypass the book-wide release gate. This restriction does not prevent integration of correctly named, author-reviewed manual uploads under the rule above; those uploads are already author-approved production artwork. Topic-level image authorisation recorded earlier (including DNAI-018, DNAI-111 and DNAI-112) remains valid as editorial approval of those briefs, but it does not bypass this book-wide release gate.

### Stage 7 — Controlled batch production

- Generate in small batches, grouped where useful by part or visual demand.
- Use only approved topic briefs and the released identity/prompt versions.
- Record topic ID, asset version, identity version, prompt version, generation date and review status.
- Inspect each image at all required scales and beside adjacent concepts.
- Pause the batch if a repeated defect suggests a global rule or prompt problem. Do not patch the same global problem independently in many topic briefs.
- Apply local corrections locally; apply global corrections centrally and update all affected briefs before resuming.
- Continue text authoring and reader-page preparation in parallel; image production must not block the editorial pipeline.

### Stage 8 — Approve and publish

- Only author-approved PNGs belong in assets.
- A correctly named manual upload to assets remains author approval, as already defined in the Project Bible.
- Preserve all existing and earlier approved image versions; never overwrite or delete them.
- A revision uses the next version number.
- Update the relevant topic blueprint and reader-facing page to reference the selected approved image.
- Verify image embedding and navigation to the canonical TOC, previous concept and next concept.
- Update README status only when the project or release status materially changes.

## Change control

Classify findings before changing files or images:

| Scope | Examples | Correct response |
|---|---|---|
| Global | Paper/line style, palette, lettering hierarchy, safe margins, shared prompt instruction | Update Project Bible and reusable prompt; audit and update every affected brief; assess existing assets for impact. |
| Series-level | Part label, series-specific colour or identity treatment | Update the confirmed series convention and all briefs/assets in that series that are affected. |
| Concept-level | Incorrect branch, misleading example, missing essential qualification | Correct that concept's teaching/brief; regenerate only that concept if its approved image is affected. |
| Production-level | Cropping, malformed text, unreadable label or export defect | Correct the affected candidate/asset; do not change the teaching architecture unless the content itself is wrong. |

Do not regenerate all images automatically after every global change. First assess which existing assets actually violate the revised standard. Preserve sound approved assets; revise only where the change materially affects identity, comprehension, accuracy or print legibility. Use the next asset version and retain the prior one.

## Existing work and invariants

This production-method update does not:
- Change KNOWLEDGE_ARCHITECTURE.md, the nine-part sequence, topic IDs or the 132-concept planning inventory.
- Change any TOC, previous-concept or next-concept links.
- Revoke author approval of existing uploaded images or approved teaching texts/visual briefs.
- Require cosmetic regeneration of strong existing visual notes.
- Change the one-concept/one-visual-note/one-reader-page model.
- Change the distinction between topics, pages and assets.
- Introduce rigid page layouts, fixed word counts, fixed annotation counts or visual-density quotas.
- Authorise image generation before the production gates pass.

Preserve all author-approved images and earlier versions. DNAI-054 v02 (operational signals versus lineage/dependency context) and DNAI-064 v02 (gradient versus descent direction) are required targeted corrections; DNAI-044 v02 remains optional. The current status of these items is recorded in the [Visual Note RCA and Rework Register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). DNAI-074 and DNAI-084 from the earlier five-topic evaluation set have not yet been generated. These image tasks do not block editorial work or release book-wide production.

## Visual acceptance and drift control

The [Visual Acceptance and Drift-Control Rubric](VISUAL_ACCEPTANCE_RUBRIC.md) is the operational acceptance authority for every visual candidate. It defines mandatory master evidence, optional neighbour continuity evidence, blocking failures, three-scale inspection, weighted scoring, decision thresholds, drift diagnosis and a reusable review record. No candidate is approved by prompt compliance or numeric score alone; technical accuracy and reference evidence are blocking gates. Author approval remains the final publication decision.

## Cross-account visual-reference control

[VISUAL_REFERENCE_STANDARD.md](VISUAL_REFERENCE_STANDARD.md) is the operational authority for image-based style continuity across accounts, chats, models and interfaces. It requires the actual locked master image, permits previous/next approved images as optional continuity references, and requires candidate comparison and traceable production metadata. A prompt or GitHub URL alone does not satisfy the mandatory master-image requirement.

DNAI-002 — Observation and Measurement is the author-selected primary master. Its asset path, immutable commit and Git blob SHA-1 are recorded in the reference standard; the Git blob SHA-1 is not a SHA-256 checksum. The master-selection gate is complete. Each generation requires the actual master PNG; neighbour PNGs are optional unless a specific unresolved visual-continuity dependency makes one necessary. This does not block editorial work or alter existing approvals.

## Relationship to the other project documents

This plan governs **visual-note evaluation and production only**.

- Use the [Project Bible](PROJECT_BIBLE.md) for enduring teaching principles and shared visual identity.
- Use the [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) for editorial passes, Part-page timing, current progress and recurring audits.
- Use the [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md) for the canonical learning sequence and concept boundaries.
- Use the [Book-Wide Page Production System](BOOK_PAGE_PRODUCTION_SYSTEM.md) and [Book Page Register](book-pages/README.md) for covers and other non-concept publication pages.

Do not duplicate editorial scheduling or publication-page governance here. Keep this plan focused on image modes, eligibility, visual fidelity, quality gates, versioning and production release.


## Automated repository integrity gate

The structural publication-reference checks are defined in [Repository Integrity Checks](REPOSITORY_INTEGRITY_CHECKS.md) and implemented by `scripts/check_repository_integrity.py`. GitHub Actions runs the validator on pushes to `main` and pull requests. It checks the 132-topic inventory, topic/page identity and title agreement, page states, topic-blueprint/frontmatter/embed/selected-register image agreement, local reader links/navigation, active asset naming and selected PNG readability/dimensions/aspect ratio. It does not evaluate visual aesthetics, teaching accuracy, OCR, source validity or print readiness; the [Visual Acceptance Rubric](VISUAL_ACCEPTANCE_RUBRIC.md) remains the human visual-review authority. A passing CI result is not a visual or editorial publication sign-off.

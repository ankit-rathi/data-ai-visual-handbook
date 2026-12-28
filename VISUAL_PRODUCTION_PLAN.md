# Visual Production Plan

**Project:** The Visual Handbook of Data & AI  
**Status:** Editorial and visual-brief preparation; book-wide image-production release not yet granted  
**Applies to:** All concepts and all new or revised visual-note images  
**Canonical companions:** [Project Bible](PROJECT_BIBLE.md), [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md), [Reusable Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md)

## Purpose

Image generation is a costly production operation. The project should therefore resolve teaching, visual direction and shared identity in text before committing to large-scale image production. The objective is to avoid discovering a global inconsistency after many images have been generated and then having to reproduce or revise them individually.

This plan changes the production sequence, not the book's editorial principles, learning architecture, topic order, one-concept-per-page model, companion-page model or established hand-drawn visual direction.

## Two independent readiness tracks

A topic can be editorially complete without being released for illustration.

- **Editorial readiness:** teaching text is accurate, appropriately scoped, connected to prerequisites and adjacent topics, and author-approved.
- **Illustration readiness:** its visual brief is approved, the series identity is confirmed, the book-wide standards are frozen, and the relevant production batch has passed the release gate.

Do not use an image-generation result to decide what a concept means, what belongs in its teaching text or what the book-wide visual identity should be.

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
- Exact topic ID, title and confirmed series label.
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

Use PROJECT_BIBLE.md as the canonical source for enduring identity rules. The reusable prompt operationalises those rules; it must not become a competing source of visual policy. Before the pilot, the confirmed invariants form a provisional baseline. Parameters explicitly listed for validation remain open and must not be presented as frozen.

The frozen identity must make the following explicit:
- Page format and safe margins.
- Warm paper treatment and texture.
- Pencil/fineliner line character and level of hand-drawn irregularity.
- Restrained palette, including whether colours have consistent semantic roles.
- Lettering and typography hierarchy, including title, series label, annotations and takeaway.
- Exact series/part label treatment and topic-ID formatting.
- Contrast, text size and legibility expectations at normal reading size.
- Illustration character, diagram conventions, arrows, symbols and visual metaphors.
- Rules for recurring characters/examples, including when not to use them.
- Composition flexibility: one dominant visual and a natural reading path, without forcing identical layouts.
- Rules for visual density, whitespace, annotations and the image/companion-page division.

Do not add decorative rules that do not improve clarity or coherence. Preserve the existing principles: simplicity without oversimplification, accuracy before style, no filler, flexible concept-led composition and no quotas for word count or visual elements.

**Versioning:** do not declare a production identity/prompt release yet. Record the repository commit or working revision used for evaluation candidates. Assign explicit identity-guide and reusable-prompt versions only after the pilot findings have been incorporated and the author accepts the standard. A substantive global change creates a new version; a local correction to one concept does not automatically change the global identity.

### Stage 4 — Cross-book readiness audit

Before releasing any production batch, review the complete set of teaching texts, visual briefs and shared identity rules together. This is a production-release gate, not a prerequisite for an isolated evaluation pilot. Evaluation pilots may run in parallel with sequential editorial groundwork when the individual topic's teaching text, visual brief and exact series label are approved. They must use EVALUATION PILOT mode, remain clearly identified as candidates, and must not be treated as evidence that the wider book is production-ready.

Audit for:
- Exact IDs, titles and confirmed part labels.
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

Run a fresh representative pilot as a controlled set of evaluation candidates. It may overlap with ongoing editorial authoring, but each selected topic must independently pass its teaching-text, visual-brief and exact series-label review.

The original Data/Information pilot, first-eight image revisions and already-published images remain useful historical examples. They do **not** constitute the fresh representative pilot of the consolidated visual identity and prompt. In particular:
- FND-18 Algorithms already has author-approved v01 artwork; it is not an ungenerated pilot candidate. Its known series-label defect must remain visible in any comparison.
- FND-112 Human-Centred AI Applications and Interaction already has author-approved v01 artwork; do not regenerate it merely to fill a pilot role.
- FND-25, FND-28 and FND-37 are also existing approved evaluation examples, not new evaluation candidates.

#### Separate author-selected five-topic evaluation set

The author separately selected FND-44, FND-54, FND-64, FND-74 and FND-84 for evaluation-only image generation, with confirmed Part 4–6 labels. This five-topic selection is recorded in [the evaluation-pilot decision record](pilot/EVALUATION_PILOT_FND-44-54-64-74-84.md). As of 28 December 2026, FND-44, FND-54 and FND-64 v01 have been uploaded to `assets/` and are author-approved under the Project Bible's manual-upload convention; FND-74 and FND-84 have not yet been generated.

The FND-54 and FND-64 v02 corrections, optional FND-44 refinement and shared-identity findings are recorded in [the Visual Note RCA and Rework Register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). Preserve all uploaded v01 artwork. This five-topic set is a separate evaluation batch: it does not by itself freeze the consolidated visual identity or release book-wide production.

#### Proposed three-topic evaluation set

The following set is recommended because all three topics have author-approved teaching text and visual briefs, their series labels are confirmed, no image has yet been generated for them, and together they test different visual demands and part identities:

| Candidate | Visual demand | Why it is useful |
|---|---|---|
| **FND-38 — Data Pipelines and Orchestration** | Process/system with dependencies and controlled failure or retry | Tests a clear operational flow without becoming a tool diagram |
| **FND-19 — Data Structures** | Abstract/relational comparison | Tests whether an abstract concept can be made concrete without a catalogue or code tutorial |
| **FND-111 — Deploying and Operating Generative AI Systems** | Generative-AI system lifecycle; Part 7 identity | Tests a system lifecycle and a different confirmed part-series label |

This is a **proposed evaluation set**, not a claim that the author has already released image generation. Confirm the set and authorise the evaluation run before generating. If a candidate's approval status or series label changes, re-check it against the current blueprint first.

#### Evaluation sequence

1. Generate one selected candidate in **EVALUATION PILOT** mode using the provisional identity baseline. Do not use an existing approved asset as a reason to regenerate that topic.
2. Inspect the candidate at full resolution, normal page size and thumbnail. Record issues and proposed identity refinements; do not unilaterally change the Project Bible.
3. Generate the other two selected candidates under the same provisional identity and prompt revision.
4. Compare all three candidates together and beside their previous/next concepts. Confirm that they look like one book without forcing the same composition.

These are evaluation candidates, not production assets. Keep them outside `assets/` until the author has reviewed and accepted them. Use evaluation-only filenames; do not consume or reserve production asset version numbers.

Inspect each candidate at:
- **Full resolution:** factual accuracy, exact wording, spelling, labels, malformed text, technical details and the semantic meaning of every important arrow, sign, direction, axis or relationship.
- **Normal page size:** comfortable legibility, contrast, spacing and reading flow.
- **Thumbnail:** immediate central idea, title hierarchy and dominant visual.
- **Sequence view:** beside previous/next concepts and as a three-image set, checking coherence without forced sameness.

Also verify the companion reader page and navigation remain complementary and intact. If no reader page exists yet, review the intended companion-page responsibilities in the blueprint rather than creating a premature published page.

**Gate 4 passes when:** all three evaluation candidates satisfy the Project Bible's quality gates, the set demonstrates a coherent identity across different concept types and part labels, corrections are incorporated into the canonical standards, and the author explicitly accepts the pilot. These candidates test the production system; they do not release book-wide production by themselves.
### Stage 6 — Freeze and release the production standard

Only after the representative pilot has passed and the author has accepted it:
- Update PROJECT_BIBLE.md and templates/VISUAL_NOTE_PROMPT.md with only the changes justified by pilot evidence.
- Assign the released identity and prompt versions.
- Re-audit and update all affected topic briefs.
- Record the author decision and the scope of the first production batch.
- Keep the current version stable during that batch unless a material accuracy or usability defect requires a controlled stop.

**No production scale-up before this gate.** Evaluation-only candidates may be created under Stage 5 for review, but they are not publishable assets and do not bypass the book-wide release gate. Topic-level image authorisation recorded earlier (including FND-18, FND-111 and FND-112) remains valid as editorial approval of those briefs, but it does not bypass this book-wide release gate.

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

The teaching texts and visual briefs for FND-18, FND-111 and FND-112 remain approved, as do the approved images already published for FND-18 and FND-112. FND-111 has no approved image yet. Topic-level editorial approval and existing approved artwork do not release book-wide production. Passes 7 and 8 have since completed the Part 2 and Part 3 editorial batches; the next sequential editorial work begins with FND-44. Evaluation-pilot work is a separate learning loop and does not pause editorial authoring or release book-wide production.

## Immediate next work

1. Complete Pass 2 of the [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md): review FND-01–12, resolve FND-09–12 with the author, and finalise Part 1's overview and recap after approval.
2. Write Part 2 and Part 3 overview and recap pages from their already approved teaching sequences.
3. Continue sequential blueprint authoring with Part 4, beginning at FND-44.
4. At suitable pass boundaries, randomly sample one or two eligible topics for evaluation images and review them against the shared quality gates.
5. Keep the editorial and evaluation tracks parallel. Do not release book-wide production until the separate production gates pass.

**The governing principle:** do the inexpensive thinking, writing and sequence review first; use occasional visual samples to test the framework while the book is being developed.

## Part-level overview and recap pages

Every Part will have one opening overview and one closing recap. These are separate reader-facing learning pages, not additional concepts or concept visual notes. Their purpose, templates and status are defined in `PROJECT_BIBLE.md` and tracked in `parts/README.md`.

The overview is drafted once the Part's scope and sequence are stable. The recap is written after the Part's teaching content has passed its cross-topic review. Neither should be treated as final while relevant teaching content remains unapproved.

## Interleaved visual evaluation sampling

The author has requested one or two randomly selected evaluation images between suitable editorial passes. Follow the eligibility rules and quality gates in [the Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md). Random selection is made only from topics with author-approved teaching text, an author-approved visual brief and a confirmed series label. It never overrides those gates.

Evaluation candidates remain outside `assets/` until the author accepts and uploads a correctly named PNG. Existing approved images are never regenerated just to fill a sample. This sampling cadence tests the framework during editorial development; it does not freeze the identity or release book-wide production.

## Sequential editorial batch sizing and review cadence

The editorial pipeline should also be batched deliberately. Do not attempt to draft all 132 concepts in one uninterrupted pass: the risk of hidden overlap, terminology drift and weak hand-offs grows when the review window becomes too large.

Use a **coherent batch of approximately 6–10 consecutive concepts**, preferably finishing a complete Part or a natural sub-section. The batch size is a planning range, not a quota. Reduce it when concepts are unusually dense or interdependent; expand it only when the topics form a tightly connected unit and quality remains reviewable.

For each batch:
1. Fetch the current architecture, relevant neighbouring blueprints and canonical templates before drafting.
2. Draft the teaching text for the whole batch before treating any individual visual brief as final.
3. Check the batch internally and against the preceding/following concepts for duplication, missing prerequisites, premature teaching and terminology consistency.
4. Prepare a complete concept-specific visual brief for every drafted concept, grounded in its teaching text.
5. Review the visual briefs together for composition variety and shared identity; do not make every topic use the same metaphor or layout.
6. Record unresolved questions and any proposed architecture changes separately. Do not silently change the canonical TOC.
7. Present the entire batch for author review. Until reviewed, mark teaching and visual briefs as drafts; do not create approval claims or generate images.
8. Apply the author's feedback at the narrowest correct scope and re-check the entire batch after changes.

### Current editorial batch — Part 2 completion

Pass 7 prepares FND-19 through FND-26 as one coherent batch, closing Part 2. Its review record is [PASS_7_PART_2_COMPLETION.md](pilot/PASS_7_PART_2_COMPLETION.md).

Pass 7's integrated review of FND-19–FND-26 is complete; all eight teaching texts and visual briefs are author-approved. Pass 8 integrated review and the final all-17-topic coherence review of Part 3, FND-27–FND-43, are complete; Part 3 is editorially closed. The next editorial sequence is Part 4, beginning at FND-44. Continue the editorial-first workflow and run isolated visual evaluation pilots in parallel. Do not block teaching and visual-brief authoring on image generation; do not confuse topic-level pilot approval with book-wide production release.



## Whole-publication page production

This plan applies beyond concept illustrations. Every reader-facing page and designed publication surface must be registered and pass the relevant stages of the [Book-Wide Page Production System](BOOK_PAGE_PRODUCTION_SYSTEM.md). Concept pages continue to use teaching blueprints, visual briefs, visual identity and the existing illustration gates. Non-concept pages use fit-for-purpose content blueprints and visual/layout briefs.

For every page family, the production record must cover purpose, content, dependencies, visual hierarchy/layout, identity treatment, technical requirements, approval and proof status. Cover/spine/back-cover work additionally requires verified publication metadata and actual print specifications. Preface, book overview and how-to-use pages must be checked against the book that is actually being produced. The publication TOC and whole-book concluding recap remain provisional until the complete page inventory and content are stable.

The existing visual-note pilot and production-release gates remain in force for concept artwork. They do not automatically authorise cover or other publication design. Each page family has its own readiness and proof requirements; no print-ready claim is made before final publisher specifications and proof review.


## Simplicity and recurring vision audit

Visual validation must test **simplicity with sufficient depth**, not minimalism for its own sake. A beginner should recognise the central mental model quickly, but no essential relationship, step, example or qualification may be removed merely to make the image sparse. Check the visual note and companion explanation as one learning unit: the note introduces the core idea; the companion page deepens it without repeating the image or leaving necessary nuance unexplained.

At the recurring Vision & Coherence Audit checkpoints in [BOOK_DEVELOPMENT_ROADMAP.md](BOOK_DEVELOPMENT_ROADMAP.md), inspect the actual repository and the book's visual/editorial system for unnecessary complexity, concept duplication, visual monotony, identity drift, unclear page boundaries, stale statuses and competing sources of truth. The first audit is [VCA-01](pilot/VISION_COHERENCE_AUDIT_01.md). Audit findings must be evidence-led; do not change a global standard based on a single stylistic preference or add process without a quality benefit.

# Book Development Roadmap

**Book:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi  
**Status:** Active editorial roadmap — updated 28 December 2026  
**Governing sources:** `KNOWLEDGE_ARCHITECTURE.md`, `PROJECT_BIBLE.md`, `VISUAL_PRODUCTION_PLAN.md`

This is the single current source for editorial progress, next actions and the Vision & Coherence Audit schedule. Pass records preserve decisions and evidence; they do not replace this live roadmap.

## 1. Development principle

The remaining work is divided into coherent editorial passes. The main production stream is intellectual: establish what each concept teaches, why it belongs, how it depends on neighbouring concepts, and what it deliberately leaves for later. Visual production is a separate validation stream that periodically tests whether the approved intellectual content can be translated into clear, coherent visual notes.

Do not let image generation drive the meaning, sequence or scope of the book. Complete and approve the teaching text before treating a visual brief as production-ready.

## 2. Two parallel workstreams

### A. Intellectual development — primary stream

Each content pass follows this cycle:

1. Confirm scope, prerequisites and the hand-off from the previous pass against the canonical architecture.
2. Draft or revise the complete batch before polishing individual visual briefs.
3. Review first-principles accuracy, beginner comprehension, depth, examples, limitations and terminology.
4. Compare concepts internally and with previous/next concepts; resolve duplication, missing prerequisites and premature teaching.
5. Complete concept-specific visual briefs only after the teaching responsibility is stable.
6. Draft the Part overview when the scope and sequence are stable; draft the recap after the Part's teaching content has passed review.
7. Present an author checkpoint. Do not mark drafts approved on the author's behalf.
8. Integrate decisions, statuses, navigation and a pass record; commit directly to `main` and verify.

A pass may be divided into smaller sub-passes where conceptual density warrants it. The ranges below are planning boundaries, not quotas.

### B. Independent visual-system validation — intermittent stream

At suitable editorial-pass boundaries, randomly select one or two topics from the current eligible pool and send the approved blueprint, current prompt and relevant context to the separate AI agent/account for image generation.

Eligibility requires:
- Author-approved teaching text and visual brief.
- Confirmed exact Part/series label.
- Previous, next and relevant related concepts checked.
- No already-approved image for that topic.
- The current Project Bible and reusable prompt supplied.
- Candidate explicitly treated as evaluation-only.

For each sample:
1. Record the topic, pass boundary, prompt/identity revision and candidate identifier.
2. Review conceptual fidelity, first-principles clarity, topic boundaries, visual communication, text integrity, legibility at full/normal/thumbnail sizes, book coherence, page economy and fit with the companion explanation.
3. Separate global, series-level, concept-level and production-level findings.
4. Change the Project Bible or reusable prompt only when multiple examples or a clear systemic defect justify a general rule.
5. Keep candidates outside `assets/`. The author alone decides whether an image is accepted and uploaded.

If the image service/account is unavailable or rate-limited, record the deferred sample and continue intellectual work. Image availability must not block the book.

## 3. Current repository state

- Part 1 has 12 topic blueprints. FND-01–12 now have author-approved teaching text and visual briefs. FND-01–08 have selected approved images; FND-09–12 are eligible for isolated visual evaluation, not book-wide production.
- Part 2 teaching texts and visual briefs FND-13–26 have completed editorial approval. FND-25 has approved artwork and a reader page. Part 2 overview/recap drafts are now author-approved following Pass 3 acceptance.
- Part 3 teaching texts and visual briefs FND-27–43 have completed integrated editorial approval. FND-28 and FND-37 have approved artwork and reader pages. Part 3 overview/recap drafts were accepted by the author following Pass 4.
- Part 4A FND-44–50 teaching blueprints and visual briefs were accepted by the author before Pass 6. Pass 6 FND-51–57 and Part 4 overview/recap are author-approved; visual production for selected evaluation topics is now eligible under the author-confirmed Part 4 label; book-wide production remains gated. Pass 7 FND-58–67 are author-approved for teaching text and visual direction; Part 5 series label is author-confirmed. Pass 8 FND-68–75 and Part 5 overview/recap are author-approved. Passes 9–10 (FND-76–93) and the Part 6 overview/recap were author-approved after integrated review on 28 December 2026; see [the Part 6 integrated review](pilot/PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md). Pass 11 has drafted FND-94–102 for author review. FND-103–110 remain to be authored.
- FND-111 and FND-112 already have approved teaching text and visual briefs; preserve their approvals and integrate them at their canonical positions.
- Part 8 remaining blueprints FND-113–122 and Part 9 FND-123–132 remain to be authored.
- The canonical architecture contains 132 concepts. The count is not a claim that all 132 blueprints or reader pages exist.
- Existing approved images and earlier versions must be preserved. Do not regenerate approved images to fill a pilot sample.

## 4. Remaining editorial passes

| Pass | Scope | Main deliverable | Current state |
|---|---|---|---|
| **1 — Part-page framework** | Templates, index and Part 1 drafts | Overview/recap standard and Part 1 drafts | Complete |
| **2 — Part 1 completion** | FND-01–12 | Review FND-09–12; finalise Part 1 overview/recap | Complete — author accepted |
| **3 — Part 2 reader synthesis** | FND-13–26 | Part 2 overview and recap, with sequence/hand-off check | Complete — author accepted |
| **4 — Part 3 reader synthesis** | FND-27–43 | Part 3 overview and recap, with sequence/hand-off check | Complete — author accepted |
| **5 — Part 4A** | FND-44–50 | Topic blueprints, boundaries, examples and visual briefs | Complete — author accepted; see [Pass 5 record](pilot/PASS_5_PART_4A_BLUEPRINTS.md) |
| **6 — Part 4B and closure** | FND-51–57 | Topic blueprints; Part 4 coherence review, overview and recap | Complete — author-approved; Part 4 label subsequently confirmed; selected evaluation-only generation is limited to FND-44/FND-54 — see [Pass 6 record](pilot/PASS_6_PART_4B_COMPLETION.md) and [VCA-02](pilot/VISION_COHERENCE_AUDIT_02.md) |
| **7 — Part 5A** | FND-58–67 | Topic blueprints and visual briefs | Complete — author-approved for editorial content and visual direction; Part 5 series label confirmed — see [Pass 7 record](pilot/PASS_7_PART_5A_COMPLETION.md) |
| **8 — Part 5B and closure** | FND-68–75 | Topic blueprints; statistical/decision hand-off review, overview and recap | Complete — author-approved; Part 5 series label confirmed — see [Pass 8 record](pilot/PASS_8_PART_5B_COMPLETION.md) |
| **9 — Part 6A** | FND-76–84 | Topic blueprints and visual briefs | Complete — author-approved after integrated Part 6 review — see [Pass 9 record](pilot/PASS_9_PART_6A_COMPLETION.md) |
| **10 — Part 6B and closure** | FND-85–93 | Topic blueprints; ML lifecycle review, overview and recap | Complete — author-approved after integrated Part 6 review — see [Pass 10 record](pilot/PASS_10_PART_6B_COMPLETION.md) |
| **11 — Part 7A** | FND-94–102 | Topic blueprints and visual briefs | Drafts prepared 28 Dec 2026 — author review pending; see [Pass 11 record](pilot/PASS_11_PART_7A_COMPLETION.md) |
| **12 — Part 7B and closure** | FND-103–111 | New blueprints plus integration of approved FND-111; overview and recap | Pending |
| **13 — Part 8 completion** | FND-112–122 | Preserve/integrate approved FND-112; author FND-113–122; overview and recap | Pending |
| **14 — Part 9 completion** | FND-123–132 | Topic blueprints; trust/governance coherence review, overview and recap | Pending |
| **15 — Book-wide integration** | All nine Parts and all 132 concepts | Full learning-journey audit, all 18 Part pages, editorial and visual-readiness review | Pending |

**Numbering note:** the repository contains completed Part 2 and Part 3 completion records labelled Pass 7 and Pass 8 from the earlier sequential authoring work. Those records remain valid historical decisions. The roadmap above is now a forward-looking work plan; its pass numbers identify the remaining sequence and are not intended to rename those historical records.

## 5. Visual-system validation cadence

The initial proposed representative topics remain FND-19, FND-38 and FND-111, subject to fresh eligibility checks. A candidate generated for FND-111 has already been seen as an evaluation candidate; it is not an approved asset. FND-19 has not yet been generated. Do not treat the accidental non-topic image from the earlier generation attempt as a sample.

At the next suitable boundary:
- Resume with a fresh eligibility check.
- Select one or two eligible topics randomly; do not force a topic that has already been sampled in the current cycle.
- Use the same baseline prompt/identity revision for candidates being compared.
- Keep generated candidates outside the repository's `assets/` folder until author acceptance.
- Record the result in a simple sample ledger and feed systemic lessons back into the canonical standard only when justified.

The sample is an independent validation loop, not a substitute for the user's separate agent/account and not a release of book-wide production.

The 28 December 2026 visual RCA is recorded in [VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). Carry FND-64 v02 (gradient/descent direction) and FND-54 v02 (signals versus lineage context) into the next available image-generation window. FND-44 v02 is optional; preserve its current approved v01 unless a feedback cue is shown to improve understanding. Compare shared identity choices only after additional representative candidates are available. This rework is tracked independently and does not block editorial passes.

## 6. Quality gates

### Intellectual quality
- Accurate from first principles, with no invented facts.
- Understandable to a complete beginner without flattening important nuance.
- One primary teaching responsibility per concept.
- Explicit prerequisites and clean boundaries with neighbouring topics.
- Examples are correct, useful and not forced into a single recurring motif.
- No avoidable repetition, missing conceptual bridge or premature jargon.
- Limits and uncertainty are stated where they materially affect understanding.

### Visual quality
- One central mental model and a natural reading path.
- Exact topic title, ID and series label.
- Correct spelling, labels, values and symbols.
- Legible at intended page size as well as full resolution and thumbnail.
- Diagram directions, signs, axes, groupings and feedback relationships preserve the approved meaning.
- Concept-led composition with coherent shared identity, not identical layouts.
- No filler or duplication of the companion explanation.
- Candidate is compared with relevant neighbouring concepts.

### Integration quality
- Canonical concept order and IDs preserved unless a documented learning problem justifies change.
- Topic blueprint, Part pages, architecture, README and status records agree.
- No concept reader page is published before its author-approved image is present.
- Previous/next/TOC navigation works.
- All commits go directly to `main`, followed by verification.

## 7. Completion and release gates

A Part is editorially complete only when all its topic blueprints and visual briefs are author-approved, its sequence and hand-offs are coherent, and its overview and recap are author-approved.

The book is editorially complete only when all nine Parts and the complete 132-concept journey pass those conditions.

Book-wide visual production remains separately gated by `VISUAL_PRODUCTION_PLAN.md`. Editorial completion, topic approval or a successful evaluation image does not by itself authorise scaled image production.

## 8. Immediate next work

1. Review FND-94–102 as one connected Part 7A sequence, checking the boundaries between neural networks, tokens, language modelling, attention, transformers, model categories, pre-training, adaptation and context.
2. After Pass 11 acceptance, proceed to Pass 12 — Part 7B (FND-103–111), integrating the already approved FND-111 blueprint and protecting its boundaries with FND-93, FND-109 and FND-110.
3. Complete the Part 7 overview and recap after FND-103–111 are reviewed; then run VCA-04 across Parts 1–7.
4. Resume FND-54/FND-64 image revisions when the separate image-generation account is available; FND-44 refinement remains optional. See the [RCA and rework register](pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md).

**Governing principle:** build a complete, coherent body of knowledge; test the visual translation periodically; scale production only after the system has demonstrated that it works.


## 9. Whole-book page production is part of every pass

The roadmap governs the complete publication, not just the 132 concept topics. Apply [BOOK_PAGE_PRODUCTION_SYSTEM.md](BOOK_PAGE_PRODUCTION_SYSTEM.md) and maintain the [Book Page Register](book-pages/README.md).

- Pass 1 establishes the universal page lifecycle, page register and reusable non-concept page template alongside the Part overview/recap framework.
- Pass 2–14 must complete each Part's overview and recap as well as its concept teaching blueprints and visual briefs. Each pass also checks whether its decisions affect book-level framing, terminology, navigation or a later publication page.
- Pass 15 is expanded to cover the whole publication: opening matter, book overview, preface, how-to-use, complete publication TOC, whole-book concluding recap, justified glossary/references/index, author and publication information, cover/spine/back cover, full page-order integration and final proofing.

Page elements may be drafted earlier when dependencies are stable, but final approval must reflect the completed book. The preface and book overview can begin as drafts before all content exists; the publication TOC, whole-book conclusion, glossary, index, final cover copy and pagination must be reconciled against the final page inventory. Optional elements are explicitly included or omitted with a reason, not added to increase page count.

### Expanded Pass 15 deliverables

1. Complete and reconcile the page register across front matter, all nine Parts, concept pages and back matter.
2. Approve the preface, book overview, how-to-use page and other selected opening matter.
3. Generate the publication TOC from the approved final page order and verify all page numbers and navigation.
4. Write the whole-book concluding recap as a synthesis of the complete learning journey, not a repeat of the Part recaps.
5. Decide and complete only worthwhile glossary, references/further reading, index, acknowledgements, author bio and colophon elements.
6. Finalise cover, spine and back-cover content/visual briefs after title, subtitle, format and publisher requirements are confirmed.
7. Run a page-by-page editorial, visual, navigation, technical and proof audit; verify final print/digital exports against actual production specifications.


## 10. Recurring Vision & Coherence Audit

A separate, intermittent audit is now a required cross-cutting control. It does not replace, renumber or delay the content passes. It checks the actual repository and the developing book against the enduring vision and principles recorded in PROJECT_BIBLE.md and BOOK_PAGE_PRODUCTION_SYSTEM.md.

The core test is **simplicity with sufficient depth**: remove unnecessary complexity, but retain the explanation, examples, distinctions, visual detail and qualifications needed for accurate beginner understanding. In particular, verify that each visual note makes its central mental model clear and its companion page deepens rather than duplicates it.

Audit cadence:
- **VCA-01:** after Pass 3 — completed; see [Vision & Coherence Audit 01](pilot/VISION_COHERENCE_AUDIT_01.md).
- **VCA-02:** after Pass 6 — completed; see [Vision & Coherence Audit 02](pilot/VISION_COHERENCE_AUDIT_02.md).
- **VCA-03:** after Pass 9 — completed; see [VISION_COHERENCE_AUDIT_03.md](pilot/VISION_COHERENCE_AUDIT_03.md).
- **VCA-04:** after Pass 12 — Parts 1–7 and the cumulative repository, including generative-AI concept boundaries.
- **VCA-05:** after Pass 14 — all nine Parts before final integration.
- **Pass 15:** full book-wide integration and publication-readiness audit, informed by all prior checkpoints.

Trigger an additional audit after a major architecture, identity, publishing-format or production-workflow change. Keep audits evidence-led; record alignment, issues, changes, unchanged decisions and unresolved work. Do not create process for its own sake.

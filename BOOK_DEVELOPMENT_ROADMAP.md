# Book Development Roadmap

**Book:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi  
**Status:** Active editorial roadmap  
**Governing sources:** `KNOWLEDGE_ARCHITECTURE.md`, `PROJECT_BIBLE.md`, `VISUAL_PRODUCTION_PLAN.md`

## 1. Development principle

Develop the book in coherent editorial passes, not as one enormous drafting exercise. Complete the teaching logic before treating visual briefs as final. Review concepts within their batch and against their neighbours. Add one opening overview and one closing recap to every Part.

Visual evaluation runs between editorial passes. At each suitable pass boundary, randomly sample **one or two topics** from the pool whose teaching text, visual brief and series label are already author-approved. Generate evaluation candidates only, then review them against the same quality gates. Random selection must never override topic readiness, and an existing approved image must never be regenerated merely to fill a sample.

This rhythm tests the framework while the book is being developed. It does not grant book-wide production release.

## 2. Standard editorial pass

Each content pass follows this cycle:

1. **Scope and prerequisites:** confirm the exact concept range, learning purpose, prior knowledge and next hand-off against the canonical architecture.
2. **Teaching blueprints:** draft or revise the whole batch before finalising individual visual briefs.
3. **Conceptual quality review:** check first-principles accuracy, beginner comprehension, examples, limits, depth, missing prerequisites, duplication and premature teaching.
4. **Sequence review:** compare the batch internally and with previous/next concepts; preserve useful continuity without forcing one running example everywhere.
5. **Visual briefs:** prepare a concept-specific visual brief from approved teaching content; vary composition according to the concept.
6. **Part pages:** draft the Part overview once its scope and sequence are stable; write the recap after the Part's teaching content has passed its coherence review.
7. **Author checkpoint:** present the complete pass, unresolved decisions and any proposed architecture changes. Do not mark drafts approved on the author's behalf.
8. **Repository integration:** update status, navigation, pass record, README/architecture references where needed; commit directly to `main` and verify.

A pass may be split when the topic count or conceptual density makes review unwieldy. The ranges below are planning boundaries, not quotas.

## 3. Editorial passes

| Pass | Scope | Main deliverable |
|---|---|---|
| **1 — Part-page framework and Part 1 drafts** | Establish the overview/recap standard; draft Part 1's two pages | Templates, Part-page index, Part 1 overview and recap drafts |
| **2 — Part 1 completion** | FND-01–12 | Review and resolve FND-09–12; audit the full Part 1 sequence; finalise its overview and recap |
| **3 — Part 2 integration** | FND-13–26 | Cross-topic coherence review; Part 2 overview and recap |
| **4 — Part 3 integration** | FND-27–43 | Reconfirm the completed Part 3 sequence; Part 3 overview and recap |
| **5 — Part 4A** | FND-44–50 | Teaching blueprints and visual briefs |
| **6 — Part 4B and closure** | FND-51–57 | Teaching blueprints, Part 4 coherence review, overview and recap |
| **7 — Part 5A** | FND-58–67 | Teaching blueprints and visual briefs |
| **8 — Part 5B and closure** | FND-68–75 | Teaching blueprints, mathematical/statistical hand-off review, overview and recap |
| **9 — Part 6A** | FND-76–84 | Teaching blueprints and visual briefs |
| **10 — Part 6B and closure** | FND-85–93 | Teaching blueprints, ML lifecycle coherence review, overview and recap |
| **11 — Part 7A** | FND-94–102 | Teaching blueprints and visual briefs |
| **12 — Part 7B and closure** | FND-103–111 | Teaching blueprints, generative-AI coherence review, overview and recap |
| **13 — Part 8 completion** | FND-112–122 | Reconcile FND-112; author remaining topics; Part 8 overview and recap |
| **14 — Part 9 completion** | FND-123–132 | Teaching blueprints, trust/governance coherence review, overview and recap |
| **15 — Book-wide integration** | All nine Parts and all 132 concepts | Final learning journey, cross-Part boundaries, all 18 part pages, editorial and visual production-readiness audit |

### Important sequencing notes

- Part 1 currently has 12 concepts, with FND-09–12 still marked ready for author review. Its overview and recap are drafts until those teaching blueprints are reviewed and the author approves the Part.
- Part 2 and Part 3 have completed topic-level editorial approvals, but their Part overview and recap pages still need to be written.
- FND-111 belongs to Part 7; FND-112 belongs to Part 8. Their existing approvals must be preserved and integrated at their correct positions.
- Do not create concept reader pages before the corresponding approved visual is uploaded. Part overview and recap pages are separate from concept pages and do not require concept PNGs.
- Do not change the canonical sequence merely to make batch sizes equal.

## 4. Interleaved visual evaluation sampling

### Eligibility

A topic may be randomly selected for an evaluation image only when all of the following are true:

- Teaching text is author-approved.
- Topic-specific visual brief is author-approved.
- Exact Part/series label is confirmed.
- The current Project Bible and reusable prompt have been read.
- Previous, next and relevant related concepts have been checked.
- No approved image already exists for that topic.
- The topic has not already been used as an evaluation sample in the current pilot cycle, unless a revision is explicitly being tested.

The current initial eligible pool is maintained in `VISUAL_PRODUCTION_PLAN.md`. It includes FND-19, FND-38 and FND-111, subject to a fresh status check before each generation.

### Sampling rhythm

- After each suitable editorial pass, randomly select one or two eligible topics.
- Prefer not to select two topics that test exactly the same visual demand in the same small sample.
- Keep a simple sample ledger: topic, pass boundary, prompt/identity version, candidate filename, review result and lessons.
- If fewer than one topic is eligible, do not invent a candidate. Continue editorial work until a topic passes the gates.
- A sample may come from an earlier completed Part; it does not have to come from the pass just completed.
- Keep evaluation candidates outside `assets/`. Do not update production image versions or reader-page publication status.

### Quality gates for every evaluation candidate

1. **Conceptual fidelity:** no invented facts, missing essential qualifications or misleading simplification.
2. **First-principles clarity:** the central idea can be understood without unexplained jargon.
3. **Topic boundaries:** no teaching of neighbouring concepts that belong elsewhere.
4. **Visual communication:** one clear central mental model, meaningful reading path and concept-led composition.
5. **Text integrity:** exact title and series label; correct spelling, labels, values and readable handwriting.
6. **Legibility:** inspect full resolution, normal intended page size and thumbnail.
7. **Book coherence:** style belongs to the same book, while composition remains appropriate to the concept.
8. **Page economy:** no filler, repeated definitions, unnecessary icons or density quotas.
9. **Companion fit:** the visual note and intended reader explanation complement rather than duplicate one another.

Record failures and improve the prompt, template or Project Bible only when the evidence supports a general rule. Do not turn one image's local correction into a universal layout rule.

## 5. Completion and release gates

A Part is editorially complete when:
- Its teaching blueprints are author-approved.
- Its concepts form a coherent sequence with no material prerequisite gaps or avoidable duplication.
- Its visual briefs are approved.
- Its overview and recap are author-approved.
- Its cross-Part hand-offs are clear.

The book is editorially complete only when all nine Parts pass those conditions and the 132-concept learning journey has been reviewed as a whole.

Book-wide visual production remains governed by the separate gates in `VISUAL_PRODUCTION_PLAN.md`. Editorial completion, a successful sample image or an individual topic approval does not by itself authorise scaled image production.

## 6. Current starting point

Pass 1 has established the Part-page framework and drafted the Part 1 overview and recap. Next is Pass 2: complete the FND-01–12 review, with particular attention to FND-09–12, then revise the Part 1 pages after the author checkpoint.


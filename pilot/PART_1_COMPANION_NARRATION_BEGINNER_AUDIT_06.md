# Pass 06 — Beginner Comprehension and Teaching-Depth Audit

**Programme:** Part 1 Companion Narration Improvement Programme  
**Date:** 2 January 2027  
**Scope:** Twelve concept pages and four Part 1 sequence pages (sixteen facing-page narration units)  
**Result:** **PASS WITH AUTHOR DECISION REQUIRED — TEACHING IS SOUND, BUT THE CURRENT COPY IS TOO LONG FOR THE PROPOSED ARTWORK-LEFT/ NARRATION-RIGHT SPREAD**

## 1. Executive judgement

The Part 1 narration is coherent, technically accessible and generally well sequenced for an intelligent beginner. The examples are familiar, the main distinctions are explained in plain language, and the important qualifications prevent common misconceptions. No critical comprehension blocker, hidden prerequisite that invalidates the sequence, or major teaching-depth failure was identified.

However, the current copy was developed under a planning range of approximately 120–200 words (with wider diagnostic allowances). That is too generous as a production norm if each artwork occupies the right-hand page and the narration must fit comfortably on the left. The current narrations often behave like compact standalone articles: they explain, qualify, recap, and then add a transition. This can make the spread text-heavy and cause the narration to repeat the visual note's takeaway.

The educational solution is not to impose the same short word count on every topic. It is to establish a tighter editorial budget, remove repeated teaching moves, and reserve words for what the artwork cannot efficiently teach.

**Recommended policy for author decision:**
- Concept narration: **100–140 words preferred; 150 words normal ceiling; 160 absolute ceiling only when a documented teaching need justifies it.**
- Part-opening / coverage / preview pages: **80–120 words preferred; 130 ceiling.**
- Part recap: **140–180 words preferred; 200 ceiling**, because synthesis needs more room; use a distinct recap task rather than repeating the full lesson.
- These counts apply to the narration body, including headings, bullets, takeaway and transition text; exclude page title, image, navigation and frontmatter.
- There is no minimum. A clear 75-word narration is better than 130 words of repetition.

These are proposed editorial limits, not yet adopted policy. The current standard remains v1.0 until the author decides.

## 2. Audit basis and method

Reviewed the live main-branch versions of:
- All twelve integrated concept pages, DNAI-001–012.
- All twelve topic blueprints, including purpose, core teaching, examples, exclusions and visual-composition intent.
- `KNOWLEDGE_ARCHITECTURE.md`, including the four Part 1 movements, transition contracts, prerequisites and Part 1 → Part 2 hand-off.
- `COMPANION_NARRATION_STANDARD.md` v1.0.
- Pass 04 development and Pass 05 SME audit records.
- Author-approved Part 1 overview and recap source documents.
- The four integrated sequence pages: nine-Part map, Part 1 coverage map, Part 1 recap and Part 2 preview.

The audit considered a facing-page reading experience: the artwork is the primary visual explanation on the right; the narration on the left should orient the reader, add reasoning or nuance, and avoid transcribing visible labels or repeating the image's takeaway. It also checked terminology, prerequisite assumptions, example progression, application, cognitive load and page-to-page transitions.

**Word-count note:** Counts are approximate because Markdown tokenisation can treat hyphenated terms, symbols and headings differently. The audit focuses on the size and function of each narration, not false precision in a word counter.

## 3. Overall beginner-comprehension findings

### What works

1. **The learning journey is intuitive.** The four movements progress from the world, to records and meaning, to values and expression, to organisation and shared interpretation.
2. **Examples lower the abstraction barrier.** The garden, library, transaction and plant-care examples are familiar and mostly used with discipline.
3. **Important misconceptions are anticipated.** The copy repeatedly and correctly warns that observations are partial, records are not reality, context does not license invention, experience is not proof, and structure or metadata does not guarantee truth.
4. **The terminology sequence is mostly controlled.** Core terms are introduced near the point of use. The reader is not expected to know databases, programming or computer architecture.
5. **The Part 2 hand-off is appropriate.** DNAI-009 previews the existence of digital encoding but explicitly leaves bit/byte mechanics to Part 2.

### Where the current reading experience can improve

1. **Too many endings.** Many concept pages have a developed explanation, a “Remember” sentence that restates it, and a boundary/bridge that repeats or previews another idea. On a facing page, this can feel like three conclusions.
2. **The narration often redefines what the visual may already label.** The definitions are useful when the visual is not self-explanatory, but should be retained only when they add precision, explain a boundary or support a beginner who reads the text first.
3. **Examples sometimes run longer than their teaching purpose.** A single example is the right choice, but its setup and limitations should be compressed once the mental model is clear.
4. **The Part 1 recap is disproportionately long.** Its current narration revisits nearly every concept in sequence and adds a long caution list. It is closer to a compact chapter summary than a concise facing-page synthesis.
5. **Transition prose is overused.** Navigation already tells the reader what comes next. Keep a conceptual bridge only where it explains why the next idea follows; otherwise remove it.

## 4. Concept-by-concept comprehension and economy audit

| Page | Beginner judgement | Teaching-depth / economy finding |
|---|---|---|
| DNAI-001 — Reality, Events and Observations | Pass | Clear and accessible. The rain example does the work. The final “Remember” repeats the core distinction and the optional transition repeats the next-step idea. This can be reduced to one short closing line or no closing line. |
| DNAI-002 — Observation and Measurement | Pass | Strong comparison and useful qualification. The plant example is easy to follow. The last paragraph and “Remember” overlap; retain the error/limitations point, then remove the repeated summary. |
| DNAI-003 — Entities, Attributes and Relationships | Pass | The library example is concrete and the event refinement is accurate. The opening three questions, example and Remember line restate the same three-part model. The final paragraph can be shorter; keep the contextual qualification and no-database boundary. |
| DNAI-004 — Data | Pass | Transaction record example clearly shows representation and omission. The list of four record examples plus the transaction example is slightly more than needed. Choose one main example and use the final paragraph to explain selection/incompleteness, not restate it. |
| DNAI-005 — Information | Pass | The transaction question demonstrates interpretation well and the unsupported-inference warning is excellent. The final two paragraphs repeat the role of context and evidence. Consolidate them into one concise limitation. |
| DNAI-006 — Context and Meaning | Pass | The “bank” and “12” examples are both useful, but two examples are not necessary for one distinction. Keep one primary example and one short value reference only if it adds a different dimension. The final two paragraphs can be consolidated. |
| DNAI-007 — Knowledge | Pass | The gardener example is strong and properly conditional. The explicit/practical knowledge paragraph introduces an additional distinction that is not central to the page's primary mental model; keep only if the visual and blueprint require it. The final learning-process sentence partly repeats the development already shown. |
| DNAI-008 — Data Types, Values and Units | Pass; dense | Necessary content is present, but the page has three core definitions, conversion, non-measurement examples, number-versus-text contrast and a caveat about technology-specific classifications. This is a legitimate dense page, but the explanation should be tightly edited around the 24 cm example. Keep only one compact set of non-measurement examples and one clear qualification. |
| DNAI-009 — Representation, Formats and Encoding | Pass; highest density | Three related definitions, two date forms, a character-encoding example, ambiguity and file-extension cautions create a heavy left page. The encoding example is valuable and was author-approved in Pass 05. Retain it, but compress the date explanation and remove any qualification already conveyed visually. This page may justify the 160-word exception. |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | Pass | The Maple plant example and category distinctions are clear. The second explanation of unstructured data and the broad-category caveat overlap. Combine them into one paragraph; keep the important point that organisation does not equal usefulness or quality. |
| DNAI-011 — Metadata | Pass | The photo example works, but it is elaborated with several metadata fields and then a second list of resource types and storage locations. Use fewer examples. Retain the important distinction that metadata describes but does not prove the resource's truth or provenance. |
| DNAI-012 — Schemas, Semantics and Vocabularies | Pass; dense | Three definitions and a two-team example are necessary. The example's questions are useful but can be shortened. The two concluding paragraphs repeat that labels/structure do not guarantee meaning or quality. Consolidate while preserving the distinction among structure, meaning and shared terms. |

No concept requires additional foundational teaching before it can be understood. The most demanding pages are DNAI-008, DNAI-009 and DNAI-012; their density is intrinsic to the concepts, so the solution is selective phrasing and visual support, not removing essential distinctions.

## 5. Four sequence pages

- **Nine-Part Journey:** appropriate orientation, but it can be shorter. Its job is to establish the overall route and reassure beginners, not summarise all later subjects.
- **Part 1 Coverage Map:** the four-movement explanation is useful, but the opening repeats the approved Part overview. The last paragraph also restates the intended outcome. A concise orientation of roughly 100–120 words is sufficient.
- **Part 1 Recap:** currently the longest sequence narration and too detailed for a single facing page. It repeats all twelve concepts and several cautions. Retain a single integrated mental model, three or four high-value distinctions, and one short “what to do with this understanding” prompt. Target 140–180 words, ceiling 200.
- **Part 2 Preview:** clear and proportionate. It can remain near its current length or be trimmed slightly. It should preserve the question that motivates the next Part.

These four pages have different instructional functions; do not force them into the concept-page template.

## 6. Proposed two-page spread writing policy

The following is recommended as a replacement for Section 3 of `COMPANION_NARRATION_STANDARD.md` v1.0, subject to author approval:

> ### Length for an artwork-and-narration spread
> The visual note and its companion narration form one two-page learning unit. The visual carries the central mental model, primary example and visible relationships. The narration adds the explanation a beginner cannot safely infer: why the relationship matters, how to interpret the example, and the one or two qualifications needed to avoid misunderstanding.
>
> For concept pages, aim for **100–140 words**. Treat **150 words as the normal ceiling** and **160 words as an exceptional ceiling** only when a specific teaching need is recorded. There is no minimum. A short concept may need far fewer words.
>
> For orientation, coverage and preview pages, aim for **80–120 words**, with a **130-word ceiling**. For a Part recap, aim for **140–180 words**, with a **200-word ceiling**.
>
> Count all narration text, including subheadings, bullets, “Remember” lines and transitions. Exclude the page title, artwork, frontmatter and navigation.
>
> Do not spend words repeating labels, definitions, examples or takeaways that the artwork already makes clear. A brief shared phrase is acceptable when it reinforces the central distinction. Prefer one developed example, one important qualification and one useful bridge over multiple examples and repeated conclusions.
>
> Word limits are production controls, not learning objectives. If a concept cannot be taught accurately within the ceiling, first simplify the example and remove redundancy; if essential teaching still cannot fit, record the reason and seek an author-approved exception or reconsider the spread design.

This policy is tighter than the existing 120–200-word planning range. It is designed to protect whitespace and readability on the left page while preserving enough room for explanation.

## 7. Recommended editorial treatment

If the author approves the word policy, the next editing action should be a controlled compression pass:
- Reduce the twelve concept narrations to the proposed budgets.
- Preserve all author-approved technical refinements, including the DNAI-003 event example and DNAI-009 character-encoding example.
- Do not remove a qualification merely to meet a number.
- Remove redundant “Remember” lines where the visual already supplies the takeaway.
- Keep transitions only where they add conceptual continuity beyond navigation.
- Compress the four sequence pages according to their distinct roles.
- Present a before/after word-count table and the full revised copy for author approval before integrating any changes.

## 8. Limitations and status integrity

This was a textual beginner-comprehension and teaching-depth audit. The selected PNGs were not directly viewable through the repository connector in this pass. Therefore:
- No claim is made that the narration duplicates a specific visible label, annotation or visual panel.
- The redundancy findings are based on the topic blueprints' intended visual content and the text's own repetition, not verified pixel-level comparison.
- Artwork lettering, visual density, legibility and actual left/right spread balance remain unverified.
- No learner testing or measured reading-time study was conducted.
- No canonical page, standard, blueprint, artwork, selected image version, approval state or publication state was changed in this pass.

## 9. Exit decision

**Pass 06 is complete: PASS WITH AUTHOR DECISION REQUIRED.** The teaching is sound, but the current word policy is not well matched to the proposed facing-page format. A tighter budget is recommended before editing the approved copy.

**Author decisions requested:**
1. Accept or revise the proposed word budgets and counting rules in Section 6.
2. If accepted, authorise a controlled compression pass across all sixteen pages, with all changes presented for review before integration.

Until those decisions are made, `COMPANION_NARRATION_STANDARD.md` remains v1.0 and all sixteen canonical pages remain unchanged and `narration_status: author-approved`.



## Author decision and controlled compression — 2 January 2027

The author explicitly accepted the proposed word budgets and authorised controlled compression across all sixteen pages. The decision is implemented; the earlier “author decision required” conclusion above is superseded by this section.

- Adopted the concept, sequence-page and recap ranges/ceilings documented in Section 3 of `COMPANION_NARRATION_STANDARD.md` version 1.1.
- Compressed all twelve concept pages and four sequence pages. Full implementation record and final word-count matrix: `pilot/PART_1_COMPANION_NARRATION_COMPRESSION_06A.md`.
- All sixteen narrations remain `narration_status: author-approved`; no image, blueprint, page identity, selected artwork version or publication state changed.
- Pass 06 is closed as **PASS — controlled compression integrated**. Actual PNG pixel inspection, artwork–narration pairing and reader/print testing remain separate open gates.

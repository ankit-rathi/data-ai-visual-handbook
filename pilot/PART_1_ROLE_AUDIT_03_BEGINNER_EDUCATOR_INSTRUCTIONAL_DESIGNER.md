# Part 1 — Beginner Educator / Instructional Designer Audit

**Role Audit 03**  
**Date:** 31 December 2026  
**Scope:** Part 1 — Understanding the World and Data (DNAI-001–012), four Part-level reader pages, and the Pass 06 narration drafts.  
**Status:** COMPLETE — **PASS WITH LEARNING-DESIGN REFINEMENTS**  
**Author approval:** Required for all proposed content or learning-experience changes.

## 1. Executive judgement

Part 1 has a sound beginner learning journey. Its twelve concepts move from familiar experience toward increasingly abstract ways of describing, recording, interpreting, expressing and organising data. The sequence is coherent, the examples are mostly accessible, and the explanations generally protect important conceptual boundaries.

**The learning architecture does not need restructuring.** No concept should be added, removed, split, merged or reordered as a result of this audit.

Four issues deserve attention before final editorial integration:

1. **The visual-note/narration relationship needs a single clear editorial contract.** Pass 06 narration drafts often revisit examples and explanatory sequences already present in the published concept pages. If both texts are printed together, the reader may encounter duplication rather than complementary teaching. The final spread should contain one approved narration, not two competing explanations.
2. **DNAI-008–012 carry a noticeable rise in abstract terminology.** The content is appropriate, but the learner needs deliberate pacing, local explanation and carefully chosen examples—especially for representation, format and encoding, and for schema, semantics and vocabulary.
3. **There are few explicit opportunities to retrieve, apply and check understanding.** “Remember” and “Keep in mind” statements summarise; they do not test whether the reader can distinguish or use the ideas. A small number of optional, low-friction learning checks would strengthen the book without turning it into a workbook.
4. **The Part 1 opening and closing pages need distinct learner jobs.** The coverage map is an orientation; the recap should help the reader reconstruct the ideas, not simply reread a second description of the same map. Reusing the map image is acceptable only if recap narration and design change the learning task.

These are targeted refinements, not reasons to rewrite the book. The eight proposals from Role Audit 02 remain unapproved; this audit evaluates their learner impact but does not implement them.

## 2. Audit method and limits

Reviewed the live repository versions of:
- all twelve published reader pages (DNAI-001–012);
- the Pass 06 package containing twelve concept narrations and five Part-level content drafts;
- the nine-Part journey, Part 1 coverage map, recap and Part 2 preview pages;
- the locked learning sequence and transition responsibilities in KNOWLEDGE_ARCHITECTURE.md;
- the Pass 05 beginner-comprehension audit, Role Audit 02 SME findings and Part 1 publication charter.

The review considered novice prior knowledge, cognitive load, vocabulary, example scaffolding, concept transitions, explanation depth, likely misconceptions, retrieval/application opportunities, and the relationship between visual and verbal explanations.

**Visual limitation:** The GitHub file interface exposed Markdown content but not PNG pixels in a usable visual-inspection channel. This pass assesses the intended instructional role of the visual notes and their textual pairings, not actual image legibility, visual hierarchy, visual accuracy or text-image alignment. Existing author approvals remain untouched. Image-level questions remain for Role Audit 04 when the actual images can be inspected.

**Reader-testing limitation:** This is an expert desk audit, not a study with novice readers. No comprehension, reading-time, retention or usability results are claimed.

## 3. Learning-design principles applied

The audit used practical instructional-design tests rather than treating a single learning theory as a rigid template:

- **Manage novice cognitive load:** introduce a small number of new ideas at a time; explain essential terms near first use; use examples to make abstract distinctions visible. Cognitive-load research highlights the risk of overwhelming working memory with too many interacting elements and supports worked examples for novices. See https://link.springer.com/article/10.1007/s10648-010-9145-4.
- **Make words and visuals complementary:** a diagram and explanation should help build one coherent mental model, not force learners to reconcile disconnected sources or read the same content twice. Multimedia-learning research identifies coherence, signalling, spatial contiguity and segmenting as relevant principles. See https://doi.org/10.1111/jcal.12197.
- **Support varied access and expression:** clear vocabulary, multiple ways to perceive an idea, flexible navigation and opportunities to express understanding align with CAST's Universal Design for Learning Guidelines 3.0. See https://udlguidelines.cast.org/.
- **Move beyond recognition:** learners should occasionally retrieve an idea from memory, explain a distinction or apply it to a fresh example. This audit recommends modest, optional checks, not a high-stakes quiz or workbook.

These principles guide the recommendations; they do not establish that a particular layout or activity has been empirically validated for this book.

## 4. Concept-by-concept learner audit

| Concept | Learner-readiness judgement | Main teaching observation / refinement |
|---|---|---|
| **DNAI-001 — Reality, Events and Observations** | **Strong** | Garden/rain example is concrete and low-jargon. The distinction between the world, what happens and what is noticed is a strong opening mental model. Keep the point that observations are selective and may be incomplete. |
| **DNAI-002 — Observation and Measurement** | **Strong, with precision refinement** | Comparing plant heights gives a clear worked example. Introduce attribute, defined method and unit in a stable order. The Role Audit 02 proposal to say “defined method” rather than “agreed method” improves precision without increasing learner burden. Preserve the point that not all observations should be quantified. |
| **DNAI-003 — Entities, Attributes and Relationships** | **Strong** | The library example makes the three roles visible. “Entity” is the first formal modelling term; its plain-language definition appears immediately. The contrast—title describes a book, borrowing connects a reader and book—helps prevent attributes and relationships blending. |
| **DNAI-004 — Data** | **Strong** | The transaction example makes recording tangible and reinforces that a record is not the event itself. “Recorded representation” is a necessary abstraction but is explained in context. Maintain the boundary from DNAI-003: conceptual description first, recorded representation next. |
| **DNAI-005 — Information** | **Strong, with boundary watchpoint** | The transaction example shows how a question directs attention to selected fields and how a claim should stay within the record. Keep the wording “was recorded as completed”; do not let the learner infer intent, cause or legitimacy. Avoid teaching the full breadth of context here, because DNAI-006 owns that next step. |
| **DNAI-006 — Context and Meaning** | **Strong** | “Bank” and “12” are accessible examples. Keep the emphasis on circumstances that shape interpretation, rather than repeating the act of answering a question from a record. |
| **DNAI-007 — Knowledge** | **Strong, with qualification retained** | The gardener example shows that knowledge develops by connecting information, evidence and experience, rather than by automatic conversion. Retain plant-specific, conditional wording and the idea that understanding is revisable. |
| **DNAI-008 — Data Types, Values and Units** | **Needs deliberate scaffolding; acceptable after targeted refinement** | This is the first substantial terminology cluster: type, value, unit, quantity, measurement, text, Boolean and identifier. The 24 cm example is effective, but teach the three questions before adding other categories. Then contrast a measured value with a label such as “Maple” and the text “24”. The unit wording proposal from Role Audit 02 is worth adopting after author approval. |
| **DNAI-009 — Representation, Formats and Encoding** | **Highest conceptual teaching risk** | Three related abstractions are introduced together. The date example makes representation and format tangible, but the current page and Pass 06 narration do not make encoding sufficiently concrete. Add a short mapping example, distinguishing the rule from the resulting expression. Resolve the SME proposal for a non-binary example before calling this concept beginner-complete. Do not introduce binary, bytes or Unicode mechanics here. |
| **DNAI-010 — Structured, Semi-Structured and Unstructured Data** | **Good, but dense** | The three forms describing the same plant are a strong comparison. Keep “predefined organisation” prominent. The terms are long and unfamiliar; avoid forcing the reader to decode all three labels while also learning a new example. Explain that these are broad categories, not rigid mutually exclusive boxes. |
| **DNAI-011 — Metadata** | **Strong** | The photograph example supports a simple content-versus-description distinction. Keep the “metadata is not proof” limitation; it develops a valuable critical-thinking habit. Do not let a long list of metadata uses compete with the main idea. |
| **DNAI-012 — Schemas, Semantics and Vocabularies** | **Needs deliberate scaffolding; acceptable with a worked contrast** | This is the densest concept because three abstract agreements must be distinguished. The two-team plant-record example is appropriate. Teach the questions in sequence: expected shape, intended meaning, shared terms. Revisit one field such as “condition” through all three. Avoid introducing validation technology, ontologies or data contracts here. |

### Concept-level conclusion

DNAI-001–007 are accessible and well scaffolded. DNAI-008–012 are necessarily more abstract, but should not be made artificially simpler by removing essential distinctions. Instead, slow the introduction of terms, make each distinction answer a different question, and use one worked example at a time.

## 5. Cross-concept learning progression

### First movement — Understand the world (DNAI-001–003)
**Result: Strong.** The reader starts with familiar experience and gradually acquires the language needed to describe it. Do not introduce data-record structures or database terminology before DNAI-004; the learner should first understand what is being described.

### Second movement — Understand records and meaning (DNAI-004–007)
**Result: Strong, with one distinction to reinforce.** Keep three learner questions separate:
- DNAI-005: What can this record support as an answer to this question?
- DNAI-006: What surrounding circumstances help us understand what this expression or value means?
- DNAI-007: How does understanding develop when information is connected with evidence, experience and prior understanding?

A short contrast in the recap can reinforce this without adding another concept.

### Third movement — Understand values and expression (DNAI-008–009)
**Result: Coherent but cognitively demanding.** DNAI-008 answers “what kind of value, which value, and in what unit?” DNAI-009 answers “how is the content expressed and according to which conventions or mapping rules?” Keep these questions visible. Do not teach digital encoding mechanics yet.

### Fourth movement — Understand organisation and shared interpretation (DNAI-010–012)
**Result: Coherent, with terminology load to manage.** DNAI-010 is about how content is organised; DNAI-011 is about information describing a resource; DNAI-012 is about expected structure, intended meaning and shared terms. Repeat these distinctions in plain language, not only as technical labels.

## 6. Narration and visual-note pairing

### 6.1 One narration must be canonical

Pass 06 drafts are generally readable and conversational, but several closely follow examples, explanatory sequences and conclusions already present in the published concept pages. This is particularly noticeable in DNAI-001–007 and DNAI-010–012.

That is not necessarily a content defect: the existing page copy and Pass 06 drafts were written for different presentation states. It becomes a defect if the final spread prints both as separate explanatory layers.

**EDU-03-01 — High priority, integration gate:** Before layout integration, decide whether the Pass 06 narration becomes the canonical facing-page explanation and the existing prose on the concept page is retired from the print layout, or whether the existing prose remains canonical and Pass 06 is used only to fill identified gaps. Do not print both in full. Preserve source text and approval history until the author decides.

### 6.2 Make the visual note and narration complementary

The intended division of labour is sound:
- Visual note: central mental model, relationships, memorable structure and visual comparison.
- Narration: guided explanation, example reasoning, qualifications, limitations and links to neighbouring concepts.

The narration should not repeat every label. It should also not introduce several new concepts absent from the visual without a clear reason. The two should be independently understandable but mutually reinforcing.

**EDU-03-02 — High priority, integration gate:** For each concept, identify one or two things the narration contributes that are not already fully communicated by the visual—for example, a worked interpretation, an important limitation or a boundary from the next concept. This is an editorial check, not a new permanent register.

### 6.3 Retain a flexible reading routine

The Pass 06 how-to-use draft is welcoming and appropriately avoids claiming that every reader learns in the same way. Its path—inspect the visual, read the explanation, move between them, then try to explain the idea in one's own words—is useful.

**EDU-03-03 — Medium priority:** Retain the optional explain-it-back prompt. Do not describe it as a guarantee of mastery or make readers complete a compulsory activity after every page.

### 6.4 Layout remains unvalidated

A fixed two-page spread may provide a stable rhythm, but its instructional value depends on whether readers can comfortably see the visual and read the narration without excessive page-turning or split attention. This audit does not validate the proposed left/right layout or actual image size. Pass 08's desk-based recommendation remains provisional until production proof and reader testing.

## 7. Retrieval, application and feedback

The concept pages contain “Remember” statements and the Pass 06 narrations contain “Keep in mind” statements. These are useful summaries, but they mainly support recognition. There are few explicit opportunities to retrieve an idea without looking, discriminate between neighbouring concepts or apply it to a fresh example.

**EDU-03-04 — Medium priority:** Prototype four optional learning checks, one after each learning movement, rather than twelve compulsory quizzes:

1. **After DNAI-001–003:** In a new everyday situation, identify one event, one observation, one entity, one attribute and one relationship.
2. **After DNAI-004–007:** Given a short record and a question, state what the record supports, what context is missing, and what would be an unsupported conclusion.
3. **After DNAI-008–009:** Explain the difference between a value's type, its value, a measurement unit and the way the value is expressed.
4. **After DNAI-010–012:** Given a short labelled record, distinguish its organisation, descriptive metadata, expected structure, intended meaning and shared terms.

Keep prompts short, optional and non-graded. If answers are included, put them after the prompt or in a separate answer key so readers can attempt retrieval first. These prompts are proposed; no exercise pages have been created.

## 8. Part-level pages

| Page | Learner job | Audit result / recommendation |
|---|---|---|
| **Nine-Part Journey** | Motivate and orient the reader in the whole series. | **Pass.** Text establishes a clear journey and positions Part 1 as the start. Keep it high-level; the artwork must carry canonical Part titles. It should not become a second contents page. |
| **Part 1 Coverage Map** | Set expectations and show the four movements. | **Pass with SME wording proposal outstanding.** The movements are coherent. The opening should make selection and observation clear so data is not implied to arise directly from reality. |
| **How to Use This Book** | Explain the complementary visual/narration method and navigation. | **Pass with small enhancement.** Keep the optional explain-it-back prompt. Recommend reading in sequence while allowing readers to revisit topics. |
| **Part 1 Recap** | Help the reader reconstruct and connect the mental model. | **Needs stronger separation from the coverage map.** Reusing the same image risks signalling “same page again”. Reuse is acceptable if recap treatment adds a new task: retrieve the four movements, compare key distinctions or answer a synthesis prompt. Do not commission duplicate artwork solely to avoid reuse. |
| **Part 2 Preview** | Create a forward question and close the learning journey. | **Pass with SME wording proposal outstanding.** The bridge from what data means to how computers represent and process it is appropriate. Use precise, non-anthropomorphic wording and do not pre-teach Part 2. |

## 9. Prioritised recommendations and author decisions

| ID | Priority | Recommendation | Why it matters |
|---|---|---|---|
| EDU-03-01 | **High — integration gate** | Choose one canonical narration per concept; do not print existing page prose and Pass 06 draft in full together. | Prevents avoidable duplication and bloated spreads. |
| EDU-03-02 | **High — integration gate** | For each concept, identify what the narration adds beyond the visual note. | Ensures the paired format has a real instructional purpose. |
| EDU-03-03 | Medium | Retain the optional explain-it-back instruction. | Encourages active recall without prescribing a learning style. |
| EDU-03-04 | Medium | Prototype four short optional learning checks at the movement boundaries. | Supports retrieval, discrimination and application rather than rereading alone. |
| EDU-03-05 | **High — content gate** | Resolve the encoding example in DNAI-009 before calling it beginner-complete. | The present explanation names encoding but does not make its mapping operation tangible. |
| EDU-03-06 | Medium | Give DNAI-008–012 a deliberate term-introduction sequence. | Reduces avoidable cognitive load in the densest section. |
| EDU-03-07 | Medium | Give the recap a synthesis task distinct from the opening coverage map. | Makes reuse of the map image purposeful rather than repetitive. |
| EDU-03-08 | Medium | Test one novice reader on DNAI-005/006 and DNAI-008–012 before freezing final copy. | These are the most likely points for conceptual blending or overload. |

### Relationship to Role Audit 02

The eight SME proposals remain unapproved and unchanged. From a learning-design perspective:
- **SME-02-02 (encoding example)** is the most important to resolve before release.
- **SME-02-01 (defined method)** and **SME-02-03 (unit wording)** improve precision while supporting clear novice explanations.
- **SME-02-04 (plant-specific qualification)** protects against overgeneralising a teaching example.
- **SME-02-05 (working definitions)** is best handled once in orientation, not repeated on every page.
- **SME-02-06 (recap unit qualification)** avoids a misleading generalisation.
- **SME-02-07 (coverage-map opening)** reinforces the reality → selective observation → recording distinction.
- **SME-02-08 (Part 2 preview)** improves the transition without increasing technical load.

No proposal has been implemented by this audit.

## 10. Publication and repository implications

- Keep the twelve-concept sequence and existing page IDs, filenames and image references.
- Keep the Pass 06 narration package marked as an editorial draft until author review.
- Do not add a permanent learning-design register or duplicate roadmap. This report is the evidence record; the Roadmap remains the single live status source.
- If the author approves narration, integrate it into the canonical reader-page source in a controlled batch and preserve content/history. Do not create duplicate parallel concept pages.
- If optional learning checks are approved, place them at movement boundaries in the existing reader flow or recap design; do not create twelve new pages by default.
- The three Part-level artworks retain their existing author-approved status. This pass does not validate their pixels or spelling.
- No artwork was generated, edited, replaced, selected or promoted.
- No page, blueprint, narration, example, publication state or approval state was changed in this pass.

## 11. Exit decision

**Role Audit 03 — Beginner Educator / Instructional Designer: COMPLETE.**

**Result: PASS WITH LEARNING-DESIGN REFINEMENTS.** Part 1's sequence and educational foundation are sound. The book can proceed to the visual storytelling role, while the high-priority narration-integration and encoding issues remain visible gates for editorial integration and release.

**Next:** Role Audit 04 — Visual Storytelling Director. Inspect the actual twelve concept images and three distinct Part-level artworks at usable resolution; assess visual hierarchy, conceptual storytelling, legibility, brand coherence and whether each image performs its intended teaching job. If pixels cannot be accessed, record affected checks as NOT REVIEWABLE rather than infer quality from filenames or approval metadata.

The author retains final authority over all proposed changes.

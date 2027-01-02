# Companion Narration Editorial Standard

**Project:** The Visual Handbook of Data & AI — From Data To Decisions  
**Applies to:** Concept reader pages paired with approved visual notes  
**Current rollout:** Part 1 — DNAI-001–DNAI-012  
**Standard status:** Operational editorial standard; author approval remains required for publication copy  
**Version:** 1.0  
**Established:** 2 January 2027

## 1. Purpose

Companion narration and artwork form one learning unit.

- **The artwork makes the central concept visible.** It should establish the main mental model, important relationships and a primary example in a quick visual encounter.
- **The narration makes the concept understandable.** It explains what a beginner cannot safely infer from the picture alone: reasoning, interpretation, context, qualifications, implications, exceptions and useful connections.

The narration must deepen the artwork, not act as a verbal inventory of its labels and not compete with it for attention.

**Editorial test:** after experiencing both together, can a beginner explain the idea accurately, understand why it matters and recognise the most important boundary or limitation?

## 2. Audience and voice

Write for an intelligent, curious reader with no assumed technical or professional background.

- Use plain, natural, adult-friendly English.
- Prefer familiar words; introduce a technical term only when it earns its place.
- Explain a necessary term at first use, in the sentence where it becomes useful.
- Use direct, concrete sentences and active voice where natural.
- Be respectful and precise, never childish, patronising, promotional or conversationally chatty.
- Avoid unexplained acronyms, jargon clusters, fashionable buzzwords and unnecessary parenthetical asides.
- Do not assume the reader knows how a business, computer system, database or scientific discipline works.
- Use internationally understandable examples and spelling consistently with the book's house style.

The voice should resemble a thoughtful educator explaining an idea clearly—not a textbook trying to sound authoritative and not an AI-generated summary.

## 3. Length: enough, not uniform

The artwork and narration are designed as a two-page learning unit: artwork on the right, companion narration on the left. The visual should carry the central mental model, primary example and visible relationships. The narration should add the explanation a beginner cannot safely infer: why a relationship matters, how to interpret it and which qualifications prevent misunderstanding.

For the current Part 1 rollout, use these editorial limits:

| Page type | Preferred range | Normal ceiling | Exceptional ceiling |
|---|---:|---:|---:|
| Concept pages (DNAI-001–012) | 100–140 words | 150 words | 160 words |
| Series map, coverage map and Part 2 preview | 80–120 words | 130 words | 130 words |
| Part recap | 140–180 words | 200 words | 200 words |

There is **no minimum**. A clear 75–90-word narration is preferable to padding a simple concept. The exceptional 160-word concept ceiling requires a documented teaching reason and editorial review; it is not a target.

Count all narration prose, including headings, bullets, takeaways and transitions. Exclude page title, frontmatter, artwork, navigation and image alt text.

Do not remove an essential distinction, example or qualification merely to meet a limit. If a page exceeds its ceiling, first remove repetition, artwork transcription, redundant takeaways and unnecessary transitions. Then reconsider whether each example earns its space. Word count never overrides accuracy, comprehension or visual complementarity.

## 4. The narration's teaching responsibilities

Across the page, satisfy the relevant responsibilities below. They are editorial questions, not mandatory headings or a fixed sequence.

1. **Orient:** establish the concept or the question the reader should consider. Do not merely repeat the title or transcribe the artwork's central label.
2. **Explain:** make the underlying idea, mechanism, distinction or relationship understandable. Define terms where needed.
3. **Make it concrete:** walk through the approved primary example or add a small supporting example when it resolves a likely misunderstanding. Explain what the example demonstrates.
4. **Establish significance:** show why the concept matters or what it helps someone understand or do.
5. **Qualify:** state the important limitation, uncertainty, exception or common misconception needed to prevent a misleading interpretation.
6. **Connect:** where useful, relate the idea to an earlier concept or prepare the reader for the next one in a short bridge. Never reteach the previous page or prematurely teach a later concept.

Not every concept needs all six responsibilities at equal length. The relevant topic blueprint and canonical learning architecture determine what is essential.

## 5. Artwork–narration complementarity

Before drafting or editing, inspect the approved artwork when it is actually available, alongside the topic blueprint and current reader page.

For each important element, decide whether it belongs primarily in the visual, narration or both:

- **Visual-first:** the central mental model, spatial/structural relationships, key comparison, process shape, primary example and concise labels.
- **Narration-first:** reasoning that cannot be shown economically, step-by-step interpretation, background context, subtle distinctions, qualifications, exceptions, uncertainty and implications.
- **Shared:** the core concept name and one essential distinction may appear in both when repetition reinforces learning. The wording should not simply duplicate itself.

Rules:
- Do not narrate every arrow, object, label, colour or panel that is already self-explanatory.
- Do not assume the picture explains why a relationship matters or what its limits are.
- Do not introduce a new claim, example or interpretation that conflicts with the artwork or approved blueprint.
- If the artwork is ambiguous or wrong, flag the visual issue; do not use prose to silently repair a misleading diagram.
- Do not make the narration dependent on tiny visual lettering or on an element that has not been verified.
- Keep the artwork meaningful as a quick visual introduction and the narration useful as a coherent explanation when read closely.

A brief reference to a visible element is appropriate when it directs attention to a meaningful relationship. Description becomes wasteful when it merely tells the reader what they can already see.

## 6. Conceptual accuracy and source of truth

The authority order is:

1. `KNOWLEDGE_ARCHITECTURE.md` governs concept sequence, prerequisites, boundaries and Part hand-offs.
2. The relevant canonical `topics/DNAI-NNN-*.md` blueprint governs concept meaning, teaching scope, approved examples and exclusions.
3. Verified evidence and source requirements govern claims that require factual support.
4. The approved artwork communicates the selected visual model; it does not override a technical or conceptual correction.
5. This standard governs the writing and pairing of the companion explanation.

Preserve important distinctions and qualifications. Do not turn a useful working definition into a universal law. Do not imply correlation proves causation, an example proves a general rule, a label guarantees meaning, metadata guarantees truth, or a structurally valid record is semantically correct.

When a proposed edit changes meaning, scope, a technical claim, an example's factual premise or a boundary with another concept, record it for review and obtain author approval. Do not silently change an approved blueprint or concept architecture during copy-editing.

## 7. Examples and continuity

- Prefer one well-developed, familiar example over a list of unrelated examples.
- Reuse the book's running examples when doing so builds a meaningful mental model across pages.
- Change the example when repetition would obscure the new concept's distinct teaching responsibility.
- Make clear what a hypothetical or illustrative example demonstrates; do not present invented details as real observations.
- Use realistic values, units, dates and labels. Check their internal consistency.
- Explain the inference supported by an example and, where useful, what it does not support.
- Do not force every concept into the garden example if it becomes unnatural or less clear.
- Avoid adding examples simply to increase word count.

## 8. Terminology and cognitive load

- Introduce only the terms needed to understand this page.
- Define a term in plain language before relying on it.
- Prefer one consistent term for one concept; do not vary wording for stylistic novelty where it could imply a technical distinction.
- Distinguish everyday and technical meanings when the difference matters.
- Expand acronyms on first use, if they are needed at all.
- Avoid unexplained lists of standards, tools, formats, frameworks or product names.
- Keep later concepts as brief signposts only; do not create hidden prerequisites.
- Use formatting sparingly to reveal structure, not decorate ordinary prose.

## 9. Page structure and formatting

The existing reader-page Markdown structure remains canonical: frontmatter, concept heading, approved visual-note embed, companion explanation, optional useful subheadings, one concise closing takeaway where it adds value, and the existing navigation footer.

Use the lightest structure that makes the explanation easy to follow:
- A short opening paragraph can establish the concept.
- Subheadings are useful when the explanation has genuinely different movements (for example, a distinction, an example and a limitation).
- Bullets are for a small set of parallel items, not for converting every sentence into fragments.
- Numbered steps are for a real sequence, not decoration.
- A final **Remember** sentence is optional. Retain it when it crystallises the learning; remove or change it if it merely repeats the artwork's takeaway or the paragraph immediately above.

Do not impose identical subheadings, paragraph counts, bullets or page templates on all twelve concepts. Preserve the existing page title, frontmatter, image path, blueprint reference and navigation unless the task explicitly includes a separately validated correction.

## 10. Readability and sentence-level editing

- Give each paragraph one clear job.
- Prefer concrete subjects and verbs.
- Break a sentence when it carries too many definitions, qualifications or separate ideas.
- Use examples close to the concept they clarify.
- Avoid filler openings, repeated conclusions, vague phrases such as “in today's world”, and empty claims that something is “important”.
- Avoid saying the same thing in the opening, a subheading, a takeaway and a final paragraph.
- Use bold for a small number of terms or essential distinctions, not whole paragraphs.
- Read the page as a continuous explanation, not as isolated bullets.
- Preserve nuance; simplicity is not the same as removing conditions that make a statement true.

## 11. Editorial review checklist

A narration is ready to propose for author approval when all applicable checks pass:

### Teaching and accuracy
- [ ] The page has one clear teaching responsibility aligned to its blueprint.
- [ ] A beginner can explain the concept in their own words after reading the artwork and narration.
- [ ] Necessary terms and prerequisites are explained.
- [ ] The example is clear, realistic or explicitly illustrative, and technically consistent.
- [ ] Important limitations and likely misconceptions are addressed.
- [ ] No unsupported claim, hidden assumption or misleading simplification has been introduced.

### Pairing and economy
- [ ] The narration adds meaningful explanation beyond the visible artwork.
- [ ] It does not mechanically describe what the reader can already see.
- [ ] Any intentional repetition reinforces a key idea rather than duplicating prose.
- [ ] The artwork and narration agree; neither silently repairs or contradicts the other.
- [ ] Every paragraph earns its place.
- [ ] Length is proportionate to the learning need, not a quota.

### Sequence and editorial quality
- [ ] The page respects earlier prerequisites and later concept boundaries.
- [ ] It does not repeat a neighbouring page's teaching responsibility.
- [ ] Any transition is brief and useful.
- [ ] Language is plain, precise, consistent and readable aloud.
- [ ] The existing page structure, image reference and navigation are preserved.
- [ ] Technical or meaning-changing proposals are flagged rather than silently accepted.

## 12. Workflow and approval states

For Part 1, use this order:

1. Establish the standard (this document).
2. Select two contrasting representative concepts and prototype narration against the standard.
3. Review the prototypes for beginner comprehension, length, complementarity and voice; revise the standard only if evidence justifies it.
4. Develop or refine the remaining ten narrations using the approved standard.
5. Complete subject-matter, beginner-educator, developmental-copy and artwork-alignment reviews.
6. Present the complete batch for author review.
7. After explicit author approval, integrate the final wording into the existing `pages/` files. Do not create a separate narration directory or a competing canonical copy.
8. Verify page links, image references, frontmatter and navigation; update the Roadmap and handoff.

Use clear states in pass records: **draft** (under development), **reviewed** (audited but not author-approved), **author-approved** (explicit author acceptance), and **integrated** (approved copy placed in its canonical reader page). A reviewed draft is not automatically approved or published.

The historical Part 1 Pass 06 narration package remains useful draft evidence. It does not automatically replace the existing published reader-page copy. Compare the two, select one canonical explanation per concept, and integrate only after author approval. Never print both complete narrations back-to-back.

## 13. Scope of this standard

This standard currently governs the twelve Part 1 concept narrations. It is designed to be reusable for Parts 2–9, but future Parts may identify concept-specific needs through controlled review. A global change to this standard must be versioned and reflected in the relevant authoring instructions; local exceptions should be documented in the relevant pass rather than creating competing standards.

It does not prescribe audio narration, page trim, typography, print layout, illustration composition or the two-page spread experiment. Those remain governed by their respective production decisions and evidence.

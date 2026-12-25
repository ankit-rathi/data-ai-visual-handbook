# Project Bible — The Visual Handbook of Data & AI

## The simple vision
Create a book of original, hand-drawn visual notes that teaches Data and AI from first principles. It should feel like a knowledgeable educator's illustrated notebook: approachable, memorable and technically trustworthy.

This is not a glossary of disconnected definitions, a corporate infographic collection or a conventional text-heavy textbook.

## Reader promise
A beginner can understand each page on its own. A curious reader can follow the sequence to build a complete, connected understanding of Data and AI. A practitioner can use the book as a visual reference.

## Five rules
1. **One concept per page.** Each page gives a holistic explanation of one canonical concept.
2. **No duplicated lessons.** Every concept has one home. Other pages may refer to it but should not repeat its explanation.
3. **Build knowledge in order.** A concept must not rely on an unexplained prerequisite.
4. **Teach visually.** Illustrations, diagrams, examples and handwritten annotations carry the explanation; they are not decoration.
5. **Keep production lightweight.** One concept plan, one page image, one review.

## What one concept page should teach
Select the elements that matter for that concept:
- Meaning: what it is, in plain language.
- Need: what problem it solves or why it exists.
- Mental model: the simplest useful way to understand it.
- Mechanism: how it works, including important components or steps.
- Example: one concrete example that makes the idea real.
- Boundaries: what it is not, common confusion, assumptions and limitations.
- Connections: prerequisites and the next concepts it enables.

This is a holistic teaching checklist, not a fixed page layout. Choose one dominant visual story and a natural reading path. A reader should be able to explain the concept after studying the page.

One page is the default. Use **Concept — Part I / Part II** only when a concept genuinely needs progressive depth. Both parts retain the same canonical concept ID. Do not split a concept artificially or combine two independent concepts to save pages.

## No repetition
- Give every concept one canonical ID and one primary teaching location.
- Explain prerequisites properly in their own pages.
- On later pages, use a short reminder or cross-reference rather than repeating a previous lesson.
- Reuse examples only when they help connect ideas; do not repeat the same explanation.
- Supporting concepts may be mentioned but must not quietly become second lessons.
- Review every new page against the existing book for duplication.

## Hand-drawn visual identity
The page must look like a hand-drawn visual note made by a knowledgeable human educator.

**Use:** organic pencil/fineliner/marker strokes; hand-drawn objects and diagrams; hand-lettered headings; concise handwritten annotations; arrows, circles, braces and underlines; warm off-white paper; restrained pastel accents; dark ink; natural composition and generous whitespace.

**Avoid:** corporate infographics, PowerPoint layouts, dashboards, UI cards, repeated rounded rectangles, rigid panel grids, uniform stock icons, childish clip art and decorative doodles that do not teach.

Handwritten does not mean messy or illegible. Use clear handwriting for headings and short annotations. Exact technical wording, numbers, formulas, code and complex diagrams may use clean editable typesetting while retaining the hand-drawn visual character.

## Page format
- Digital/master artwork: one separate **16:9 landscape PNG** per page.
- This is the requested slide aspect ratio for visual notes, not a final physical print-size decision.
- Keep important content away from edges and readable at normal screen size.
- Physical trim, print resolution, paper and binding will be tested after the pilot.

## Quality check
A page is ready only when:
- It teaches one concept and has one clear learning outcome.
- The concept is explained accurately and holistically.
- Prerequisites are taught earlier or briefly established.
- The visual does real explanatory work.
- The page looks unmistakably hand-drawn.
- The reading path is obvious and the page is not overcrowded.
- There is no unnecessary repetition.
- Labels, examples and technical relationships are correct and readable.

A beautiful image that teaches the wrong thing—or looks like a corporate slide—is not acceptable.

## Use of AI
AI may research, explain, draft, challenge and create candidate illustrations. It is not the source of truth. The author owns the knowledge architecture, concept scope, examples, final wording and approval. Review every generated image for accuracy and legibility. Use editable overlays where image-generated text is unreliable.

## Simple production loop
1. Choose the next concept from the knowledge architecture.
2. Check its prerequisites and confirm it has not already been taught.
3. Prepare one complete concept explanation and one page plan.
4. Approve the page plan.
5. Generate one 16:9 hand-drawn visual-note image.
6. Review content, concept focus, handwriting, visual teaching and legibility.
7. Accept or revise the image.
8. Move to the next concept only when the current one is sound.

For a multi-part concept, review the parts together for progression and repetition.

## Product direction
Working title: **The Visual Handbook of Data & AI**  
Brand: **From Data To Decisions**  
Audience: beginners through practitioners.  
Language: English.  
Direction: large-format, full-colour, landscape illustrated handbook. Final print specification remains open.

Meiosis Publications may inform the accessibility and visual energy of visual learning. All artwork, page compositions and layouts must be original.


## Where page images live

Store every accepted page image in `assets/pages/` at the repository root. Use one PNG per page and this filename pattern:

`{CONCEPT-ID}-{concept-slug}-v{NN}.png`

Example: `assets/pages/FND-04-data-v01.png`.

The knowledge architecture's contents entry links directly to the accepted image. Keep candidate images out of the reader-facing contents until approved. Never overwrite an accepted version; create the next version number and record the decision in the concept's existing topic file. Keep the exact generation prompt and review note inline in that topic file. Do not create a separate prompt or image-register document.

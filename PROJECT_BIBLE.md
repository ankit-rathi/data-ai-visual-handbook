# How to Make the Book

## Purpose
Create **The Visual Handbook of Data & AI**, under **From Data To Decisions**: a clear, beautiful journey from first principles to modern AI.

## The rule
**One worthwhile concept = one complete hand-drawn sketch note = one page.**

Each page should make the reader understand the idea, why it matters, how it works and where it is useful. Include an example and important limits where they help. Do not force every page into the same layout.

## Look and feel
- Original hand-drawn educator's notebook.
- Warm paper, pencil and fineliner strokes, hand lettering and restrained colour.
- Useful diagrams and illustrations; generous whitespace.
- Adult, approachable, technically accurate and easy to read.
- Not a corporate infographic, dashboard or PowerPoint slide.
- One 16:9 landscape image per page.

## Teaching rules
1. Follow the order in KNOWLEDGE_ARCHITECTURE.md.
2. Explain prerequisites before relying on them.
3. Give every concept one home.
4. Do not repeat lessons.
5. Use simple examples before technical complexity.
6. Be accurate about uncertainty, limitations and competing definitions.
7. Add a concept only when it genuinely improves the reader's understanding.

## Simple production method
1. Choose the next concept in the book map.
2. Write and review the explanation.
3. Sketch the page plan in words.
4. Check accuracy, completeness, clarity and repetition.
5. Finalise the image prompt.
6. Generate one image.
7. Inspect it once for correctness and readability.
8. Fix only meaningful defects; then move to the next concept.

Do all thinking and reviews in text. Do not spend image generations brainstorming or testing layouts. Use editable text or diagrams when exact wording matters.

## Ownership
AI can help research, explain, challenge and illustrate. The author decides what belongs in the book and approves the final pages.

## Format and file naming
The working digital format is one 16:9 landscape PNG per page.

A manually uploaded PNG in `assets/pages/` using the correct topic filename is, by definition, author-approved. Do not ask for a separate approval confirmation for that uploaded image. If an image is present there, update the topic status and related documentation to reflect approval. Keep drafts outside `assets/pages/`. Use this filename pattern:
`<topic-slug>-v01.png`

Use lowercase words separated by hyphens, for example `data-v01.png` and `information-v01.png`. Increase the version only when a revised image is approved. Keep drafts outside `assets/pages/`.

## Reader-facing concept pages

- Every concept with a visual note has a reader-facing Markdown page under `pages/`.
- Each page embeds its PNG using a relative image link; readers should open the Markdown page, not the raw asset.
- Every page has navigation links to the Table of Contents, previous concept and next concept. At the ends of the book, use the appropriate Part/TOC link instead of a missing page.
- `topics/` remains the authoring blueprint; `pages/` is the reading/navigation layer; `assets/pages/` contains approved image assets.
- The README is the Table of Contents and links to concept Markdown pages, not directly to PNG files.

Print size, paper and binding can be decided after the pilot.

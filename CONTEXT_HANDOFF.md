# Context handoff — read this first

This is a simple visual book project, not a complex publishing system.

## Goal
Create **The Visual Handbook of Data & AI**: original, hand-drawn visual notes in separate 16:9 landscape images. Concepts build from foundations to advanced Data and AI. Each page teaches one concept completely. Avoid repeating explanations elsewhere in the book.

## Five rules
1. One concept per page; one page by default.
2. Each page gives holistic understanding: meaning, need, mental model, mechanism, example, boundaries and connections as relevant.
3. Every prerequisite must already be taught or be clearly established before it is needed.
4. Each concept has one canonical home; later pages link back instead of repeating it.
5. The visual style is genuinely hand-drawn educator's notes, not corporate infographic or slide design.

## Read these files
- README.md — current status and next step.
- PROJECT_BIBLE.md — book and page rules.
- KNOWLEDGE_ARCHITECTURE.md — nine domains, concepts, IDs and dependencies.
- PILOT_PLAN.md — how we test the approach.
- pilot/FND-SP-01-data-vs-information.md — current pilot source of truth.

## Current pilot
- Page 01: Data (FND-04).
- Page 02: Information (FND-05).
- Context and Meaning (FND-09) is an essential foundation for Information; explain only what is needed.
- Metadata (FND-06) is a brief forward reference.
- The two concepts must be taught separately without repeating each other.
- The topic file preserves research, approved v0.4 page plans and prior review history.

## Current candidate and next task
A first Data visual candidate has been generated in the primary ChatGPT conversation. The topic file records its exact brief, dimensions, proposed asset path and initial review note. The image itself is not yet committed to the repository. If the author supplies the rendered candidate, review it against the blueprint; do not generate a replacement unless asked.

If the candidate is not supplied to you, use the page blueprint as the authority and wait for the author to provide the image. Do not assume an image file exists in GitHub.

## Task for the second ChatGPT account
If asked to generate/revise the candidate, work only on **FND-SP-01-P01 — Data**:
- One separate 16:9 landscape PNG.
- Hand-drawn, handwritten visual-note aesthetic: organic pen/pencil/marker lines, hand-lettered headings, explanatory doodles and diagrams, warm paper, restrained colours and whitespace.
- One dominant visual story; avoid card grids, corporate layouts and PowerPoint appearance.
- Teach Data holistically but do not turn Information or Metadata into additional lessons.
- Preserve approved concept content and exact examples. If exact text cannot be rendered, leave clean space for editable text.
- Return the PNG and exact prompt. The intended repository path for an accepted image is `assets/pages/FND-04-data-v01.png`.

Do not generate Page 02 yet or edit the manuscript. The author will submit the candidate for independent review.

## Working discipline
Keep everything inline in existing files. Do not create extra frameworks, agents, dashboards or branches. The author prefers direct commits to main; fetch the latest file before every edit. Never claim an image or repository change exists unless it was actually created or committed.

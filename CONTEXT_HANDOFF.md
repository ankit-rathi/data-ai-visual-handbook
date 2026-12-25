# Context handoff — read this first

This is a simple visual book project, not a complex publishing system.

## Goal
Create **The Visual Handbook of Data & AI**: original, hand-drawn visual notes in separate 16:9 landscape images. Concepts build from foundations to advanced Data and AI. Each page teaches one concept completely. Avoid repeating explanations elsewhere in the book.

## Five rules
1. One concept per page; one page by default.
2. Each page gives holistic understanding: meaning, need, mental model, mechanism, example, boundaries and connections as relevant.
3. Every prerequisite must already be taught or be clearly established before it is needed.
4. Each concept has one canonical home; later pages link back instead of repeating its explanation.
5. Text-first development: finish and approve all conceptual, editorial, storyboard and prompt reviews before image generation. One image attempt per page is the default.

## Read these files
- README.md — current status and next action.
- PROJECT_BIBLE.md — book and production rules.
- KNOWLEDGE_ARCHITECTURE.md — nine domains, concepts, IDs and dependencies.
- PILOT_PLAN.md — text-first pilot workflow.
- pilot/FND-SP-01-data-vs-information.md — current pilot source of truth.

## Current pilot
- Page 01: Data (FND-04).
- Page 02: Information (FND-05).
- Context and Meaning (FND-09) is an essential foundation for Information; introduce only what is needed.
- Metadata (FND-06) is a brief forward reference, not a lesson.
- The two concepts must be taught separately without repeating each other.
- The topic file preserves research, approved v0.4 page plans, textual reviews and image-generation history.

## Mandatory text-first method
Before generating any page:
1. Check scope, prerequisites and duplication.
2. Review the full teaching explanation for accuracy, completeness and beginner comprehension.
3. Review the page's role in the sequence with adjacent pages.
4. Write and critique a textual storyboard including the dominant visual, reading path, composition, exact labels and space allocation.
5. Review the exact prompt and technical details for ambiguity and rendering feasibility.
6. Obtain explicit author approval.
7. Generate one candidate only. Inspect it once against the specification; regenerate only for a material defect that cannot be fixed with editable overlays.

Do not use image generation to brainstorm, discover content or test alternative layouts. Textual QA cannot guarantee actual image legibility, so inspect the final rendering.

## Current candidate status
- A Page 01 Data candidate was generated in the primary account. It is not yet author-approved and its binary is not stored in the repository.
- Page 02 Information is being prepared under the text-first method as a one-generation interoperability test.
- The Page 01 candidate may inform the intended visual language, but do not claim it is an accepted reference image unless the author has approved it.
- No image is an accepted book asset until the author approves it.

## Task for another AI account
Read the repository files before continuing. Reuse the canonical concept IDs, definitions, examples, exact content and status. Do not rely on this handoff alone if the topic file contains more detail. If the author supplies a rendered candidate, review it against the approved textual blueprint rather than automatically generating another image.

For any authorised Information page generation:
- Work only on FND-SP-01-P02 / FND-05.
- Use one separate 16:9 landscape PNG.
- Retain the same illustrative transaction context and visual language as Page 01 where possible.
- Teach Information, not Data again.
- Establish Context and Meaning (FND-09) only as needed.
- Mention Metadata (FND-06) briefly as a forward link only.
- Distinguish interpretation from evidence and certainty.
- Do not invent customer history, fraud outcomes, thresholds or bank policy.
- Return the PNG and exact prompt. The intended path after author acceptance is assets/pages/FND-05-information-v01.png.

## Working discipline
Keep decisions and review history inline in existing files. Do not create extra frameworks, agents, dashboards or branches. Commit directly to main; fetch the latest file before every edit. Never claim an image or repository change exists unless it was actually created or committed.

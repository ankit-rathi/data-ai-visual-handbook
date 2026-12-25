# The Visual Handbook of Data & AI

**From Data To Decisions**  
*Understand the language. Visualise the concepts. Decode the technology.*

## The book in one sentence
A connected book of original, hand-drawn visual notes that teaches Data and AI from first principles, one complete concept per landscape page.

## Five rules
1. **One concept per page.** Each page gives a holistic understanding: what it is, why it matters, how it works, an example, its limits and its connections.
2. **No repetition.** Teach each concept fully in one canonical place. Later pages may use it, deepen it or link back—but do not reteach it.
3. **Build in learning order.** Every concept has prerequisites. Teach or briefly establish those foundations before relying on them.
4. **Hand-drawn visual notes.** Pages should look like an educator's illustrated notebook—not corporate infographics or PowerPoint slides.
5. **Keep it simple.** One knowledge map, one contents list, one topic file per active pilot topic, one image per page. Complete all reviews in text before generating an image.

## How the book is organised
Nine domains provide the broad map:
1. Foundations of Data and Information
2. Computing and Software Foundations
3. Data Engineering and Platforms
4. Data Architecture, Governance and Management
5. Analytics, Statistics and Decision Science
6. Machine Learning
7. Generative AI and Foundation Models
8. Agentic Systems and AI Applications
9. Trust, Risk and Responsible Use

The full concept inventory, IDs and prerequisite relationships live in KNOWLEDGE_ARCHITECTURE.md. The table of contents is created from that map: Domain → Concept → optional Part I / Part II. A concept appears once.

## What makes one page complete?
Select the teaching elements that matter:
- What is it?
- Why do we need it?
- How does it work?
- What is a simple, concrete example?
- What is it often confused with?
- What are its limits or trade-offs?
- What does it depend on, and what does it enable?

These are teaching ingredients, not seven mandatory boxes. Choose the clearest visual story. One page is the default; use Part I / Part II only when the concept genuinely needs more room.

## Repository guide
| File | Purpose |
|---|---|
| README.md | Current status and next action |
| PROJECT_BIBLE.md | What the book should look and feel like |
| KNOWLEDGE_ARCHITECTURE.md | What to teach and what depends on what |
| PILOT_PLAN.md | How we prove the approach works |
| templates/TOPIC_TEMPLATE.md | How to plan one concept and its page |
| pilot/FND-SP-01-data-vs-information.md | Pilot content, history and status |
| CONTEXT_HANDOFF.md | Instructions for another AI collaborator |

Keep decisions and page versions inline. Do not create extra process documents, separate page briefs or empty topic files.

## The pilot — first proof
- Page 01: Data (FND-04).
- Page 02: Information (FND-05).
- Context and Meaning (FND-09) is explained only as needed to understand Information.
- Metadata (FND-06) is a brief forward link, not a lesson in this pilot.

Each page teaches its own concept completely, without repeating the other page. The transaction example may connect the pages, but it must not take over the lesson.

## Format and visual direction
- Digital/master artwork: one separate **16:9 landscape PNG per page**, suitable for slide-aspect viewing.
- 16:9 is not a final print-trim decision. Physical size and binding can be tested after the visual method works.
- Original, adult-oriented, hand-drawn sketch notes: organic pencil/fineliner/marker lines, explanatory illustrations, hand-lettered headings, warm paper, restrained colour and generous whitespace.
- Exact technical labels, numbers, formulas and diagrams must be accurate and legible. Use editable text overlays if image generation cannot render them reliably.

## Text-first production

Complete concept, dependency, teaching, cross-page, storyboard and prompt reviews in text before image generation. One image attempt per page is the default; do not generate variants for brainstorming. Inspect the actual candidate once for fidelity, legibility and visual quality. Use editable overlays where exact text or diagrams need correction.

## Page image storage and visual contents

Accepted page images live in `assets/pages/`, one PNG per page, named `{CONCEPT-ID}-{concept-slug}-v{NN}.png` (for example `FND-04-data-v01.png`). The knowledge architecture contents links each concept title directly to its accepted image. Candidate images are not listed as finished pages until accepted. Keep prompt, version and review history in the existing topic file.

**First image candidate:** FND-04 Data has been generated in this conversation. It is not yet committed to the repository; its planned repository path is `assets/pages/FND-04-data-v01.png`. The first visual review is still pending.

## Current status and next action
The nine-domain knowledge architecture and existing concept/dependency inventory are retained. The prerequisite graph was previously checked for cycles; a complete coverage/dependency audit remains part of book-wide architecture review.

The Data and Information page blueprints (v0.4) are approved. The Data candidate remains unapproved and its binary is not stored in the repository. The Information candidate is being generated as a one-attempt test of the text-first method; it is also not accepted until author review.

**Next:** review both candidates as one teaching experience. Accept them, request targeted corrections, or defer image production. Do not generate variants merely to explore alternatives.

## Author
Ankit Rathi · From Data To Decisions

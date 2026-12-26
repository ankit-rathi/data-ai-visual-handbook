# The Visual Handbook of Data & AI

**From Data To Decisions**

A first-principles visual journey from data to modern AI.

## Read the book

The [learning architecture](KNOWLEDGE_ARCHITECTURE.md) is the **single complete Table of Contents and learning map**. It defines all nine parts, the 132 candidate concepts, their intended order and their boundaries. Use it for the full reading sequence; this README is project orientation, not a second or partial contents list.

Reader-facing concept pages live in `pages/`. Each page embeds its approved visual note from `assets/` and links to the Table of Contents, previous concept and next concept. Topic blueprints in `topics/` are the source of truth for teaching content.

## How a topic becomes a book page

Work in this order. **Do the thinking and review in text before generating an image.**

1. **Choose the concept.** Select the next topic from [the learning architecture](KNOWLEDGE_ARCHITECTURE.md). Confirm its place, prerequisites and purpose.
2. **Draft the topic blueprint.** Use [the topic blueprint template](templates/TOPIC_TEMPLATE.md) to define the central idea, beginner explanation, example, limits and what belongs elsewhere.
3. **Check the whole learning journey.** Compare the draft with the architecture and relevant existing, previous and next blueprints. Identify missing coverage, overlap, repeated examples and concepts being taught too early. Refine the architecture only when a genuine gap or boundary problem is found.
4. **Simplify and approve the teaching.** Keep one clear teaching responsibility for the page. Remove material that does not help explain it; move useful nuance to the reader page. Check that a beginner can understand the idea without making it inaccurate. The author approves the text.
5. **Approve the visual brief.** Decide what the image must communicate, its main visual and reading path, essential wording and what to leave out. Check it beside adjacent topics. Do not generate exploratory images to solve a writing problem.
6. **Generate and inspect.** Use the [visual-note prompt](templates/VISUAL_NOTE_PROMPT.md) with the approved blueprint and brief. Generate one candidate. Inspect full resolution, normal page size and thumbnail; check accuracy, spelling, legibility, balance and coherence with neighbouring pages. Revise only meaningful issues.
7. **Publish and connect.** After author approval, upload the correctly versioned PNG to `assets/`, update the blueprint status, create or update its reader page in `pages/`, add navigation and update this README when needed. Preserve earlier approved versions.

**The quality test:** Does every element earn its place by making the concept clearer? Keep the simplest explanation that remains accurate and complete for the page's purpose. Complexity is not a virtue; neither is oversimplification.

## Visual production standards

The [Project Bible](PROJECT_BIBLE.md) defines the shared teaching and visual standards. The [Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md) turns an approved blueprint into an image-generation instruction. The [Visual Note Audit and Revision Plan](pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md) records the first-eight audit and revision decisions.

## Project guide

- [Project rules and shared visual standards](PROJECT_BIBLE.md)
- [Topic architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Pilot plan](PILOT_PLAN.md)
- [Topic blueprint template](templates/TOPIC_TEMPLATE.md)
- [Aligned visual-note prompt](templates/VISUAL_NOTE_PROMPT.md)
- [AI handoff](CONTEXT_HANDOFF.md)

## Current status

- FND-01 to FND-08: approved original visual notes are preserved. Text briefs for FND-01 v03, FND-03 v02, FND-07 v02 and FND-08 v02 are approved for image generation.
- FND-09 to FND-12: topic blueprints and reader pages exist; visual notes await text/visual-plan approval and generation.
- FND-13 to FND-17: topic blueprints and reader pages exist; visual notes await author review and generation. Resolve the Part 2 visual header convention before generating these images.
- FND-18 onward: remaining concepts are listed in the learning architecture; create blueprints and reader pages in sequence after checking prerequisites, depth, boundaries and adjacent topics.
- FND-111 and FND-112: initial text blueprints have been drafted for author review; visual briefs and image generation are not yet approved. Confirm the Part 7 and Part 8 visual header conventions before visual production.

## Repository layout

```text
topics/       Teaching blueprints
pages/        Reader-facing concept pages
assets/       Approved visual-note images
pilot/        Pilot decisions and review history
templates/    Reusable authoring templates
```

Keep the root focused on the book map and essential project guidance. Commit directly to `main`.

# Handoff for Another AI Account

This repository is the source of truth for **The Visual Handbook of Data & AI**.

## Read first
1. README.md
2. KNOWLEDGE_ARCHITECTURE.md
3. PROJECT_BIBLE.md
4. The relevant topic blueprint under `topics/` or `pilot/`
5. templates/VISUAL_NOTE_PROMPT.md

## Production rules
- Follow the concept order in KNOWLEDGE_ARCHITECTURE.md.
- One worthwhile concept per sketch-note page; the topic blueprint is the source of truth.
- Use the shared visual identity in PROJECT_BIBLE.md. Every visual note must show the exact series/part label and full exact topic title as its prominent heading. For Part 1, use `FOUNDATIONS • FND-XX`; for Part 2, use the part label approved in the project standards. Do not invent a new label independently.
- Keep paper, palette, line quality, lettering, title/ID hierarchy, annotation style and takeaway treatment consistent. Vary composition to suit the concept.
- Aim for balanced density: one dominant visual, only the supporting annotations needed, one takeaway. Avoid both unfinished empty space and crowded pages; never add filler or shrink text to fit.
- Review the previous and next topic blueprints for continuity, overlap and repetition.
- Use the reusable prompt in templates/VISUAL_NOTE_PROMPT.md. Do not invent missing blueprint content.
- A correctly named PNG manually uploaded to `assets/` is author-approved; no separate approval message is required.
- Every uploaded visual note must be displayed through a reader-facing Markdown page under `pages/`, with links to the Table of Contents, previous concept and next concept.
- README.md is the Table of Contents; it links to concept Markdown pages, never directly to raw PNGs.
- Keep `topics/`, `pages/` and `assets/` as sibling folders at repository root.
- Keep updates simple and commit directly to `main`. Fetch the latest file before editing and verify after editing.

## Visual production lessons and current revision plan

Read `pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md` before producing or revising images. The core lesson is that the visual note establishes the central mental model; the companion reader page carries fuller nuance and supporting examples. Keep one dominant visual, a clear reading path, only necessary annotations and one takeaway. Use the word-count range as guidance, never a quota. Inspect every candidate at full resolution, normal page size and thumbnail, and compare adjacent concepts.

Current first-eight decisions: retain FND-02 v01 and FND-04 v01; prefer FND-01 v02, FND-05 v02 and FND-06 v02; simplify FND-03; regenerate FND-07 and FND-08. Existing uploaded images remain author-approved. Do not delete or overwrite them; add a newly approved revision with the next version number.

Part 2 header convention remains unresolved. Do not invent a label for FND-13 onward; resolve it in `PROJECT_BIBLE.md` before generating Part 2 images.

## Current reader pages and topic blueprints — FND-01 to FND-17
Reader-facing pages exist for FND-01 to FND-17. FND-01 to FND-08 have approved PNGs in `assets/`. FND-09 to FND-12 have blueprints and reader pages; visual notes await upload. FND-13 to FND-17 now have blueprints and reader pages; visual notes await author review and later generation.

Review adjacent concepts as a connected teaching sequence. Each concept should have one clear home; avoid repeating earlier lessons or teaching later concepts prematurely.

## Following concept
The next concept is **FND-18 — Algorithms**. Its position in the learning architecture is established; create its topic blueprint and reader page only after checking the surrounding concepts and project standards.

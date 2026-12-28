# Working Context Handoff

**Project:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi  
**Last reconciled:** 28 December 2026

This file is a concise operating handoff, not a second learning map or status dashboard. Use the [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) for the authoritative current editorial state and next actions.

## Read only what the task needs

1. [README.md](README.md) — repository orientation and entry points.
2. [KNOWLEDGE_ARCHITECTURE.md](KNOWLEDGE_ARCHITECTURE.md) — the sole canonical Table of Contents and learning sequence.
3. [PROJECT_BIBLE.md](PROJECT_BIBLE.md) — enduring teaching principles and visual identity.
4. [BOOK_DEVELOPMENT_ROADMAP.md](BOOK_DEVELOPMENT_ROADMAP.md) — current editorial progress, passes and audit cadence.
5. [VISUAL_PRODUCTION_PLAN.md](VISUAL_PRODUCTION_PLAN.md) — read when evaluating or creating visual-note images.
6. The relevant topic blueprint, neighbouring concepts and reader page.
7. The relevant template or [Book Page Production System](BOOK_PAGE_PRODUCTION_SYSTEM.md) only when creating a publication page other than a concept page.

## Source-of-truth boundaries

- `KNOWLEDGE_ARCHITECTURE.md` owns the complete concept sequence, IDs, Part labels/titles and learning boundaries.
- `topics/` owns each concept's teaching responsibility, examples, prerequisites, boundaries, visual brief and editorial status.
- `PROJECT_BIBLE.md` owns enduring teaching and shared visual-identity principles.
- `BOOK_DEVELOPMENT_ROADMAP.md` owns current editorial status, next passes and recurring vision audits.
- `VISUAL_PRODUCTION_PLAN.md` owns image-generation modes, evaluation and book-wide visual-production gates.
- `pages/` owns reader-facing concept pages; `assets/` owns author-approved images.
- `parts/README.md` tracks Part overviews and recaps; `book-pages/README.md` tracks non-concept publication-page inventory.
- `pilot/` preserves historical evidence and decisions. Consult a record when relevant; do not use old records as current instructions when a later canonical document supersedes them.

## Non-negotiable working rules

- Preserve the first-principles learning journey and all necessary conceptual bridges. Simplicity is not permission to oversimplify.
- One worthwhile concept has one clear teaching responsibility. Check prerequisites, neighbouring topics, boundaries and hand-offs before adding, splitting, merging or reordering concepts.
- The visual note establishes the central mental model; its companion reader page adds necessary explanation, examples, qualifications and limits without redundant reteaching.
- Do not impose fixed word counts, image density, annotation counts or layouts. Let the concept determine the space it needs.
- The approved topic blueprint is the authority for teaching scope and visual intent. Resolve meaning-changing ambiguity in text before image generation.
- Do not claim author approval without explicit approval. Drafts remain drafts.
- A correctly named PNG manually uploaded to `assets/` is author-approved. Preserve every approved image and earlier version; never overwrite or regenerate an approved asset merely to fill a sample.
- Do not publish a concept reader page until its approved image is present. Keep placeholders clearly marked as unpublished.
- Topic-level approval and evaluation pilots do not release book-wide visual production.
- Use the exact confirmed series label from the Project Bible. Part 9's label must not be invented.
- Commit directly to `main`. Fetch the current file and branch head before editing; verify the final commit and the affected links afterwards.

## Current handoff snapshot

The following is a dated snapshot. For any later changes, the Roadmap and current files take precedence.

- **Architecture:** 132 candidate concepts across nine Parts.
- **Topic blueprints:** 112 exist for FND-01–112. FND-113–132 remain to be authored.
- **Editorial approval:** Passes 1–11 are author-approved. Pass 12 has FND-103–110 drafts awaiting author review and integrates the previously approved FND-111 without changing its status.
- **Part pages:** Parts 1–6 overview/recap pairs are author-approved. Part 7 overview/recap are drafts awaiting review; Parts 8–9 remain to be completed.
- **Reader pages:** 23 Markdown files exist: 14 published pages and nine editorial placeholders (FND-09–17).
- **Visual production:** Book-wide production release remains pending. FND-54 v02 and FND-64 v02 are required corrections; FND-44 v02 is optional. Preserve the uploaded v01 images.

## Next editorial checkpoint

Review Pass 12 (FND-103–110) together with the Part 7 overview and recap. FND-111 is already approved and must remain so. VCA-04 across Parts 1–7 is complete. Once Pass 12 is accepted, proceed to Pass 13 (FND-112–122), preserving the previously approved FND-112 blueprint. The [Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) contains the detailed acceptance and sequencing requirements.

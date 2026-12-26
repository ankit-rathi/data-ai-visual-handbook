# Handoff for Another AI Account

This repository is the source of truth for **The Visual Handbook of Data & AI**.

## Read first
1. README.md
2. KNOWLEDGE_ARCHITECTURE.md
3. PROJECT_BIBLE.md
4. The relevant topic blueprint under `topics/` or `pilot/`
5. templates/VISUAL_NOTE_PROMPT.md

## Rules
- Follow the concept order in KNOWLEDGE_ARCHITECTURE.md.
- One worthwhile concept per sketch-note page.
- Treat the topic blueprint as the source of truth for that page.
- If a topic blueprint is missing, do not invent teaching content; ask for one.
- Review content and visual plan in text before image generation.
- A correctly named PNG manually uploaded to `assets/pages/` is author-approved; no separate approval message is required.
- Every uploaded visual note must be displayed through a reader-facing Markdown page under `pages/`, with links to the Table of Contents, previous concept and next concept.
- `README.md` is the Table of Contents; it links to concept Markdown pages, never directly to raw PNGs.
- Do not repeat concepts or introduce later concepts prematurely.
- Keep updates simple and commit directly to main.
- Fetch the latest file before editing and verify after editing.

## Current reader pages and topic blueprints — FND-01 to FND-13

Reader-facing pages have been created for FND-01 to FND-13. FND-01 to FND-08 embed author-approved PNGs. FND-09 to FND-12 are navigation pages with visual notes pending upload; their authoring blueprints are available for review. FND-13 is a navigation placeholder because its blueprint has not yet been created.

| Concept | File |
|---|---|
| FND-09 — Representation, Formats and Encoding | `topics/FND-09-representation-formats-and-encoding.md` |
| FND-10 — Structured, Semi-Structured and Unstructured Data | `topics/FND-10-structured-semi-structured-and-unstructured-data.md` |
| FND-11 — Metadata | `topics/FND-11-metadata.md` |
| FND-12 — Schemas, Semantics and Vocabularies | `topics/FND-12-schemas-semantics-and-vocabularies.md` |

Review the four pages as a connected teaching sequence. Check that each concept has one clear home, that the examples build coherently, and that later concepts are not taught prematurely. In particular:
- FND-09 distinguishes the content/value from its representation, format and encoding conventions.
- FND-10 distinguishes data by the degree and form of its predefined organisation.
- FND-11 introduces descriptive information about a data resource.
- FND-12 distinguishes expected structure (schema), meaning (semantics) and shared terms (vocabulary).

The FND-09 to FND-12 blueprints remain subject to author review. Do not generate images until the author approves the text and visual plan. If the author manually uploads a correctly named PNG, treat that upload as approval and update the reader page and status.

Only author-approved final PNGs belong in `assets/pages/`. Keep drafts elsewhere. A manual upload using the blueprint's exact filename is author approval. Keep `topics/` as authoring blueprints and `pages/` as reader-facing pages.

## Following concept

After FND-12, the next concept is **FND-13 — Bits, Bytes and Binary**. Its navigation page exists at `pages/bits-bytes-and-binary.md`; its topic blueprint has not yet been created.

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
- Generate one image only after explicit author approval of the blueprint and visual plan.
- Do not repeat concepts or introduce later concepts prematurely.
- Keep updates simple and commit directly to main.
- Fetch the latest file before editing and verify after editing.

## Current topic blueprints — FND-09 to FND-12

Four new topic blueprints have been committed to `main` and are ready for author review:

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

Do not generate images yet. Each page is marked as ready for author review, not author-approved. First present any recommended textual revisions and a concise visual composition for each page. Generate a page only after the author explicitly approves that page's content and visual plan.

Only author-approved final PNGs belong in `assets/pages/`. Keep drafts elsewhere. Planned filenames are specified in each blueprint.

## Following concept

After this sequence, the next concept is **FND-13 — Bits, Bytes and Binary**. Its topic blueprint has not yet been created.

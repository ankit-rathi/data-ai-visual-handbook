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
- Use the shared visual identity in PROJECT_BIBLE.md. Every page must show the exact header `FOUNDATIONS • FND-XX` and the full exact topic title as its prominent heading.
- Keep paper, palette, line quality, lettering, title/ID hierarchy, annotation style and takeaway treatment consistent. Vary composition to suit the concept.
- Aim for balanced density: one dominant visual, only the supporting annotations needed, one takeaway. Avoid both unfinished empty space and crowded pages; never add filler or shrink text to fit.
- Review the previous and next topic blueprints for continuity, overlap and repetition.
- Use the reusable prompt in templates/VISUAL_NOTE_PROMPT.md. Do not invent missing blueprint content.
- A correctly named PNG manually uploaded to `assets/` is author-approved; no separate approval message is required.
- Every uploaded visual note must be displayed through a reader-facing Markdown page under `pages/`, with links to the Table of Contents, previous concept and next concept.
- README.md is the Table of Contents; it links to concept Markdown pages, never directly to raw PNGs.
- Keep `topics/`, `pages/` and `assets/` as sibling folders at repository root.
- Keep updates simple and commit directly to `main`. Fetch the latest file before editing and verify after editing.

## Current reader pages and topic blueprints — FND-01 to FND-13
Reader-facing pages exist for FND-01 to FND-13. FND-01 to FND-08 have approved PNGs in `assets/`. FND-09 to FND-12 have blueprints and reader pages; visual notes await upload. FND-13 is a navigation placeholder; its topic blueprint has not yet been created.

| Concept | Blueprint |
|---|---|
| FND-01 — Reality, Events and Observations | `topics/FND-01-reality-events-and-observations.md` |
| FND-02 — Observation and Measurement | `topics/FND-02-observation-and-measurement.md` |
| FND-03 — Entities, Attributes and Relationships | `topics/FND-03-entities-attributes-and-relationships.md` |
| FND-04 — Data | `topics/FND-04-data.md` |
| FND-05 — Information | `topics/FND-05-information.md` |
| FND-06 — Context and Meaning | `topics/FND-06-context-and-meaning.md` |
| FND-07 — Knowledge | `topics/FND-07-knowledge.md` |
| FND-08 — Data Types, Values and Units | `topics/FND-08-data-types-values-and-units.md` |
| FND-09 — Representation, Formats and Encoding | `topics/FND-09-representation-formats-and-encoding.md` |
| FND-10 — Structured, Semi-Structured and Unstructured Data | `topics/FND-10-structured-semi-structured-and-unstructured-data.md` |
| FND-11 — Metadata | `topics/FND-11-metadata.md` |
| FND-12 — Schemas, Semantics and Vocabularies | `topics/FND-12-schemas-semantics-and-vocabularies.md` |

Review adjacent concepts as a connected teaching sequence. Each concept should have one clear home; avoid repeating earlier lessons or teaching later concepts prematurely.

## Following concept
After FND-12, the next concept is **FND-13 — Bits, Bytes and Binary**. Its navigation page exists at `pages/bits-bytes-and-binary.md`; its topic blueprint has not yet been created.

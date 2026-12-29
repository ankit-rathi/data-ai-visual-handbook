# Book-wide concept identifier migration — Stage 1

**Decision:** Adopt `DNAI-NNN` as the permanent, book-wide concept identifier.  
**Status:** Governing standards updated; repository migration remains in progress.  
**Branch:** `main`

## Governing convention

- Permanent concept identifier: `DNAI-001` through `DNAI-132`, following the canonical learning-architecture position.
- Exactly three digits, including leading zeroes.
- The identifier is book-wide and independent of Part.
- Part/series labels (for example, `FOUNDATIONS`, `WORKING WITH DATA`, `GENERATIVE AI`) remain separate.
- Moving a concept between Parts does not change its ID.
- Do not use `FND` as a book-wide identifier prefix.
- Asset filenames remain descriptive and versioned; they do not need concept IDs.

## Completed in Stage 1

The following governing documents and templates now state or use the DNAI convention:
- `KNOWLEDGE_ARCHITECTURE.md`
- `PROJECT_BIBLE.md`
- `README.md`
- `VISUAL_PRODUCTION_PLAN.md`
- `BOOK_DEVELOPMENT_ROADMAP.md`
- `CONTEXT_HANDOFF.md`
- `PILOT_PLAN.md`
- `assets/README.md`
- `templates/TOPIC_TEMPLATE.md`
- `templates/VISUAL_NOTE_PROMPT.md`
- `BOOK_PAGE_PRODUCTION_SYSTEM.md`
- `templates/BOOK_PAGE_TEMPLATE.md`
- `parts/README.md`

Explicit old concept-ID references in these files were converted to the corresponding three-digit DNAI form. The canonical concept order and teaching content were not intentionally changed.

## Deferred work

1. Rename all 112 existing topic blueprint files to `topics/DNAI-NNN-[slug].md`.
2. Update the in-file IDs and cross-references in all topic blueprints, including prerequisites, previous/next concepts and related-topic references.
3. Update concept IDs and cross-references in all reader pages and any page front matter.
4. Update historical pilot/audit records and remaining Markdown files not included in Stage 1. Historical references should be converted consistently while preserving historical narrative.
5. Update the visible series label and concept ID inside the 26 existing image assets. Image binaries are intentionally untouched in this stage, per author instruction.
6. Run a complete repository-wide search for stale `FND-` identifiers and old topic paths.
7. Verify every internal Markdown link, image reference, navigation edge, page status and asset-to-concept mapping after file renames.
8. Reconcile any older handover or report that still describes the former identifier convention.

## Migration safety rules

- Do not renumber concepts based on Part membership; use the canonical learning-architecture position.
- Do not alter teaching content, examples, visual composition, approval status or asset version history as part of an ID-only change.
- Do not rename image files in this stage.
- Preserve the two known FND-18/FND-112 swapped-content image files and their integrity exception; identifier migration must not conceal or repair that separate asset issue.
- Do not claim the migration is complete until the stale-ID scan and link/image validation pass.

## Status

**Stage 1: governing convention documented and applied to the governing documents.**  
**Full repository migration: in progress.**  
**Topic files, reader pages, historical records and embedded artwork labels: deferred.**

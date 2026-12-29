# Pass 4B — Editorial-placeholder and navigation audit

**Date:** 27 December 2026  
**Status:** Complete  
**Scope:** The nine DNAI-009–17 placeholder pages, their publication metadata, reader-facing wording, navigation positions and README index.

## 1. Placeholder inventory

The nine files DNAI-009–17 are intentional editorial placeholders. Each was checked for:
- `page_status: editorial-placeholder`.
- `visual_status: pending`.
- No image field or embedded image.
- A clear statement that the file is not a published reader page.
- Navigation to adjacent concept positions.
- No visible link into the internal `topics/` authoring directory.

All nine meet these conditions after the changes made in Pass 4A.

## 2. Placeholder responsibilities

The placeholders reserve positions in the reading/navigation layer while the teaching and visual-production work continues. They do not substitute for approved teaching or artwork.

The files remain:
- DNAI-009 — Representation, Formats and Encoding
- DNAI-010 — Structured, Semi-Structured and Unstructured Data
- DNAI-011 — Metadata
- DNAI-012 — Schemas, Semantics and Vocabularies
- DNAI-013 — Bits, Bytes and Binary
- DNAI-014 — Computer Hardware
- DNAI-015 — Memory and Storage
- DNAI-016 — Operating Systems and Processes
- DNAI-017 — Programming Languages

The visible links to their topic blueprints have been removed. Blueprint references remain in front matter as repository metadata only.

## 3. Navigation decisions

- The placeholder sequence DNAI-009–17 remains connected in canonical order.
- DNAI-009 links back to the published DNAI-008 page; DNAI-017 links forward to the published DNAI-018 page.
- Published DNAI-008 and DNAI-018 do not send readers into unpublished placeholders; they now return to the canonical learning architecture for the adjacent unpublished concept.
- Published pages link directly to adjacent published reader pages when available. Otherwise they link to the canonical learning architecture.

This keeps the published reading experience distinct from the editorial work-in-progress while retaining the planned concept positions.

## 4. README consistency

The README continues to distinguish:
- **13 published reader pages** with approved visuals and companion explanations.
- **9 editorial placeholders** that are not presented as finished book pages.

The 22 files under `pages/` therefore remain correctly classified as 13 published pages plus 9 placeholders. No additional reader pages were created.

## 5. Files changed

- `pages/009_representation-formats-and-encoding.md`
- `pages/010_structured-semi-structured-and-unstructured-data.md`
- `pages/011_metadata.md`
- `pages/012_schemas-semantics-and-vocabularies.md`
- `pages/013_bits-bytes-and-binary.md`
- `pages/014_computer-hardware.md`
- `pages/015_memory-and-storage.md`
- `pages/016_operating-systems-and-processes.md`
- `pages/017_programming-languages.md`
- `pilot/PASS_4B_PLACEHOLDER_AND_NAVIGATION_AUDIT.md` (this record)

## 6. Pass outcome

**Pass 4B is complete.** All nine placeholders are clearly marked as unpublished, contain no image, do not expose internal topic blueprints through visible links, and retain their intended navigation positions. The published/placeholder distinction in the README remains accurate.

Together with Pass 4A, **Pass 4 — Reader experience audit is complete** for the current 22 page files. This does not create or author any missing reader pages; future pages should be created only after their approved visual notes are uploaded.

**Next:** Pass 5 — visual production system audit, including the Project Bible, reusable prompt, topic template, asset/version rules and representative-pilot gates.

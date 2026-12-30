# Asset Identity and Reader Navigation Migration 01

**Date:** 30 December 2026  
**Repository:** `ankit-rathi/data-ai-visual-handbook`  
**Branch:** `main`  
**Scope:** Align active asset naming, preserve legacy artwork, and standardise reader-page navigation without pre-empting future image uploads.

## 1. Decisions applied

- Concept artwork identity is brand-only: exact `FROM DATA TO DECISIONS` brand plus exact concept title.
- Artwork must not display DNAI identifiers, Part/series labels, sequence numbers, page numbers or repository/navigation metadata.
- Active image filenames use `<topic-slug>-vNN.png`, with lowercase hyphen-separated topic slugs and zero-padded version numbers.
- Permanent DNAI identifiers remain internal repository keys in frontmatter, topic blueprints and the canonical learning architecture.
- Reader-page filenames retain their existing numeric prefixes as stable sequence locators. No broad page-path migration was included.

## 2. Legacy asset handling

Four PNGs in the active asset directory had filenames prefixed with DNAI identifiers. None was selected by a current reader page. They were moved to `assets/archive/legacy-prefixed/` by reusing their original Git blob SHAs; the binary content was not recreated, edited or deleted.

The archived files and original blob SHAs are recorded in `assets/archive/README.md`. They are historical assets, not current production candidates and not valid next-version assets without visual inspection and an explicit decision.

All currently selected reader-page images remain at their existing unprefixed paths. No reader page was pointed to a future or missing image. The next brand-only image uploads should use the next version after the latest retained version, then be integrated atomically across the topic blueprint, asset register, reader-page frontmatter and image embed.

## 3. Reader-page changes

All 23 existing reader-page files were updated:

- 19 published pages now have consistent footer navigation: previous available published reader page, canonical Table of Contents, next available published reader page.
- The navigation intentionally skips concepts without a published reader page. The full 132-concept sequence remains in `KNOWLEDGE_ARCHITECTURE.md`.
- Two editorial placeholders and two blocked pages retain their original publication and visual statuses; they link to the Table of Contents without implying that an unpublished or blocked page is available for normal reading.
- Reader-facing H1 headings no longer display DNAI prefixes. Internal `topic_id` frontmatter values remain unchanged.
- Part-specific footer navigation was removed from concept reader pages to keep navigation consistent across the complete reading experience.

No teaching prose, image binary, page status, blueprint path or selected image path was intentionally changed.

## 4. Files changed

- `README.md` — clean reader-page index labels, navigation explanation and brand-only asset policy.
- `assets/README.md` — clarified current naming and visual identity rules, replacement integration workflow and archive boundary.
- `assets/archive/README.md` — documented the four preserved legacy files and their original blob SHAs.
- `pages/*.md` — all 23 existing reader pages standardised.
- `CONTEXT_HANDOFF.md` — recorded the current state and continuation instructions.
- This report.

## 5. Validation and preservation boundary

Validation after the commit must confirm:

1. All 23 reader-page files remain present.
2. Status counts remain 19 published, 2 editorial placeholders and 2 blocked.
3. Every published reader page links to the correct previous/next published reader page, with the Table of Contents link present.
4. Placeholder and blocked pages do not expose a false publication route.
5. All image paths in page frontmatter and Markdown embeds still resolve to existing active assets.
6. The four archived PNG paths resolve and their Git blob SHAs match the originals.
7. No image binaries were changed or deleted.
8. Internal `topic_id` values and canonical concept sequence remain unchanged.

This pass does not claim that the legacy text embedded inside existing PNGs has been visually revised. That work is completed only when the author uploads and approves the brand-only replacement images.

## 6. Next integration step

When replacement images are uploaded, run a focused **Brand-Only Artwork Replacement and Reader Integration** pass. For each uploaded image: verify the concept and visual content; confirm its filename and next version; update the topic blueprint; update the selected-artwork table and binary register; update the reader page's frontmatter `image` value and Markdown embed together; then validate all local paths and neighbouring page navigation. Do not promote an upload that has not been visually reviewed.


## 7. Author correction — approved DNAI-001–004 artwork restored

**Correction date:** 30 December 2026  
**Status:** Completed in the follow-up approved-artwork restoration commit.

The original migration made an incorrect approval classification. The author clarified that the four PNGs listed in `assets/archive/README.md` were the latest approved images, not obsolete or unselected legacy artwork. Their prefixed upload filenames were non-conforming, but that did not make the images themselves legacy or unapproved.

The four original Git blobs have been restored to the active asset collection without changing their binary contents. Because canonical unprefixed filenames at v01 already existed (and DNAI-001 already had v01–v03), the restored files use the next available version numbers:

- DNAI-001: `reality-events-and-observations-v04.png`
- DNAI-002: `observation-and-measurement-v02.png`
- DNAI-003: `entities-attributes-and-relationships-v03.png`
- DNAI-004: `data-v02.png`

The earlier unprefixed versions remain in `assets/` as retained history. The topic blueprints, selected-artwork index and binary register, published reader-page frontmatter and Markdown embeds, handoff and this report have been reconciled. The four former `legacy-prefixed/` paths are removed. The archive README now records provenance and the original blob SHAs rather than treating these files as archived artwork.

Validation for this correction must verify each restored asset path and exact original blob SHA; matching frontmatter and Markdown image paths on all four reader pages; selected-image references in the topic blueprints and asset register; removal of stale archive-path claims; and preservation of the earlier approved image versions.

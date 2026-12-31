# Book Page Register

This is the inventory and status index for non-concept publication pages and book-wide designed surfaces. It complements, and does not replace, the canonical concept sequence in [KNOWLEDGE_ARCHITECTURE.md](../KNOWLEDGE_ARCHITECTURE.md).

Governing standard: [Book-Wide Page Production System](../BOOK_PAGE_PRODUCTION_SYSTEM.md). Use [the page blueprint template](../templates/BOOK_PAGE_TEMPLATE.md) for each item. Concept pages and Part pages remain in their existing directories; link them here as inventory coverage is completed.

## Status vocabulary

- **Planned:** purpose and inclusion are not yet fully briefed.
- **Content draft:** content blueprint/copy is in progress.
- **Editorially approved:** author accepted the content.
- **Brief approved:** visual/layout brief and identity treatment accepted.
- **Production-ready:** all applicable inputs and dependencies pass the relevant gate.
- **Design candidate:** a draft design exists; not approved.
- **Proofing:** design is being checked in intended output context.
- **Author-approved:** final page treatment accepted.
- **Published:** integrated into final publication files.
- **Omitted:** deliberately excluded, with rationale recorded.

## Front matter and publication identity

| ID | Page / element | Current status | Notes |
|---|---|---|---|
| BM-COVER-01 | Front cover | Planned | Cover concept may be explored early; final copy and technical production depend on format/publisher. |
| BM-COVER-02 | Spine | Planned | Applicability and dimensions depend on final binding/page thickness. |
| BM-COVER-03 | Back cover | Planned | Final copy, barcode/ISBN area and publisher details require verified inputs. |
| BM-FRONT-01 | Half-title | Planned | Optional; decide against final format. |
| BM-FRONT-02 | Title page | Planned | Exact title, author and imprint to be confirmed. |
| BM-FRONT-03 | Copyright/publication information | Planned | Legal text, ISBN, edition and publisher details must be verified, never invented. |
| BM-FRONT-04 | Dedication / epigraph | Planned | Optional; author decision/content required. |
| BM-FRONT-05 | Preface | Planned | Author voice; scope, motivation, audience and limits. |
| BM-FRONT-06 | How to use this book | Content draft | Pass 06 orientation copy drafted; Pass 07 visual/layout guidance prepared. Placement and any diagram remain subject to the Pass 08 recommendation and author review. |
| BM-FRONT-07 | Book overview / learning journey | Planned | Whole-book orientation aligned to final architecture. |
| BM-FRONT-08 | Publication table of contents | Planned | Finalise from complete approved page inventory and pagination. |
| BM-FRONT-09 | Acknowledgements | Planned | Optional; author-provided content. |

## Part-level visual and narration assets

| ID | Page / asset family | Current status | Notes |
|---|---|---|---|
| BM-FRONT-10 | Nine-Part series map | Author-approved artwork; production specification pending | `nine-part-series-map-v01.png` is author-approved. Final page sizing, placement and proofing remain subject to Pass 09/10. |
| BM-PART1-01 | Part 1 coverage map and opening explanation | Author-approved artwork; production specification pending | `part-1-coverage-map-v01.png` is author-approved. Four learning movements and twelve-concept scope; final page sizing, placement and proofing remain subject to Pass 09/10. |
| BM-PART1-02 | Part 1 recap visual and narration | Content draft | Supplementary synthesis narration drafted alongside the existing approved recap; Pass 07 visual brief prepared. Artwork not yet generated. |
| BM-PART1-03 | Part 2 preview / transition | Author-approved artwork; production specification pending | `part-2-preview-v01.png` is author-approved. It opens the computer-representation question without teaching Part 2; final page sizing, placement and proofing remain subject to Pass 09/10. |

The twelve DNAI-001–012 concept learning units remain in `pages/` and the canonical topic/asset registers. **Pass 08 recommends** a consistent two-page unit for each concept: plain-language narration on the left and the existing selected 16:9 sketch note on the right. This is a desk-based recommendation awaiting author approval, not a locked layout or production-ready design. The physical page orientation and image legibility at actual print size remain open for Pass 09; no approved image may be cropped or stretched to fit. See [Part 1 Pass 08 — Page Architecture and Two-Page Spread Experiment](../pilot/PART_1_PASS_08_PAGE_ARCHITECTURE_AND_SPREAD_EXPERIMENT.md). The cover remains BM-COVER-01; the existing cover exploration is not approved by virtue of being present.

**Pass 06 draft package:** Twelve concept-facing narrations and the five Part-level explanatory drafts are collected in [Part 1 Pass 06 — Narration and Page Blueprint Drafts](../pilot/PART_1_PASS_06_NARRATION_AND_PAGE_BLUEPRINT_DRAFTS.md). These are editorial drafts for author review, not approved reader copy and not replacements for the current `pages/` files. **Pass 07 visual briefs and teaching audit:** [Part 1 Pass 07 — Artwork and Visual Teaching Audit](../pilot/PART_1_PASS_07_ARTWORK_AND_VISUAL_TEACHING_AUDIT.md). **Pass 08 page architecture experiment:** [Part 1 Pass 08 — Page Architecture and Two-Page Spread Experiment](../pilot/PART_1_PASS_08_PAGE_ARCHITECTURE_AND_SPREAD_EXPERIMENT.md). The twelve existing published concept pages and their approved images remain unchanged. Fresh pixel-level QA remains open because the PNG image content was not available for direct inspection in Pass 07.

## Main body coverage

| Page family | Inventory source | Current status |
|---|---|---|
| Part overview and recap pages | [parts/README.md](../parts/README.md) | All nine Parts have overview and recap pages (18 pages total); Parts 1–9 are author-approved. See `parts/README.md` for current per-Part status. |
| Concept teaching blueprints, visual briefs and reader pages | [KNOWLEDGE_ARCHITECTURE.md](../KNOWLEDGE_ARCHITECTURE.md), topics/ and pages/ | The architecture contains 132 concepts and all 132 topic blueprints now exist (DNAI-001–132). The live reader-page inventory contains 23 files: 19 published, 2 editorial placeholders (DNAI-016–017) and 2 blocked (DNAI-018 and DNAI-112). This is not full-book publication completion. |
| Section dividers / transitions | To be identified only if needed | Not yet justified; no filler pages planned. |

## Back matter

| ID | Page / element | Current status | Notes |
|---|---|---|---|
| BM-BACK-01 | Whole-book concluding recap | Planned | Final synthesis across all Parts; write after full content is stable. |
| BM-BACK-02 | Glossary | Planned | Decide based on retrieval value and terminology audit. |
| BM-BACK-03 | References / further reading | Planned | Verify sources and distinguish relied-upon sources from recommendations. |
| BM-BACK-04 | Index | Planned | Optional; assess reader value, length, format and production cost. |
| BM-BACK-05 | About the author | Planned | Accurate, relevant, author-approved biography. |
| BM-BACK-06 | Colophon / production note | Planned | Optional; only if useful and facts are known. |
| BM-BACK-07 | Final closing page | Planned | Optional; avoid duplicating whole-book conclusion. |

## Decisions and next actions

- No final page count or pagination is fixed yet.
- Optional elements must be explicitly included or marked omitted with rationale.
- Final TOC, page numbers, cover/spine specifications and print metadata depend on final format and publisher inputs.
- Current Part-page status is maintained in [parts/README.md](../parts/README.md). The [Book Development Roadmap](../BOOK_DEVELOPMENT_ROADMAP.md) governs when the remaining Part pages and full publication integration are completed.


## Source-of-truth and integration rule

This register owns the inventory and status of non-concept publication surfaces; it is not itself the canonical text of every publication page. The Pass 06 draft package in `pilot/` is historical author-review material. It must not be treated as approved copy or used as a second live content source. Once the author approves a narration batch, integrate the approved copy into the canonical reader-facing page files in `pages/`, preserving selected image references and navigation; update this register only where a non-concept asset's status or dependency changes. For publication surfaces (cover, series map, Part 1 map, how-to-use, recap visual, Part 2 preview), create the corresponding source file under `book-pages/` only when its content/brief is ready for active production. Subfolders should be created only when they contain real maintained files.

## Part 1 artwork generation plan

The recommended generation order and reusable cross-account prompt are recorded in [Part 1 Artwork Generation Plan](../PART_1_ARTWORK_GENERATION_PLAN.md) and [the reusable prompt](../templates/PART_1_ARTWORK_GENERATION_PROMPT.md). The Part 1 coverage map, nine-Part series map and Part 2 preview have now been author-approved and are stored here as `part-1-coverage-map-v01.png`, `nine-part-series-map-v01.png` and `part-2-preview-v01.png`. The how-to-use supporting visual remains optional; the Part 1 recap and cover remain to be generated after their respective content/production dependencies are resolved. These three approved images are not yet proofed at final print dimensions, and their final page placement remains subject to Pass 09/10.

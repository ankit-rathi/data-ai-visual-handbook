# ARP-01 — Asset and Publication Integrity

**Project:** The Visual Handbook of Data & AI  
**Pass:** ARP-01 (Asset Readiness Pass 1; separate from editorial Passes 1–15)  
**Date:** 29 December 2026  
**Status:** Complete for repository identity, register and page-status correction. Artwork untouched.

## 1. Purpose and boundary

This pass establishes a trustworthy mapping between visible artwork, asset filename, concept ID, selected-asset register and reader-facing page. It also checks the current reader-page inventory and publication statuses.

This is an integrity pass, not a new artistic or conceptual review. It does not generate, revise, rename, overwrite or delete artwork. It does not reopen author approvals for correctly mapped existing assets.

**Evidence basis:** the completed visual inspection documented in [Visual Asset Alignment Audit 01](ASSET_ALIGNMENT_AUDIT_01.md), the current GitHub asset tree, current assets register, and all 23 Markdown files under pages/. The two swapped image contents below are recorded from the visual inspection in Audit 01. The binary PNGs were not re-rendered during this repository-only pass; this pass verifies the repository's mapping and integration against that recorded visual evidence.

## 2. Critical integrity finding: DNAI-018 and DNAI-112 are swapped

The visual audit established the following actual content:

| Existing filename | Visible content | Correct topic | Repository disposition |
|---|---|---|---|
| assets/algorithms-v01.png | Human-Centred AI Applications and Interaction; human reviews/edits/rejects an AI-suggested support reply | DNAI-112 | Preserve unchanged; do not embed or select as DNAI-018 artwork. |
| assets/human-centred-ai-applications-and-interaction-v01.png | Algorithms; plant-height comparison procedure | DNAI-018 | Preserve unchanged; do not embed or select as DNAI-112 artwork. |

The previous assets/README.md described only one side of the mismatch and had the direction reversed. The selected-artwork table also incorrectly listed algorithms-v01.png as DNAI-018's published image.

### Corrections completed

1. Updated assets/README.md to document both actual contents and explicitly state that neither v01 file is selected.
2. Removed DNAI-018's incorrect image field and embedded PNG from pages/018_algorithms.md.
3. Changed DNAI-018's reader-page metadata to page_status: blocked and visual_status: asset-mismatch. Its teaching text and navigation remain in place, with a publication-block notice.
4. Confirmed pages/112_human-centred-ai-applications-and-interaction.md was already blocked with visual_status: asset-mismatch and has no embedded image. Its block notice remains consistent with the actual mismatch.
5. No image file was renamed, overwritten, deleted or modified.

The next valid replacement filenames, after artwork has been separately reviewed and accepted, are algorithms-v02.png for DNAI-018 and human-centred-ai-applications-and-interaction-v02.png for DNAI-112. These are naming expectations only; no artwork work is authorised or implied by this record.

## 3. Verified reader-page and asset crosswalk

### Published concept pages with matching selected image references

| Concept | Reader page | Selected asset | Status |
|---|---|---|---|
| DNAI-001 — Reality, Events and Observations | pages/001_reality-events-and-observations.md | assets/reality-events-and-observations-v03.png | Published; author-approved |
| DNAI-002 — Observation and Measurement | pages/002_observation-and-measurement.md | assets/observation-and-measurement-v01.png | Published; author-approved |
| DNAI-003 — Entities, Attributes and Relationships | pages/003_entities-attributes-and-relationships.md | assets/entities-attributes-and-relationships-v02.png | Published; author-approved |
| DNAI-004 — Data | pages/004_data.md | assets/data-v01.png | Published; author-approved |
| DNAI-005 — Information | pages/005_information.md | assets/information-v02.png | Published; author-approved |
| DNAI-006 — Context and Meaning | pages/006_context-and-meaning.md | assets/context-and-meaning-v02.png | Published; author-approved |
| DNAI-007 — Knowledge | pages/007_knowledge.md | assets/knowledge-v02.png | Published; author-approved; print-resolution check remains open |
| DNAI-008 — Data Types, Values and Units | pages/008_data-types-values-and-units.md | assets/data-types-values-and-units-v02.png | Published; author-approved |
| DNAI-025 — Containers and Serverless Computing | pages/025_containers-and-serverless-computing.md | assets/containers-and-serverless-computing-v01.png | Published; author-approved |
| DNAI-028 — Databases and Database Management Systems | pages/028_databases-and-database-management-systems.md | assets/databases-and-database-management-systems-v01.png | Published; author-approved |
| DNAI-037 — Streaming, Events and Change Data Capture | pages/037_streaming-events-and-change-data-capture.md | assets/streaming-events-and-change-data-capture-v01.png | Published; author-approved |
| DNAI-044 — Data Architecture | pages/044_data-architecture.md | assets/data-architecture-v01.png | Published; author-approved |

The DNAI-044 selected image is now included in the first table of assets/README.md. It had been described as having a published companion page in the second table, which contradicted the heading and placement of that table.

### Pages without a selected visual

| Page range / concept | Current state | Integrity result |
|---|---|---|
| DNAI-009–17 (pages/009 through pages/017) | Editorial placeholder; visual pending | No embedded image; no incorrect selected asset reference found in front matter. |
| DNAI-018 — Algorithms (pages/018_algorithms.md) | Blocked; asset-mismatch | Incorrect image embed removed; page cannot present DNAI-112 artwork as Algorithms. |
| DNAI-112 — Human-Centred AI Applications and Interaction (pages/112_...) | Blocked; asset-mismatch | No image embed; publication block retained. |

The current pages/ tree contains 23 Markdown files: 12 published pages before correction (now 11 published), nine editorial placeholders (DNAI-009–17), and two blocked pages (DNAI-018 and DNAI-112). No claim is made that reader pages exist for every one of the 132 concepts.

## 4. Complete current PNG inventory and disposition

The repository tree contains 24 PNG files. All are accounted for below.

| Asset | Recorded concept / purpose | Disposition |
|---|---|---|
| reality-events-and-observations-v01.png | DNAI-001 | Preserve earlier version |
| reality-events-and-observations-v02.png | DNAI-001 | Preserve earlier version |
| reality-events-and-observations-v03.png | DNAI-001 | Selected for published page |
| observation-and-measurement-v01.png | DNAI-002 | Selected for published page |
| entities-attributes-and-relationships-v01.png | DNAI-003 | Preserve earlier version |
| entities-attributes-and-relationships-v02.png | DNAI-003 | Selected for published page |
| data-v01.png | DNAI-004 | Selected for published page |
| information-v01.png | DNAI-005 | Preserve earlier version |
| information-v02.png | DNAI-005 | Selected for published page |
| context-and-meaning-v01.png | DNAI-006 | Preserve earlier version |
| context-and-meaning-v02.png | DNAI-006 | Selected for published page |
| knowledge-v01.png | DNAI-007 | Preserve earlier version |
| knowledge-v02.png | DNAI-007 | Selected for published page; print-resolution check open |
| data-types-values-and-units-v01.png | DNAI-008 | Preserve earlier version |
| data-types-values-and-units-v02.png | DNAI-008 | Selected for published page |
| algorithms-v01.png | Actually DNAI-112 | Preserve; filename/content mismatch; unselected |
| human-centred-ai-applications-and-interaction-v01.png | Actually DNAI-018 | Preserve; filename/content mismatch; unselected |
| containers-and-serverless-computing-v01.png | DNAI-025 | Selected for published page |
| databases-and-database-management-systems-v01.png | DNAI-028 | Selected for published page |
| streaming-events-and-change-data-capture-v01.png | DNAI-037 | Selected for published page |
| data-architecture-v01.png | DNAI-044 | Selected for published page |
| data-observability-v01.png | DNAI-054 | Author-approved evaluation asset; v02 required before reader-page publication |
| calculus-gradients-and-optimisation-v01.png | DNAI-064 | Author-approved evaluation asset; v02 required before reader-page publication |
| data-ai-handbook-cover-v01.png | Cover exploration | Separate cover track; not a concept-page asset |

## 5. Repository consistency corrections

- assets/README.md now lists only correctly mapped selected images for published pages, including DNAI-044.
- The swapped DNAI-018/DNAI-112 files are explicitly documented as preserved, unselected integrity exceptions.
- pages/018_algorithms.md is no longer marked published and no longer embeds the wrong-topic file.
- pages/112_human-centred-ai-applications-and-interaction.md remains blocked and does not embed the wrong-topic file.
- BOOK_DEVELOPMENT_ROADMAP.md now tracks ARP-01 through ARP-06 in a separate Asset Readiness sequence. Editorial Passes 1–15 have not been renumbered or changed.
- CONTEXT_HANDOFF.md records the corrected mismatch direction, both publication blocks and the next asset-readiness action.
- No new folder or parallel status dashboard was introduced; the pass record is in the existing pilot/ evidence archive.

## 6. Navigation and scope limits

The current reader-page inventory and image/front-matter references were checked. The DNAI-018 and DNAI-112 pages retain their existing Table of Contents and neighbouring-concept navigation text. This pass did not exhaustively click-test every navigation target across every published page, nor did it perform a complete all-132-topic blueprint/page existence audit. Those broader integration checks belong to ARP-04.

The PNG files were not altered. DNAI-054 and DNAI-064 visual corrections were not attempted. DNAI-007 print resolution, full-size text proofing, physical print legibility and cover production remain open for later passes.

## 7. Completion criteria and outcome

| Criterion | Result |
|---|---|
| All current PNG files inventoried | Complete — 24 files |
| All current reader Markdown files inventoried | Complete — 23 files |
| Visible-content mismatch recorded against both filenames | Complete, based on the visual inspection evidence in Audit 01 |
| Selected-image register corrected | Complete |
| DNAI-018 wrong image embed removed and page blocked | Complete |
| DNAI-112 publication block retained | Complete |
| Earlier/original images preserved | Complete — no binary assets changed |
| Roadmap and context handoff updated | Complete |
| Artwork generation/revision started | **No — explicitly outside this pass** |

**ARP-01 is complete.** The repository no longer presents either swapped v01 image as selected artwork for the wrong topic. Both affected pages are blocked pending correct assets. The next pass is ARP-02 — technical correction briefs; it is a text/editorial preparation pass and does not itself generate or modify artwork.

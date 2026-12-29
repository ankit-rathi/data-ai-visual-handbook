# Whole-Book Readiness Pass 19 — Existing Artwork and Asset Register Reconciliation / Visual QA Readiness Audit

**Date:** 29 December 2026  
**Project:** The Visual Handbook of Data & AI — Ankit Rathi / From Data To Decisions  
**Repository:** https://github.com/ankit-rathi/data-ai-visual-handbook  
**Branch:** main  
**Status:** Complete as a live-inventory, register, topic and reader-page reconciliation audit  
**Scope:** Existing PNGs in `assets/`, `assets/README.md` selected-artwork and binary register, reader pages, topic status where available, prior reconciliation and visual RCA records, Passes 14–18, Project Bible and Visual Production Plan.

## 1. Executive result

The current repository inventory reconciles to **31 PNG files**: **30 concept-related versioned artwork files** plus **one separate cover exploration**. There are **23 reader-page Markdown files**: **19 published**, **2 editorial placeholders** (DNAI-016/017) and **2 blocked pages** (DNAI-018/112).

The selected artwork index identifies 19 images as selected for published reader pages. The selected page embeds fetched in this pass agree with the selected filename/version in the register. The two placeholder pages have no selected image embed; the two blocked pages do not embed the wrong-topic v01 images. This is a sound status separation in the current register/page state.

**Readiness is not uniform:** the 19 selected published visuals are author-approved and linked; retained earlier versions are traceability records; DNAI-054/064 have approved v01 files with required targeted v02 corrections before publication; DNAI-018/112 each have a preserved wrong-topic v01 filename/content mismatch and remain blocked; the cover is separate from concept artwork.

This is an **inventory and reference reconciliation**, not fresh image-content certification. The GitHub file tool can fetch text/register metadata but does not provide the 31 PNG binaries for pixel inspection in this pass. No image is newly marked visually QA-passed.

## 2. Inventory source and cross-check

- Live recursive GitHub tree fetched: SHA `a3c3e231a33822a532152391cb76264241d0e7cc`, **302 entries**, not truncated.
- `assets/README.md` fetched and used as the current authoritative selected-image and binary register; blob SHA at audit start `006112e1285aaf10ec8f0533e46bad0b4b2406eb`.
- Prior Integration Pass 04, Manual Asset Approval and Reader Integration Pass 03, Visual Note RCA/Rework Register, Pass 17 and Pass 18 were read as historical/control evidence.
- All 23 current reader-page files were inventoried. Page frontmatter publication and visual status, exact image embed path (where present), title and page identity were checked in batches.
- No asset filenames, binaries, versions, selected status, page embeds, approval status or topic metadata were changed.

## 3. Repository count reconciliation

| Item | Live count | Reconciled disposition |
|---|---:|---|
| PNGs under `assets/` | 31 | 30 concept artwork versions + 1 separate cover exploration |
| Distinct concepts with artwork filenames | 20 concepts represented in filenames/register | Includes selected/published, retained revisions, correction-pending and integrity exceptions; not 20 fully publication-ready pages |
| Selected artwork entries | 19 | Correspond to the 19 published pages with approved image embeds |
| Reader-page files | 23 | 19 published + 2 placeholders + 2 blocked |
| Published reader pages | 19 | DNAI-001–015, DNAI-025, DNAI-028, DNAI-037, DNAI-044 |
| Editorial placeholders | 2 | DNAI-016, DNAI-017 |
| Blocked pages | 2 | DNAI-018, DNAI-112 |
| Approved v01 correction pending | 2 | DNAI-054, DNAI-064 |
| Wrong-topic filename/content exceptions | 2 | DNAI-018 `algorithms-v01.png`; DNAI-112 `human-centred-ai-applications-and-interaction-v01.png` |
| Separate cover exploration | 1 | `data-ai-handbook-cover-v01.png`; not a concept visual note |

The 20-concept figure means concepts represented among filename/register entries, not a claim that all 20 have a valid current selected image. DNAI-018/112 files are exceptions and DNAI-054/064 are correction-pending.

## 4. Full PNG inventory and disposition

| File | Register association | Current disposition |
|---|---|---|
| `reality-events-and-observations-v01.png` | DNAI-001 | Approved retained earlier version; v03 selected |
| `reality-events-and-observations-v02.png` | DNAI-001 | Approved retained earlier version; v03 selected |
| `reality-events-and-observations-v03.png` | DNAI-001 | Approved and selected; page 001 published |
| `observation-and-measurement-v01.png` | DNAI-002 | Approved and selected; page 002 published |
| `entities-attributes-and-relationships-v01.png` | DNAI-003 | Approved retained earlier version; v02 selected |
| `entities-attributes-and-relationships-v02.png` | DNAI-003 | Approved and selected; page 003 published |
| `data-v01.png` | DNAI-004 | Approved and selected; page 004 published |
| `information-v01.png` | DNAI-005 | Approved retained earlier version; v02 selected |
| `information-v02.png` | DNAI-005 | Approved and selected; page 005 published |
| `context-and-meaning-v01.png` | DNAI-006 | Approved retained earlier version; v02 selected |
| `context-and-meaning-v02.png` | DNAI-006 | Approved and selected; page 006 published |
| `knowledge-v01.png` | DNAI-007 | Approved retained earlier version; v02 selected |
| `knowledge-v02.png` | DNAI-007 | Approved and selected; page 007 published |
| `data-types-values-and-units-v01.png` | DNAI-008 | Approved retained earlier version; v02 selected |
| `data-types-values-and-units-v02.png` | DNAI-008 | Approved and selected; page 008 published |
| `representation-formats-and-encoding-v01.png` | DNAI-009 | Approved and selected; page 009 published |
| `structured-semi-structured-and-unstructured-data-v01.png` | DNAI-010 | Approved and selected; page 010 published |
| `metadata-v01.png` | DNAI-011 | Approved and selected; page 011 published |
| `schemas-semantics-and-vocabularies-v01.png` | DNAI-012 | Author-approved and selected; page 012 published; filename normalised from candidate upload without binary alteration |
| `bits-bytes-and-binary-v01.png` | DNAI-013 | Approved and selected; page 013 published |
| `computer-hardware-v01.png` | DNAI-014 | Approved manual upload and selected; page 014 published |
| `memory-and-storage-v01.png` | DNAI-015 | Approved manual upload and selected; page 015 published |
| `algorithms-v01.png` | DNAI-018 filename | Integrity exception: actual artwork depicts DNAI-112; preserved, invalid for DNAI-018, unselected; page 018 blocked |
| `containers-and-serverless-computing-v01.png` | DNAI-025 | Approved and selected; page 025 published |
| `databases-and-database-management-systems-v01.png` | DNAI-028 | Approved and selected; page 028 published |
| `streaming-events-and-change-data-capture-v01.png` | DNAI-037 | Approved and selected; page 037 published |
| `data-architecture-v01.png` | DNAI-044 | Approved and selected; page 044 published; optional v02 refinement remains optional |
| `data-observability-v01.png` | DNAI-054 | Approved v01 preserved; targeted v02 signal-vs-lineage correction required before page publication |
| `calculus-gradients-and-optimisation-v01.png` | DNAI-064 | Approved v01 preserved; targeted v02 gradient/descent direction correction required before page publication |
| `human-centred-ai-applications-and-interaction-v01.png` | DNAI-112 filename | Integrity exception: actual artwork depicts DNAI-018; preserved, invalid for DNAI-112, unselected; page 112 blocked |
| `data-ai-handbook-cover-v01.png` | Separate cover | Cover exploration only; not concept art and not included in selected concept image index |

**Inventory note:** the exact register status above is sourced from the live `assets/README.md`; this pass did not independently inspect each binary's pixels. For DNAI-018/112, the depicted-content finding is the prior documented manual visual inspection, carried forward as a known integrity exception, not newly re-performed in Pass 19.

## 5. Selected image ↔ published page reconciliation

The following 19 page embeds were fetched and checked against the selected artwork index. Each page reports `status: published`, `visual_status: author-approved`, and embeds the listed image path:

| Concept | Reader page | Selected embedded asset |
|---|---|---|
| DNAI-001 | `pages/001_reality-events-and-observations.md` | `reality-events-and-observations-v03.png` |
| DNAI-002 | `pages/002_observation-and-measurement.md` | `observation-and-measurement-v01.png` |
| DNAI-003 | `pages/003_entities-attributes-and-relationships.md` | `entities-attributes-and-relationships-v02.png` |
| DNAI-004 | `pages/004_data.md` | `data-v01.png` |
| DNAI-005 | `pages/005_information.md` | `information-v02.png` |
| DNAI-006 | `pages/006_context-and-meaning.md` | `context-and-meaning-v02.png` |
| DNAI-007 | `pages/007_knowledge.md` | `knowledge-v02.png` |
| DNAI-008 | `pages/008_data-types-values-and-units.md` | `data-types-values-and-units-v02.png` |
| DNAI-009 | `pages/009_representation-formats-and-encoding.md` | `representation-formats-and-encoding-v01.png` |
| DNAI-010 | `pages/010_structured-semi-structured-and-unstructured-data.md` | `structured-semi-semi-structured-and-unstructured-data-v01.png` |
| DNAI-011 | `pages/011_metadata.md` | `metadata-v01.png` |
| DNAI-012 | `pages/012_schemas-semantics-and-vocabularies.md` | `schemas-semantics-and-vocabularies-v01.png` |
| DNAI-013 | `pages/013_bits-bytes-and-binary.md` | `bits-bytes-and-binary-v01.png` |
| DNAI-014 | `pages/014_computer-hardware.md` | `computer-hardware-v01.png` |
| DNAI-015 | `pages/015_memory-and-storage.md` | `memory-and-storage-v01.png` |
| DNAI-025 | `pages/025_containers-and-serverless-computing.md` | `containers-and-serverless-computing-v01.png` |
| DNAI-028 | `pages/028_databases-and-database-management-systems.md` | `databases-and-database-management-systems-v01.png` |
| DNAI-037 | `pages/037_streaming-events-and-change-data-capture.md` | `streaming-events-and-change-data-capture-v01.png` |
| DNAI-044 | `pages/044_data-architecture.md` | `data-architecture-v01.png` |

The page 010 image filename above is `structured-semi-structured-and-unstructured-data-v01.png` (correct canonical asset path).

## 6. Placeholder and blocked page reconciliation

| Page | Page status | Visual status | Asset/embed disposition | Audit result |
|---|---|---|---|---|
| DNAI-016 — Operating Systems and Processes | `editorial-placeholder` | `pending` | No selected image embed | Consistent placeholder; not an asset defect |
| DNAI-017 — Programming Languages | `editorial-placeholder` | `pending` | No selected image embed | Consistent placeholder; not an asset defect |
| DNAI-018 — Algorithms | `blocked` | `asset-mismatch` | Does not embed `algorithms-v01.png`; wrong-topic asset remains preserved/unselected | Correctly blocked; requires valid DNAI-018 replacement |
| DNAI-112 — Human-Centred AI Applications and Interaction | `blocked` | `asset-mismatch` | Does not embed `human-centred-ai-applications-and-interaction-v01.png`; wrong-topic asset remains preserved/unselected | Correctly blocked; requires valid DNAI-112 replacement |

## 7. Readiness categories — keep status dimensions separate

1. **Selected + published:** 19 approved selected images embedded on 19 published reader pages. Register and page references reconcile.
2. **Approved earlier version retained:** DNAI-001/003/005/006/007/008 v01/v02 predecessors remain available for traceability; do not delete or overwrite.
3. **Approved but correction pending:** DNAI-054 v01 and DNAI-064 v01 are retained; reader pages remain deferred pending targeted v02 candidates, review and author acceptance.
4. **Filename/content integrity mismatch:** DNAI-018/112 v01 files remain preserved, explicitly unselected and blocked. Correct replacements must use next version v02 and be inspected/approved; do not rename the wrong binaries into valid assets.
5. **Editorial placeholders:** DNAI-016/017 have no selected visual yet; this is expected current page status, not a missing-file path error.
6. **Separate cover:** `data-ai-handbook-cover-v01.png` must not be counted as a concept visual or used to inflate concept asset readiness.
7. **Unpublished/evaluation candidates:** existing pilot candidates outside `assets/` are not assets and do not inherit approval from this register. No evaluation candidate was promoted by this pass.

## 8. Visual QA readiness

### Ready for a future/periodic image QA review
The 19 selected, published images are correctly referenced and author-approved. They may be included in a **fresh visual QA review** against the exact brief and Pass 18 grammar checklist. “Selected/published” does not mean Pass 19 re-certified pixel accuracy, print readability, sequence or current visual identity.

### Not ready for publication
- DNAI-018 and DNAI-112: wrong-topic content/file identity; need correct v02 artwork.
- DNAI-054 and DNAI-064: known targeted semantic correction required before reader-page publication.
- DNAI-016 and DNAI-017: editorial placeholders, no visual selected.

### Rework and release rules
- Preserve every existing version, including defective and wrong-topic historical v01 files.
- Corrected artwork receives the next version (v02 for DNAI-018/112 and DNAI-054/064 as recorded).
- New/revised candidates remain outside `assets/` until author approval.
- On approval, update asset register, topic blueprint, selected-artwork index and reader page together; then recheck relative image path, page status, canonical TOC and prev/next navigation.
- No page becomes publishable merely because a file with a matching name exists.

## 9. Findings and actions

- Current selected image register and 19 published reader-page embeds reconcile.
- No selected-image path mismatch was found among the 19 pages checked.
- Two placeholder states and two blocked mismatch states are explicit and consistent.
- Earlier versions are retained in the inventory and the register names which version is selected.
- Two known wrong-topic image files remain the most serious identity/integrity exception.
- DNAI-054 and DNAI-064 remain approved but not publishable until their recorded semantic revisions are completed and inspected.
- The cover asset is separately classified and should remain outside concept-image counts.
- No new status or approval should be inferred from this audit.

## 10. Changes made and limitations

- Created this Pass 19 report.
- No PNG, filename, version, register entry, topic blueprint, reader-page embed, publication status, selected-image status or approval was changed.
- No image was generated, edited, selected, released or newly certified.
- **Binary limitation:** the GitHub file tool returns repository text and tree metadata, not image bytes for visual inspection. The 31 PNGs were inventoried by path and reconciled to the register; no new full-resolution/OCR/pixel/print/thumbnail/sequence review was performed.
- No exhaustive repository-wide automated link scanner was re-run; selected page image references were fetched and individually checked, and prior link/path reconciliation is retained as historical evidence.
- No independent SME review, print proof or beginner user study was performed.

## 11. Outcome and next checkpoint

**Pass 19 complete.** Asset presence, approval, selected version, page embedding and publication state are reconciled without changing any image or gate. Current published visual set is consistently linked; known blocked and correction-pending assets remain clearly separated.

**Next:** Pass 20 — Whole-Book Final Editorial Integration, Terminology, Evidence and Beginner-Readiness Closeout. Combine the Passes 10–19 findings into one actionable editorial/visual QA queue, prioritise source verification and unresolved beginner-teaching watchpoints, and check all Part/reader/asset/status indexes. Do not claim print or image-level sign-off unless the actual proof review is performed.

# Approved visual notes

The seven-image [Foundational Visual Reference Set](FOUNDATIONAL_REFERENCE_SET.md) is the current approved foundational style corpus. DNAI-002 is the locked primary master; use the [Cross-account Visual Generation Session Kit](../VISUAL_GENERATION_SESSION_KIT.md) to supply it and approved neighbours to the image model.

This folder contains the selected and retained topic visual-note images. The Pass 5 integrity audit restored 12 exact selected PNG blobs from `archive/` to their active root paths because published pages and the selected-artwork register already designated those versions as selected. The original archive copies were left unchanged; no image bytes, version, approval or selection decision changed. Earlier approved versions and provenance-only files may be kept in `archive/` for traceability; the currently selected approved image for each published topic belongs directly in this folder. A correctly named topic PNG manually uploaded here is treated as author-approved; no separate approval message is required. The separate cover exploration noted below is a non-topic exception and is not included in the approved concept-image index.

Do not put drafts, experiments or unapproved variants here. Keep candidates outside this folder. Preserve earlier approved versions and use the next version number for a newly approved revision.

## Filename convention

Asset filenames remain descriptive and versioned (`<topic-slug>-vNN.png`) and do not embed the concept ID. Concept IDs and Part membership are repository metadata; neither is required on the artwork. The current visual identity requires the brand mark `FROM DATA TO DECISIONS` and the exact concept title, with no DNAI ID or Part/series label displayed. Existing PNG binaries are not overwritten. The author is transitioning the visual notes to the brand-only identity; when a replacement is uploaded, preserve the earlier file, increment the version, review the new image and update all references together.

`<topic-slug>-v01.png`

Use lowercase, hyphen-separated topic names and a zero-padded version number, for example `data-v01.png`. Increment the version when a revised image is uploaded. Never add DNAI identifiers, Part labels, sequence numbers or page numbers to asset filenames.

## Selected artwork used by published reader pages

The following is the currently selected image for each published page. Earlier versions remain in this folder and are not selected by the reader page.

| Topic | Selected image |
|---|---|
| DNAI-001 — Reality, Events and Observations | [reality-events-and-observations-v04.png](reality-events-and-observations-v04.png) |
| DNAI-002 — Observation and Measurement | [observation-and-measurement-v02.png](observation-and-measurement-v02.png) |
| DNAI-003 — Entities, Attributes and Relationships | [entities-attributes-and-relationships-v03.png](entities-attributes-and-relationships-v03.png) |
| DNAI-004 — Data | [data-v02.png](data-v02.png) |
| DNAI-005 — Information | [information-v03.png](information-v03.png) |
| DNAI-006 — Context and Meaning | [context-and-meaning-v03.png](context-and-meaning-v03.png) |
| DNAI-007 — Knowledge | [knowledge-v03.png](knowledge-v03.png) |
| DNAI-008 — Data Types, Values and Units | [data-types-values-and-units-v03.png](data-types-values-and-units-v03.png) |
| DNAI-009 — Representation, Formats and Encoding | [representation-formats-and-encoding-v02.png](representation-formats-and-encoding-v02.png) |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | [structured-semi-structured-and-unstructured-data-v02.png](structured-semi-structured-and-unstructured-data-v02.png) |
| DNAI-011 — Metadata | [metadata-v02.png](metadata-v02.png) |
| DNAI-012 — Schemas, Semantics and Vocabularies | [schemas-semantics-and-vocabularies-v01.png](schemas-semantics-and-vocabularies-v01.png) |
| DNAI-013 — Bits, Bytes and Binary | [bits-bytes-and-binary-v02.png](bits-bytes-and-binary-v02.png) |
| DNAI-014 — Computer Hardware | [computer-hardware-v01.png](computer-hardware-v01.png) |
| DNAI-015 — Memory and Storage | [memory-and-storage-v01.png](memory-and-storage-v01.png) |
| DNAI-025 — Containers and Serverless Computing | [containers-and-serverless-computing-v01.png](containers-and-serverless-computing-v01.png) |
| DNAI-028 — Databases and Database Management Systems | [databases-and-database-management-systems-v01.png](databases-and-database-management-systems-v01.png) |
| DNAI-037 — Streaming, Events and Change Data Capture | [streaming-events-and-change-data-capture-v01.png](streaming-events-and-change-data-capture-v01.png) |
| DNAI-044 — Data Architecture | [data-architecture-v01.png](data-architecture-v01.png) |

## Asset-integrity exception — two preserved files have swapped topic content

The two files below were visually inspected as part of the 29 December 2026 asset audit. The depicted concept is the opposite of the concept implied by each filename (the embedded labels in both binaries remain legacy-form labels):

- `algorithms-v01.png` visibly contains **DNAI-112 — Human-Centred AI Applications and Interaction** (the human-in-the-loop support-reply interaction). It is not Algorithms artwork.
- `human-centred-ai-applications-and-interaction-v01.png` visibly contains **DNAI-018 — Algorithms** (the plant-height comparison procedure). It is not DNAI-112 artwork.

**Neither file is selected for publication.** Preserve both v01 files unchanged for traceability. Do not silently rename, overwrite, or embed either file on a reader page. DNAI-018 and DNAI-112 remain publication-blocked until a correctly named, visually verified and author-approved replacement is uploaded. The next valid DNAI-018 asset should use `algorithms-v02.png`; the next valid DNAI-112 asset should use `human-centred-ai-applications-and-interaction-v02.png`.

## Approved evaluation artwork not yet selected for published pages

The following correctly named, manually uploaded files are author-approved but remain outside reader-page publication pending the recorded technical corrections. DNAI-054 needs a v02 that distinguishes behavioural signals from lineage/dependency investigation context; DNAI-064 needs a v02 that corrects the gradient versus negative-gradient/descent direction. Preserve both v01 files unchanged.

| Topic | Approved image | Follow-up |
|---|---|---|
| DNAI-054 — Data Observability | [data-observability-v01.png](data-observability-v01.png) | Targeted v02 correction required before reader-page publication. |
| DNAI-064 — Calculus, Gradients and Optimisation | [calculus-gradients-and-optimisation-v01.png](calculus-gradients-and-optimisation-v01.png) | Targeted v02 correction required before reader-page publication. |

See the [Visual Note RCA and Deferred Rework Register](../pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). Preserve all v01 files; an accepted revision receives the next version number.

## Author-approved upload with filename normalisation

The author explicitly approved the manually uploaded DNAI-012 visual note for production. The original upload used the filename `schemas-semantics-and-vocabularies-candidate-v01.png`; its repository path has been normalised to `schemas-semantics-and-vocabularies-v01.png`. The PNG binary is unchanged. Explicit author approval supersedes the earlier candidate designation. Future unapproved candidates should remain outside `assets/`.

## Display and navigation

Every selected visual note is embedded in its reader-facing Markdown page under `pages/`. Published pages use a consistent previous-page / Table of Contents / next-page footer. Navigation moves between available published reader pages only; the canonical Table of Contents remains the complete concept sequence. Do not link readers directly to raw PNGs from the Table of Contents.

## Brand-only artwork transition

The current production identity is **FROM DATA TO DECISIONS** plus the exact concept title. New and replacement concept images must not display DNAI identifiers, Part/series labels, sequence numbers, page numbers or repository metadata. Existing images remain available until their replacements are uploaded and reviewed; reader pages continue to reference the currently selected valid image rather than a not-yet-uploaded filename. When a replacement is available, update the topic blueprint, selected-artwork table, binary register and both reader-page image references (frontmatter and embed) in one integration change.

The seven author-supplied foundational reference images were normalised byte-for-byte into the active folder using canonical topic-slug filenames. DNAI-001–004 retain their already-selected version numbers (v04, v02, v03 and v02); DNAI-005–007 are registered as v03, preserving the previously approved v01/v02 files. Original prefixed paths and blob SHAs are recorded in [`archive/README.md`](archive/README.md).

Images should be landscape, 16:9, and consistent with [PROJECT_BIBLE.md](../PROJECT_BIBLE.md).

The separate `data-ai-handbook-cover-v01.png` file is a cover exploration, not one of the concept visual notes listed above. Its approval/production status must be managed separately from topic artwork.


## Pending visual evaluation — not selected

The manually uploaded DNAI-012 candidate v02 is **not** an approved production asset and is not referenced by the reader page. It has been moved out of the active asset folder to keep unapproved candidates separate from selected artwork:

- [DNAI-012 — Schemas, Semantics and Vocabularies — evaluation v02](../pilot/DNAI-012-schemas-semantics-and-vocabularies-evaluation-v02.png)

The existing author-approved schemas-semantics-and-vocabularies-v01.png remains selected for publication. Do not replace it until the evaluation image has been reviewed and explicitly approved. The candidate binary is preserved unchanged.

## Current binary asset register

The table records the concept association implied by each descriptive filename. It keeps the permanent concept ID, internal Part classification, asset filename, version and current disposition separate. Part classification is repository metadata, not an artwork label. For the two integrity exceptions, the actual depicted concept is stated in the status column.

| Permanent concept ID | Internal Part classification | Asset filename | Version | Approval / publication status |
|---|---|---|---:|---|
| DNAI-001 | Part 1 · FOUNDATIONS | `reality-events-and-observations-v01.png` | v01 | Author-approved; retained earlier version; v04 is selected. |
| DNAI-001 | Part 1 · FOUNDATIONS | `reality-events-and-observations-v02.png` | v02 | Author-approved; retained earlier version; v04 is selected. |
| DNAI-001 | Part 1 · FOUNDATIONS | `reality-events-and-observations-v03.png` | v03 | Author-approved; retained earlier version; v04 is selected. |
| DNAI-001 | Part 1 · FOUNDATIONS | `reality-events-and-observations-v04.png` | v04 | Latest author-approved image restored from the legacy-prefixed location; selected for the published reader page. |
| DNAI-002 | Part 1 · FOUNDATIONS | `observation-and-measurement-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-002 | Part 1 · FOUNDATIONS | `observation-and-measurement-v02.png` | v02 | Latest author-approved image restored from the legacy-prefixed location; selected for the published reader page. |
| DNAI-003 | Part 1 · FOUNDATIONS | `entities-attributes-and-relationships-v01.png` | v01 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-003 | Part 1 · FOUNDATIONS | `entities-attributes-and-relationships-v02.png` | v02 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-003 | Part 1 · FOUNDATIONS | `entities-attributes-and-relationships-v03.png` | v03 | Latest author-approved image restored from the legacy-prefixed location; selected for the published reader page. |
| DNAI-004 | Part 1 · FOUNDATIONS | `data-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-004 | Part 1 · FOUNDATIONS | `data-v02.png` | v02 | Latest author-approved image restored from the legacy-prefixed location; selected for the published reader page. |
| DNAI-005 | Part 1 · FOUNDATIONS | `information-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-005 | Part 1 · FOUNDATIONS | `information-v02.png` | v02 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-005 | Part 1 · FOUNDATIONS | `information-v03.png` | v03 | Latest author-uploaded and approved image; selected for the published reader page and foundational reference set. |
| DNAI-006 | Part 1 · FOUNDATIONS | `context-and-meaning-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-006 | Part 1 · FOUNDATIONS | `context-and-meaning-v02.png` | v02 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-006 | Part 1 · FOUNDATIONS | `context-and-meaning-v03.png` | v03 | Latest author-uploaded and approved image; selected for the published reader page and foundational reference set. |
| DNAI-007 | Part 1 · FOUNDATIONS | `knowledge-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-007 | Part 1 · FOUNDATIONS | `knowledge-v02.png` | v02 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-007 | Part 1 · FOUNDATIONS | `knowledge-v03.png` | v03 | Latest author-uploaded and approved image; selected for the published reader page and foundational reference set. |
| DNAI-008 | Part 1 · FOUNDATIONS | `data-types-values-and-units-v01.png` | v01 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-008 | Part 1 · FOUNDATIONS | `data-types-values-and-units-v02.png` | v02 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-008 | Part 1 · FOUNDATIONS | `data-types-values-and-units-v03.png` | v03 | Latest author-uploaded and approved image; selected for the published reader page. |
| DNAI-009 | Part 1 · FOUNDATIONS | `representation-formats-and-encoding-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-009 | Part 1 · FOUNDATIONS | `representation-formats-and-encoding-v02.png` | v02 | Latest author-uploaded and approved image; selected for the published reader page. |
| DNAI-010 | Part 1 · FOUNDATIONS | `structured-semi-structured-and-unstructured-data-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-010 | Part 1 · FOUNDATIONS | `structured-semi-structured-and-unstructured-data-v02.png` | v02 | Latest author-uploaded and approved image; selected for the published reader page. |
| DNAI-011 | Part 1 · FOUNDATIONS | `metadata-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-011 | Part 1 · FOUNDATIONS | `metadata-v02.png` | v02 | Latest author-uploaded and approved image; selected for the published reader page. |
| DNAI-012 | Part 1 · FOUNDATIONS | `schemas-semantics-and-vocabularies-v01.png` | v01 | Author-approved; selected for published reader page. |
| DNAI-013 | Part 2 · COMPUTERS & SOFTWARE | `bits-bytes-and-binary-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-013 | Part 2 · COMPUTERS & SOFTWARE | `bits-bytes-and-binary-v02.png` | v02 | Latest author-uploaded and approved image; selected for the published reader page. |
| DNAI-014 | Part 2 · COMPUTERS & SOFTWARE | `computer-hardware-v01.png` | v01 | Author-approved manual upload; selected for published reader page. |
| DNAI-015 | Part 2 · COMPUTERS & SOFTWARE | `memory-and-storage-v01.png` | v01 | Author-approved manual upload; selected for published reader page. |
| DNAI-018 | Part 2 · COMPUTERS & SOFTWARE | `algorithms-v01.png` | v01 | Integrity exception: actually depicts DNAI-112; preserve unchanged; not valid or selected for DNAI-018. |
| DNAI-025 | Part 2 · COMPUTERS & SOFTWARE | `containers-and-serverless-computing-v01.png` | v01 | Author-approved; selected for the published reader page. |
| DNAI-028 | Part 3 · WORKING WITH DATA | `databases-and-database-management-systems-v01.png` | v01 | Author-approved; selected for the published reader page. |
| DNAI-037 | Part 3 · WORKING WITH DATA | `streaming-events-and-change-data-capture-v01.png` | v01 | Author-approved; selected for the published reader page. |
| DNAI-044 | Part 4 · ORGANISING DATA | `data-architecture-v01.png` | v01 | Author-approved; selected for the published reader page. |
| DNAI-054 | Part 4 · ORGANISING DATA | `data-observability-v01.png` | v01 | Author-approved v01; targeted v02 correction required before reader-page publication. |
| DNAI-064 | Part 5 · LEARNING FROM DATA | `calculus-gradients-and-optimisation-v01.png` | v01 | Author-approved v01; targeted v02 correction required before reader-page publication. |
| DNAI-112 | Part 8 · AGENTS & AI APPLICATIONS | `human-centred-ai-applications-and-interaction-v01.png` | v01 | Integrity exception: actually depicts DNAI-018; preserve unchanged; not valid or selected for DNAI-112. |
| — | Separate cover asset | `data-ai-handbook-cover-v01.png` | v01 | Cover exploration; not a concept visual note; managed separately. |

**Migration boundary:** the filename association above does not certify the depicted content where an integrity exception is recorded. No asset filename, version, binary, embedded label, approval state or reader-page publication state was changed during the text migration.

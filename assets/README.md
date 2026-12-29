# Approved visual notes

This folder contains author-approved topic visual-note images, retained earlier approved versions, and any explicitly documented asset-integrity exceptions preserved for traceability. A correctly named topic PNG manually uploaded here is treated as author-approved; no separate approval message is required. The separate cover exploration noted below is a non-topic exception and is not included in the approved concept-image index.

Do not put drafts, experiments or unapproved variants here. Keep candidates outside this folder. Preserve earlier approved versions and use the next version number for a newly approved revision.

## Filename convention

Asset filenames remain descriptive and versioned (`<topic-slug>-vNN.png`) and do not embed the concept ID. The visible series label and concept ID inside each image are separate: Part label plus `DNAI-NNN`. Existing image files and their embedded labels are not modified in this migration stage; see the identifier migration record. **Migration note:** all 26 PNG binaries present at the identifier-migration baseline were byte-for-byte unchanged in that stage. Subsequent author uploads have expanded the live inventory to 30 PNG files. Their visible embedded concept labels still use the legacy `FND-N` form; repository text now uses `DNAI-NNN`. A later artwork-only pass must update those embedded labels while preserving the illustration and all other page content.

`<topic-slug>-v01.png`

Use lowercase, hyphen-separated topic names and a zero-padded version number, for example `data-v01.png`. Increment the version only when a revised image is manually uploaded as the newly approved version.

## Selected artwork used by published reader pages

The following is the currently selected image for each published page. Earlier versions remain in this folder and are not selected by the reader page.

| Topic | Selected image |
|---|---|
| DNAI-001 — Reality, Events and Observations | [reality-events-and-observations-v03.png](reality-events-and-observations-v03.png) |
| DNAI-002 — Observation and Measurement | [observation-and-measurement-v01.png](observation-and-measurement-v01.png) |
| DNAI-003 — Entities, Attributes and Relationships | [entities-attributes-and-relationships-v02.png](entities-attributes-and-relationships-v02.png) |
| DNAI-004 — Data | [data-v01.png](data-v01.png) |
| DNAI-005 — Information | [information-v02.png](information-v02.png) |
| DNAI-006 — Context and Meaning | [context-and-meaning-v02.png](context-and-meaning-v02.png) |
| DNAI-007 — Knowledge | [knowledge-v02.png](knowledge-v02.png) |
| DNAI-008 — Data Types, Values and Units | [data-types-values-and-units-v02.png](data-types-values-and-units-v02.png) |
| DNAI-009 — Representation, Formats and Encoding | [representation-formats-and-encoding-v01.png](representation-formats-and-encoding-v01.png) |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | [structured-semi-structured-and-unstructured-data-v01.png](structured-semi-structured-and-unstructured-data-v01.png) |
| DNAI-011 — Metadata | [metadata-v01.png](metadata-v01.png) |
| DNAI-012 — Schemas, Semantics and Vocabularies | [schemas-semantics-and-vocabularies-v01.png](schemas-semantics-and-vocabularies-v01.png) |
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

## Author-approved artwork awaiting reader-page publication

| Topic | Approved image | Publication status |
|---|---|---|
| DNAI-013 — Bits, Bytes and Binary | [bits-bytes-and-binary-v01.png](bits-bytes-and-binary-v01.png) | Visual note author-approved; companion-text blueprint still awaits author review. The image is embedded in an editorial draft, not a published reader page. |

## Display and navigation

Every selected visual note must be embedded in its reader-facing Markdown page under `pages/`. Published pages link to the canonical Table of Contents and provide previous/next navigation within the published reading experience. Do not link readers directly to raw PNGs from the Table of Contents.

Images should be landscape, 16:9, and consistent with [PROJECT_BIBLE.md](../PROJECT_BIBLE.md).

The separate `data-ai-handbook-cover-v01.png` file is a cover exploration, not one of the concept visual notes listed above. Its approval/production status must be managed separately from topic artwork.


## Current binary asset register

The table records the concept association implied by each descriptive filename. It keeps the permanent concept ID, Part/series classification, asset filename, version and current disposition separate. For the two integrity exceptions, the actual depicted concept is stated in the status column.

| Permanent concept ID | Part / series label | Asset filename | Version | Approval / publication status |
|---|---|---|---:|---|
| DNAI-001 | Part 1 · FOUNDATIONS | `reality-events-and-observations-v01.png` | v01 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-001 | Part 1 · FOUNDATIONS | `reality-events-and-observations-v02.png` | v02 | Author-approved; retained earlier version; v03 is selected. |
| DNAI-001 | Part 1 · FOUNDATIONS | `reality-events-and-observations-v03.png` | v03 | Author-approved; selected for the published reader page. |
| DNAI-002 | Part 1 · FOUNDATIONS | `observation-and-measurement-v01.png` | v01 | Author-approved; selected for the published reader page. |
| DNAI-003 | Part 1 · FOUNDATIONS | `entities-attributes-and-relationships-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-003 | Part 1 · FOUNDATIONS | `entities-attributes-and-relationships-v02.png` | v02 | Author-approved; selected for the published reader page. |
| DNAI-004 | Part 1 · FOUNDATIONS | `data-v01.png` | v01 | Author-approved; selected for the published reader page. |
| DNAI-005 | Part 1 · FOUNDATIONS | `information-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-005 | Part 1 · FOUNDATIONS | `information-v02.png` | v02 | Author-approved; selected for the published reader page. |
| DNAI-006 | Part 1 · FOUNDATIONS | `context-and-meaning-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-006 | Part 1 · FOUNDATIONS | `context-and-meaning-v02.png` | v02 | Author-approved; selected for the published reader page. |
| DNAI-007 | Part 1 · FOUNDATIONS | `knowledge-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-007 | Part 1 · FOUNDATIONS | `knowledge-v02.png` | v02 | Author-approved; selected for the published reader page. |
| DNAI-008 | Part 1 · FOUNDATIONS | `data-types-values-and-units-v01.png` | v01 | Author-approved; retained earlier version; v02 is selected. |
| DNAI-008 | Part 1 · FOUNDATIONS | `data-types-values-and-units-v02.png` | v02 | Author-approved; selected for the published reader page. |
| DNAI-009 | Part 1 · FOUNDATIONS | `representation-formats-and-encoding-v01.png` | v01 | Author-approved; selected for published reader page. |
| DNAI-010 | Part 1 · FOUNDATIONS | `structured-semi-structured-and-unstructured-data-v01.png` | v01 | Author-approved; selected for published reader page. |
| DNAI-011 | Part 1 · FOUNDATIONS | `metadata-v01.png` | v01 | Author-approved; selected for published reader page. |
| DNAI-012 | Part 1 · FOUNDATIONS | `schemas-semantics-and-vocabularies-v01.png` | v01 | Author-approved; selected for published reader page. |
| DNAI-013 | Part 2 · COMPUTERS & SOFTWARE | `bits-bytes-and-binary-v01.png` | v01 | Author-approved visual note; embedded in editorial draft; companion-text approval pending. |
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

# Approved visual notes

This folder contains author-approved topic visual-note images, retained earlier approved versions, and any explicitly documented asset-integrity exceptions preserved for traceability. A correctly named topic PNG manually uploaded here is treated as author-approved; no separate approval message is required. The separate cover exploration noted below is a non-topic exception and is not included in the approved concept-image index.

Do not put drafts, experiments or unapproved variants here. Keep candidates outside this folder. Preserve earlier approved versions and use the next version number for a newly approved revision.

## Filename convention

`<topic-slug>-v01.png`

Use lowercase, hyphen-separated topic names and a zero-padded version number, for example `data-v01.png`. Increment the version only when a revised image is manually uploaded as the newly approved version.

## Selected artwork used by published reader pages

The following is the currently selected image for each published page. Earlier versions remain in this folder and are not selected by the reader page.

| Topic | Selected image |
|---|---|
| FND-01 — Reality, Events and Observations | [reality-events-and-observations-v03.png](reality-events-and-observations-v03.png) |
| FND-02 — Observation and Measurement | [observation-and-measurement-v01.png](observation-and-measurement-v01.png) |
| FND-03 — Entities, Attributes and Relationships | [entities-attributes-and-relationships-v02.png](entities-attributes-and-relationships-v02.png) |
| FND-04 — Data | [data-v01.png](data-v01.png) |
| FND-05 — Information | [information-v02.png](information-v02.png) |
| FND-06 — Context and Meaning | [context-and-meaning-v02.png](context-and-meaning-v02.png) |
| FND-07 — Knowledge | [knowledge-v02.png](knowledge-v02.png) |
| FND-08 — Data Types, Values and Units | [data-types-values-and-units-v02.png](data-types-values-and-units-v02.png) |
| FND-25 — Containers and Serverless Computing | [containers-and-serverless-computing-v01.png](containers-and-serverless-computing-v01.png) |
| FND-28 — Databases and Database Management Systems | [databases-and-database-management-systems-v01.png](databases-and-database-management-systems-v01.png) |
| FND-37 — Streaming, Events and Change Data Capture | [streaming-events-and-change-data-capture-v01.png](streaming-events-and-change-data-capture-v01.png) |

## Asset-integrity exception — two preserved files have swapped topic content

The two files below were visually inspected as part of the 29 December 2026 asset audit. Their visible topic content is the opposite of their filenames:

- `algorithms-v01.png` visibly contains **FND-112 — Human-Centred AI Applications and Interaction** (the human-in-the-loop support-reply interaction). It is not Algorithms artwork.
- `human-centred-ai-applications-and-interaction-v01.png` visibly contains **FND-18 — Algorithms** (the plant-height comparison procedure). It is not FND-112 artwork.

**Neither file is selected for publication.** Preserve both v01 files unchanged for traceability. Do not silently rename, overwrite, or embed either file on a reader page. FND-18 and FND-112 remain publication-blocked until a correctly named, visually verified and author-approved replacement is uploaded. The next valid FND-18 asset should use `algorithms-v02.png`; the next valid FND-112 asset should use `human-centred-ai-applications-and-interaction-v02.png`.

## Approved evaluation artwork not yet selected for published pages

The following manually uploaded v01 files are author-approved under the Project Bible convention. FND-54 and FND-64 reader-page publication is deferred until their targeted v02 corrections are complete. FND-44 is listed above because its companion page is published. All v01 files remain preserved.

| Topic | Approved image | Follow-up |
|---|---|---|
| FND-44 — Data Architecture | [data-architecture-v01.png](data-architecture-v01.png) | v01 retained and companion page published; optional feedback/iteration refinement only if it materially improves clarity. |
| FND-54 — Data Observability | [data-observability-v01.png](data-observability-v01.png) | Targeted v02 to distinguish behavioural signals from lineage/dependency investigation context; defer reader-page publication until corrected. |
| FND-64 — Calculus, Gradients and Optimisation | [calculus-gradients-and-optimisation-v01.png](calculus-gradients-and-optimisation-v01.png) | Targeted v02 to correct the gradient versus negative-gradient/descent direction; defer reader-page publication until corrected. |

See the [Visual Note RCA and Deferred Rework Register](../pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md). Preserve all v01 files; an accepted revision receives the next version number.

## Display and navigation

Every selected visual note must be embedded in its reader-facing Markdown page under `pages/`. Published pages link to the canonical Table of Contents and provide previous/next navigation within the published reading experience. Do not link readers directly to raw PNGs from the Table of Contents.

Images should be landscape, 16:9, and consistent with [PROJECT_BIBLE.md](../PROJECT_BIBLE.md).

The separate `data-ai-handbook-cover-v01.png` file is a cover exploration, not one of the concept visual notes listed above. Its approval/production status must be managed separately from topic artwork.

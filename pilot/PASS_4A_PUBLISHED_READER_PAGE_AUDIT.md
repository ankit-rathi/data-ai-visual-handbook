# Pass 4A — Published reader-page audit

**Date:** 27 December 2026  
**Status:** Complete for all 13 published reader pages  
**Scope:** Companion teaching content, selected image references, front matter, reader-facing links and navigation for DNAI-001–08, DNAI-018, DNAI-025, DNAI-028, DNAI-037 and DNAI-112.

## 1. Overall assessment

The 13 published pages form a coherent reader experience and their companion explanations align with the current selected visual assets and approved topic teaching. The writing is generally concise, beginner-friendly and concept-led. The pages deepen the visual note rather than reproducing the full blueprint.

No teaching-content rewrite was necessary in this pass. The corrections were focused on keeping the reader experience separate from internal authoring material and preventing navigation into unpublished placeholders.

## 2. Content alignment

### DNAI-001–08 — Foundations

The opening eight explanations preserve the intended learning progression:
- Reality, events and observations are distinguished without implying that observation creates reality.
- Observation and measurement remain distinct; measurement is not presented as mandatory for every observation.
- Entities, attributes and relationships are explained with a simple library example without prematurely teaching database modelling.
- Data is described as recorded representation, not the whole world.
- Information is interpretation in context for a question or purpose. Its contextual prompts and evidence distinction match the approved DNAI-005 blueprint.
- Context and meaning are distinguished through the bank example and a data-value example.
- Knowledge is shown as developing understanding from information, evidence and experience, with conditional conclusions and revision.
- Type, value and unit are distinguished through the 24 cm example; the page correctly notes that not every value has a physical unit.

The examples are not forced into one recurring metaphor. The garden, library and transaction examples each serve the concept they explain.

### DNAI-018 — Algorithms

The companion page explains input, steps, decisions, output and stopping condition; the tallest-plant example demonstrates comparison, conditional update and repetition. It distinguishes algorithms from programs and data structures and introduces correctness and practicality without formal complexity theory.

The page already disclosed the known series-label defect in the author-approved v01 image. Its previous-concept navigation has been corrected so it no longer opens the unpublished DNAI-017 placeholder.

### DNAI-025 — Containers and Serverless Computing

The page preserves the distinction between packaging an application with dependencies and shifting infrastructure management to a platform. It correctly states that serverless does not mean there are no servers, that containers and serverless can coexist, and that neither guarantees portability, security or lower cost.

### DNAI-028 — Databases and Database Management Systems

The page clearly distinguishes the organised database from the software that manages it. It qualifies DBMS capabilities as system/configuration-dependent and avoids claiming that a DBMS guarantees correct data or business logic.

### DNAI-037 — Streaming, Events and Change Data Capture

The page distinguishes a business event from a database-change event, streaming from CDC, and ongoing processing from instantaneous/global ordering. It preserves the limits around delay, duplication, ordering and what a database change can tell us about business intent.

### DNAI-112 — Human-Centred AI Applications and Interaction

The page begins with the person's goal, distinguishes AI suggestions from verified facts or completed actions, and explains review, correction, control, accessibility and calibrated trust. It does not turn the concept into an agent architecture lesson or a generic UI catalogue.

## 3. Reader-experience defects corrected

### A. Published pages linked to internal topic blueprints

All 13 published pages contained a visible “Read the topic blueprint” link to files under `topics/`. This contradicted the Project Bible's separation between the authoring blueprint and reader-facing page.

**Correction:** Removed those visible blueprint links from all 13 published pages. The blueprint reference remains in front matter as repository metadata; it is not presented as reader navigation.

### B. Navigation exposed unpublished placeholders

- DNAI-008 linked directly to the DNAI-009 editorial placeholder.
- DNAI-018 linked directly to the DNAI-017 editorial placeholder.

**Correction:** Both links now lead to the canonical learning architecture. Published pages continue to link directly to adjacent published reader pages where those exist. Where an adjacent concept has no published reader page, navigation returns to the canonical Table of Contents.

### C. DNAI-009–17 placeholders exposed internal blueprints

The nine placeholder files linked directly to their corresponding authoring blueprints.

**Correction:** Removed those visible links. The placeholders remain clearly labelled as unpublished and retain their navigation positions. They do not embed images or claim to be completed explanations.

## 4. Image and metadata checks

The 13 published pages continue to reference the selected approved assets:

| Topic | Selected image |
|---|---|
| DNAI-001 | `reality-events-and-observations-v03.png` |
| DNAI-002 | `observation-and-measurement-v01.png` |
| DNAI-003 | `entities-attributes-and-relationships-v02.png` |
| DNAI-004 | `data-v01.png` |
| DNAI-005 | `information-v02.png` |
| DNAI-006 | `context-and-meaning-v02.png` |
| DNAI-007 | `knowledge-v02.png` |
| DNAI-008 | `data-types-values-and-units-v02.png` |
| DNAI-018 | `algorithms-v01.png` |
| DNAI-025 | `containers-and-serverless-computing-v01.png` |
| DNAI-028 | `databases-and-database-management-systems-v01.png` |
| DNAI-037 | `streaming-events-and-change-data-capture-v01.png` |
| DNAI-112 | `human-centred-ai-applications-and-interaction-v01.png` |

Front matter continues to use the common fields `topic_id`, `title`, `page_status`, `visual_status`, `image` and `blueprint` for published pages. Placeholders have no image field and remain marked `editorial-placeholder` / `pending`.

## 5. Files changed

- `pages/001_reality-events-and-observations.md`
- `pages/002_observation-and-measurement.md`
- `pages/003_entities-attributes-and-relationships.md`
- `pages/004_data.md`
- `pages/005_information.md`
- `pages/006_context-and-meaning.md`
- `pages/007_knowledge.md`
- `pages/008_data-types-values-and-units.md`
- `pages/018_algorithms.md`
- `pages/025_containers-and-serverless-computing.md`
- `pages/028_databases-and-database-management-systems.md`
- `pages/037_streaming-events-and-change-data-capture.md`
- `pages/112_human-centred-ai-applications-and-interaction.md`
- `pages/009_representation-formats-and-encoding.md`
- `pages/010_structured-semi-structured-and-unstructured-data.md`
- `pages/011_metadata.md`
- `pages/012_schemas-semantics-and-vocabularies.md`
- `pages/013_bits-bytes-and-binary.md`
- `pages/014_computer-hardware.md`
- `pages/015_memory-and-storage.md`
- `pages/016_operating-systems-and-processes.md`
- `pages/017_programming-languages.md`

## 6. Pass outcome

**Pass 4A is complete.** All 13 published pages were reviewed for teaching alignment and reader navigation. Visible links into authoring blueprints have been removed, and the two published-page links into unpublished placeholders now return to the canonical learning map.

No approved artwork, teaching scope, topic ID or canonical sequence was changed.

**Next:** Pass 4B — validate the nine editorial placeholders, the README published/placeholder indexes and the navigation experience across published and unpublished concept ranges.

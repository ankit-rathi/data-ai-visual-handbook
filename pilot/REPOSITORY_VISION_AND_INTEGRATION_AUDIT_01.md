# Repository Vision, Navigation and Asset-Reference Audit — 29 December 2026

## Executive assessment

**Overall:** The repository is substantially aligned with the approved book vision and production principles. The current GitHub tree contains 112 topic blueprints named `topics/DNAI-001-...` through `topics/DNAI-112-...`. Reader-page front matter generally uses the new book-wide IDs and revised topic paths.

**Integration status:** Targeted reader-page navigation defects were found and corrected in this pass. The visible legacy `FND-01`-style labels inside artwork remain deferred as explicitly requested.

This is a repository-wide structural and consistency review of the current GitHub tree, governing documentation, topic inventory, reader-page inventory, asset register, and surfaced page/link/asset relationships. It is not a claim that every sentence of all 112 topic blueprints has received a fresh independent subject-matter review in this pass.

## 1. What is aligned

- The current tree contains 112 DNAI-prefixed topic blueprints.
- Reader-page front matter uses DNAI identifiers and revised topic paths.
- The knowledge architecture and roadmap distinguish the 132-concept planned architecture from the 112 currently authored blueprints.
- Part/series labels remain separate from permanent concept IDs.
- The repository retains a simple structure: topics, pages, assets, parts, templates and pilot evidence.
- The roadmap remains the live editorial status source; pilot records remain historical evidence.
- The asset register separates concept ID, Part label, filename, version and disposition.
- The DNAI-018 / DNAI-112 swapped-content image exception remains documented. Both affected reader pages are blocked and do not embed the mismatched images.
- DNAI-054 and DNAI-064 targeted visual corrections remain outstanding, not falsely marked resolved.
- The distinction between planned concepts and completed blueprints is preserved.

## 2. Navigation corrections made

These six reader pages had previous/next concept links pointing to the knowledge architecture rather than directly to revised topic blueprint paths. Their navigation footers have been corrected:

| Reader page | Corrected links |
|---|---|
| `pages/018_algorithms.md` | DNAI-017 and DNAI-019 topic blueprints |
| `pages/025_containers-and-serverless-computing.md` | DNAI-024 and DNAI-026 topic blueprints |
| `pages/028_databases-and-database-management-systems.md` | DNAI-027 and DNAI-029 topic blueprints |
| `pages/037_streaming-events-and-change-data-capture.md` | DNAI-036 and DNAI-038 topic blueprints |
| `pages/044_data-architecture.md` | DNAI-043 and DNAI-045 topic blueprints |
| `pages/112_human-centred-ai-applications-and-interaction.md` | DNAI-111 topic blueprint |

DNAI-113 is mentioned as the next planned concept, but its blueprint has not yet been authored (the roadmap says DNAI-113–122 remain to be authored). No non-existent file link was created. Part table-of-contents links to the canonical knowledge architecture were retained intentionally.

## 3. Reader-page and asset observations

- DNAI-001–008 reader pages reference selected image versions recorded in the asset register.
- DNAI-009–017 are editorial placeholders and do not embed images; their blueprint links and adjacent placeholder-page navigation follow the DNAI naming pattern.
- DNAI-018 remains blocked because `algorithms-v01.png` depicts DNAI-112 artwork. It does not embed the mismatched image.
- DNAI-025, DNAI-028, DNAI-037 and DNAI-044 have descriptive asset paths and author-approved reader-page status in the asset register.
- DNAI-054 and DNAI-064 remain gated for targeted v02 corrections.
- DNAI-112 remains blocked because `human-centred-ai-applications-and-interaction-v01.png` depicts DNAI-018 Algorithms artwork.
- The cover image is a separate cover exploration, not a concept-page asset.

## 4. Legacy FND labels inside artwork — deferred

Existing PNGs still visibly contain labels such as `FND-01`, `FND-02` and other FND identifiers. Image binaries and visible labels were not changed in this pass.

Later artwork-label migration:
1. Inspect each image at full resolution.
2. Replace only the visible concept ID with its exact `DNAI-NNN` equivalent.
3. Retain the Part/series label (e.g. FOUNDATIONS) separately.
4. Preserve teaching content, wording, symbols, composition, illustration, palette, aspect ratio and resolution.
5. Maintain version history and inspect text integrity, alignment and legibility.
6. Reconcile the two swapped-content exceptions separately; an ID-label update must not mask a content mismatch.
7. Update the asset register only after revised images are inspected and accepted.

Asset filenames remain descriptive and versioned; they do not need to contain DNAI IDs.

## 5. Vision and principles audit

| Principle | Assessment |
|---|---|
| First-principles learning architecture | Supported by the canonical 132-concept architecture and 112 authored blueprints. |
| Coherent sequencing and dependencies | Explicitly governed by architecture and roadmap; continue checking hand-offs during editorial passes. |
| Simplicity without loss of depth | Consistently stated in governing documents; no repository restructuring is warranted. |
| Visuals explain rather than decorate | Retained as a production-system and prompt quality gate. |
| Technical and semantic accuracy | Known DNAI-018/112, DNAI-054 and DNAI-064 issues remain visible as open work. |
| Stable visual identity | Project Bible and production plan remain governing references; embedded legacy IDs remain to be updated. |
| One source of truth | Architecture, roadmap, Project Bible, production plan and page register retain distinct responsibilities. |
| Repository simplicity | Existing structure is proportionate; avoid duplicate dashboards and registers. |
| Honest publication status | Blocked and placeholder pages remain distinguished from published pages. |

## 6. Remaining work

**Repository integration**
- Apply direct topic/page navigation consistently as new reader pages are created.
- Add DNAI-113–132 links only after their target blueprints exist.
- Run a complete automated relative-link and image-path check after future bulk changes.

**Artwork**
- Update visible FND labels in existing PNGs to DNAI-NNN.
- Keep image content unchanged unless a separately approved conceptual correction is required.
- Resolve the two swapped-content asset exceptions through a separate controlled process.

**Subject-matter audit boundary**
This pass checked repository-level architecture, inventories, metadata, page references, known asset issues and representative reader-page content. It does not replace existing topic-by-topic intellectual quality audits or claim a fresh line-by-line SME review of every blueprint.

## 7. Changes made

Only six reader-page navigation footers were corrected. No topic teaching text, reader-page teaching text, asset binary, image label, approval status, publication status, concept ID, canonical order or Part label was changed.

## Final status

- Repository structure and governing vision: broadly aligned.
- DNAI topic paths: present.
- Reader-page navigation: targeted corrections made.
- Known asset integrity issues: retained as blocked/open.
- Visible FND labels in artwork: deferred and documented.
- Whole-book line-by-line SME re-review: not claimed complete.

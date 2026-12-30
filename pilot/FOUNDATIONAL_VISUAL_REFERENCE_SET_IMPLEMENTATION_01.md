# Foundational Visual Reference Set — Implementation and Sequential Pass Plan

**Date:** 30 December 2026  
**Repository:** `ankit-rathi/data-ai-visual-handbook`  
**Branch:** `main`  
**Current state:** Passes 0–4 complete; remaining passes are sequenced below.

## Objective

Make the seven author-supplied foundational images available under canonical filenames, ensure reader pages resolve to the intended images and have consistent navigation, and establish a repeatable visual-consistency system that works across accounts, chats, operators and image-generation interfaces.

## Pass 0 — Repository discovery and impact audit

**Status: COMPLETE**

- Inspected the live `main` tree, seven active PNGs, archive, asset register, topic blueprints, reader pages and visual-reference standard.
- Found seven active PNGs using non-canonical DNAI-prefixed names while reader pages referenced canonical descriptive filenames.
- Found that DNAI-001–004 uploaded binaries matched the previously selected image versions; DNAI-005–007 were distinct from the registered v02 versions.
- Identified the need to preserve all prior versions and avoid treating a filename change as a reason to archive an author-approved image.

**Gate:** Source/target mapping and impact scope documented before mutation.

## Pass 1 — Canonical asset restoration and reader integration

**Status: COMPLETE**

| Concept | Active canonical file | Result |
|---|---|---|
| DNAI-001 | `reality-events-and-observations-v04.png` | Original binary preserved; canonical name |
| DNAI-002 | `observation-and-measurement-v02.png` | Original binary preserved; canonical name |
| DNAI-003 | `entities-attributes-and-relationships-v03.png` | Original binary preserved; canonical name |
| DNAI-004 | `data-v02.png` | Original binary preserved; canonical name |
| DNAI-005 | `information-v03.png` | New v03 registered; v01/v02 retained |
| DNAI-006 | `context-and-meaning-v03.png` | New v03 registered; v01/v02 retained |
| DNAI-007 | `knowledge-v03.png` | New v03 registered; v01/v02 retained |

Completed:
- Moved all seven PNGs by Git tree path only; no image bytes were modified.
- Removed the seven DNAI-prefixed paths from the active folder.
- Updated DNAI-005–007 page frontmatter and image embeds to v03.
- Normalised page 005–007 footer navigation to Previous / Contents / Next.
- Updated DNAI-005–007 topic blueprints, selected-image register and binary register.
- Recorded original filenames and Git blob SHAs in `assets/archive/README.md`.
- Established the seven-image reference corpus and updated the reference standard to v1.1.

**Gate:** All seven selected paths exist in active `assets/`; each page frontmatter and image embed must point to the same file; previous/contents/next links must resolve; all prior binaries remain preserved.

## Pass 2 — Visual review and primary master selection

**Status: COMPLETE — AUTHOR MASTER SELECTION RECORDED (30 December 2026)**

**Primary master selected:** DNAI-002 — Observation and Measurement  
**Canonical asset:** `assets/observation-and-measurement-v02.png`  
**Immutable asset commit:** `a2ad8facc687ca5826ad94e05d26596d68bfe69a`  
**Git blob SHA-1:** `af71f4889f0915c73d85a17c76d7fa67677f65d5`

The author explicitly selected DNAI-002 as the image that best represents the original **educator's-notebook identity**. This is the authoritative primary style anchor for future production. The selection is an author decision; this record does not claim a fresh independent pixel-level comparison of all seven images during this repository update.

The remaining six images in Foundational Reference Set v1.0 remain approved secondary exemplars and may be used selectively to clarify a particular visual characteristic or provide neighbouring-page continuity. They do not have equal authority with the primary master.

**Locked reference invariants:** warm notebook-paper character; natural educator-like hand lettering and hierarchy; organic pencil/fineliner drawing; restrained colour; meaningful explanatory illustration; relaxed composition and whitespace; approachable teaching-page character rather than corporate infographic/card-grid design. DNAI-002's exact composition, diagram, labels and subject matter must not be copied mechanically.

**Limitations recorded:** no SHA-256 checksum was calculated in this pass; the Git blob SHA-1 above is an integrity identifier, not a SHA-256. No new artwork was generated or visually certified.

**Gate: PASSED.** The author-selected master, canonical path, immutable commit and blob SHA are recorded in `VISUAL_REFERENCE_STANDARD.md`. The master-selection blocker is lifted. The separate generation-session evidence gate remains mandatory: actual master PNG and available required neighbouring PNGs must be attached to the image model, not merely linked or described.

## Pass 3 — Cross-account generation kit

**Status: COMPLETE — 30 December 2026**

Created the repository-root [Cross-account Visual Generation Session Kit](../VISUAL_GENERATION_SESSION_KIT.md), a portable, account- and model-agnostic start-here procedure.

Completed:
- Exact governing-document and target-topic reading checklist.
- Immutable DNAI-002 v02 primary-master download link, asset path and commit identity.
- Method to identify immediate previous/next concepts from canonical learning order and select their currently approved artwork from the asset register.
- Immutable commit-pinned raw URL rule for neighbouring artwork.
- Clear separation of master style authority, neighbour continuity references and optional secondary exemplars.
- Attachment manifest, copy/paste session declaration and visibility preflight.
- Stop conditions, candidate naming/handling, evidence capture and quick checklist.
- Updated visual prompt, Project README, reference index, asset README and production plan to link to the kit and reflect the locked master.

**Gate: PASSED.** A fresh account/session can follow one repository document to identify the master, determine and attach relevant neighbours, declare reference roles and stop when evidence is missing. No reliance on chat memory is required.

**Limitations:** The procedure has not been tested in a genuinely fresh external account or against a specific model's attachment UI. It cannot guarantee pixel-identical outputs across models. No new artwork was generated or approved.

## Pass 4 — Visual acceptance and drift-control rubric

**Status: COMPLETE — 30 December 2026**

Created the repository-root [Visual Acceptance and Drift-Control Rubric](../VISUAL_ACCEPTANCE_RUBRIC.md) as the operational review authority for every new or revised candidate.

Completed:
- Mandatory evidence: actual candidate, DNAI-002 master and available approved immediate neighbours.
- Three-scale side-by-side inspection: full resolution, normal intended page size and thumbnail.
- Blocking gates for reference provenance, teaching/semantic correctness, exact brand/title and prohibited metadata, legibility/format/safe margins, and publication identity drift.
- Seven weighted dimensions, 1–5 rating anchors and transparent score out of 100.
- Explicit outcomes: APPROVE, MINOR CORRECTION, REVISE, REJECT and NOT REVIEWABLE, with thresholds and hard-gate precedence.
- Drift classification and correction routing for global identity, concept composition, teaching semantics, typography/export, neighbour continuity and reference evidence.
- Reusable candidate review record and calibration rules.
- Linked the rubric from reference standard, reusable prompt, session kit and production plan.

**Gate: PASSED.** The rubric defines evidence, blockers, scoring, decision thresholds, correction routing and a reusable review record. Operational documents point to the same rubric. No existing artwork was certified or re-scored, no candidate was generated and no production batch was released.

**Limitations:** This is a documented human-review system, not an automated visual classifier. Consistency depends on actual inspection and recorded evidence. Pass 5 addresses repository-integrity automation, not artistic judgement.

## Pass 5 — Automated repository integrity checks

**Status: PLANNED**

Add a lightweight validator (and CI execution if repository workflow conventions support it) to check:
- Canonical asset naming and no DNAI-prefixed active topic PNGs.
- Every published page's frontmatter image path and Markdown image embed resolve to the same existing PNG.
- Each selected image in the asset register agrees with the topic blueprint and reader page.
- Previous/contents/next links resolve to existing reader pages or the canonical learning map.
- PNG dimensions are 16:9 and safe minimum resolution is met.
- No selected image path points into `archive/` or to an evaluation candidate.

Automated checks validate repository integrity, not artistic quality. Human visual comparison remains mandatory.

**Gate:** Validator passes on the complete repository and its output is reproducible from a fresh checkout.

## Pass 6 — Controlled visual calibration pilot

**Status: PLANNED**

- Select a small set of ungenerated concepts with different visual demands.
- Supply the exact locked master and immediate approved neighbours to the generator.
- Generate evaluation candidates outside `assets/`.
- Compare each candidate with the reference set and one another; record drift and failure patterns.
- Adjust only the prompt operational details or concept brief where appropriate. A global identity change requires a new identity version and author approval.

**Gate:** The pilot demonstrates repeatable style fidelity across more than one concept type and generation session before broad production resumes.

## Pass 7 — Book-wide rollout and recurring audit

**Status: PLANNED**

- Release batches only after editorial, brief and reference-supply gates pass.
- Maintain a reference manifest and production record for every candidate.
- Audit each batch for visual drift, repeated compositions, palette/lettering changes and legibility.
- Re-audit after a model/interface change, master change or material prompt revision.
- Preserve every approved version and update page/blueprint/register references atomically.

**Gate:** Every released image has traceable reference inputs, visual acceptance evidence and consistent repository links.

## Current blockers and next action

The primary style master is DNAI-002, selected by the author and locked in `VISUAL_REFERENCE_STANDARD.md`. Passes 0–4 are complete. The next action is **Pass 5 — Automated Repository Integrity Checks**. The master-selection and visual-acceptance systems do not by themselves release a production batch; existing editorial, brief, reference-attachment and batch-release gates remain in force.


## Execution commits and final validation

The integration was committed directly to `main` in these sequential commits:

- Asset path normalisation (seven PNG blobs unchanged): `a2ad8facc687ca5826ad94e05d26596d68bfe69a`
- Reader image links: `18cc79cc7c0ede022be69ab5a4fb8d573eaf38a3`
- Topic blueprint image selections: `ec999ba499acd852a4479ff616a518a40062ca6e`
- Asset register and archive provenance: `bd7cfc98a926df22e5ded91f8a1b4fe33a71d976`
- Reference standard v1.1 and prompt/production-plan references: `92e86dde37fc6baa388c0928718f1aa42ca3f1bf`
- Reference-set index and pass plan: `f18775abe02bfffeb744994cc1aee12ffcd13d28`
- README and handover links: `73e326b530cbd980dc5cca18897e3496a01e5fa4`
- Reader navigation footer correction: `3551633518601fc1c5415c89d261e8ea76d5883c`
- Immutable raw-reference links: `e1c7f832632e19d5cffdac3b15149d562fdae525`

Final validation at main head `e1c7f832632e19d5cffdac3b15149d562fdae525` confirmed:
- Exactly seven active topic PNGs remain in `assets/`; all seven use the canonical `<topic-slug>-vNN.png` convention.
- No DNAI-prefixed PNG remains active in the root asset folder.
- All seven active image blob SHAs match the original uploaded PNG blobs exactly.
- Pages 001–007 have frontmatter image paths and Markdown image embeds that match and resolve to active assets.
- Pages 001–007 have valid Contents links; page 001 has Next only, pages 002–007 have Previous and Next links, and page 007 points to page 008.
- DNAI-005–007 topic blueprints, selected-image table and binary register identify v03 as selected; previous approved versions remain preserved.
- The reference-set index contains seven immutable raw GitHub links pinned to the asset-integration commit.
- At that historical integration checkpoint, primary-master selection was pending. This status was superseded by the author's DNAI-002 selection recorded in Pass 2; see the current master register in `VISUAL_REFERENCE_STANDARD.md`.

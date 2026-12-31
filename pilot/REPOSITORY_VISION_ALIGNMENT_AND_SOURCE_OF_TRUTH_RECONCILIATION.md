# Repository Vision Alignment and Source-of-Truth Reconciliation

**Date:** 31 December 2026  
**Status:** Complete — targeted governance and documentation changes committed  
**Scope:** Repository structure, canonical content ownership, Part 1 publication workflow, cross-account artwork production controls  
**No artwork generation or approval was performed.**

## 1. Objective

Reconcile the repository with the current product vision: a beginner-first, first-principles, visually taught nine-Part learning publication under FROM DATA TO DECISIONS, with Part 1 designed as a complete standalone early-reader/POC edition and a repeatable production system for later Parts.

The goal was not to redesign the directory tree. It was to clarify ownership, remove stale guidance and prevent parallel copies of approved content.

## 2. Evidence reviewed

Reviewed the live `main` tree and the current versions of:
- Root README and Book Development Roadmap.
- Book Page Register and Book Page Production System.
- Topic and publication-page templates.
- Knowledge architecture and Part 1 publication charter.
- Pass 06 narration/page-blueprint draft package.
- Pass 07 artwork/visual-teaching audit and Pass 08 page-architecture experiment.
- Visual Generation Session Kit, Visual Reference Standard, Foundational Reference Set and Visual Acceptance Rubric.
- Context handoff and repository integrity validator/documentation.

The live tree contains the established `topics/`, `pages/`, `parts/`, `assets/`, `templates/`, `book-pages/`, `pilot/`, `scripts/` and `.github/` areas. The existing validator checks core topic/page identity, selected artwork reconciliation, local links/navigation and basic PNG properties. It explicitly does not certify visual quality, teaching accuracy, source accuracy or print readiness.

## 3. Findings and decisions

### 3.1 Retain the current directory architecture

The current top-level structure is fundamentally aligned with the product. No evidence justified:
- creating one directory per Part;
- moving concept assets into Part-specific directories;
- renaming all topic/page files;
- splitting the historical evidence archive into a more elaborate hierarchy;
- creating a second dashboard, architecture map or approval register.

The permanent concept IDs and sequence-based reader-page paths remain appropriate. The current folder structure is retained.

### 3.2 Canonical source-of-truth ownership

The following ownership model is now stated in the root README:

| Concern | Canonical home |
|---|---|
| Learning order, concept membership and Part hand-offs | `KNOWLEDGE_ARCHITECTURE.md` |
| Individual concept teaching scope, prerequisites, examples, boundaries and visual intent | `topics/DNAI-NNN-*.md` |
| Current reader-facing concept copy and publication state | `pages/NNN_*.md` |
| Selected concept artwork and retained version register | `assets/` and `assets/README.md` |
| Part opening overview and closing recap | `parts/` and `parts/README.md` |
| Non-concept publication-page inventory and status | `book-pages/README.md` |
| Approved source content for non-concept publication pages | A maintained page-family source file under `book-pages/`, created when active production begins |
| Current progress and next action | `BOOK_DEVELOPMENT_ROADMAP.md` |
| Historical audits, decisions and evidence | `pilot/` |
| Cross-account durable continuation | `CONTEXT_HANDOFF.md` |

A pass report records what was proposed, reviewed and decided at a point in time. It does not become a second canonical reader-facing copy. Once approved, current content is integrated into its canonical page source while the historical draft/report is preserved.

### 3.3 Pass 06 narration status clarified

The Pass 06 narration package remains an editorial draft and historical review artifact in `pilot/`. It does not replace the twelve existing published reader pages and does not silently change their approval state.

After the author reviews and explicitly approves the narration:
1. Integrate the final copy into the corresponding canonical reader-page files in `pages/` (or another explicitly approved canonical page source if the production design requires it).
2. Preserve the current approved image references, topic identity and navigation.
3. Update relevant status/metadata and registers in the same controlled integration.
4. Retain the Pass 06 package as historical evidence; do not maintain two competing approved copies.

### 3.4 Publication-page production area

`book-pages/README.md` remains the inventory/status register, not the full text of each publication page. The existing proposal for `cover/`, `front-matter/` and `back-matter/` remains a future organisational option, not an instruction to create empty folders now.

Create a page-family source file/subfolder only when there is real approved or actively maintained content to place there. This avoids empty scaffolding and premature duplication.

### 3.5 Visual production controls remain intact

- DNAI-002 — Observation and Measurement remains the immutable primary style master at `assets/observation-and-measurement-v02.png`, pinned to commit `a2ad8facc687ca5826ad94e05d26596d68bfe69a`.
- Actual master PNG attachment remains mandatory for every concept-note generation session.
- Previous/next approved concept PNGs remain optional, used only when a concrete continuity need warrants them.
- The topic blueprint and approved visual brief govern concept meaning; the master governs shared visual identity; the acceptance rubric governs review.
- Candidates remain outside `assets/` until author approval.
- Existing selected artwork and historical versions remain protected.

### 3.6 Stale guidance corrected

The topic template's example reference-lock version was updated from v1.0 to v1.2. The root README's repository-status paragraph was changed from an old Pass 02 snapshot to the current Roadmap authority and validator guidance. The Roadmap header was updated to reflect Part 1 Pass 08 completion.

## 4. Cross-account artwork production protocol

The other accounts should operate as controlled production capacity, not as independent creative authorities. The goal is repeatability and shared visual identity, not merely similar-looking images.

### 4.1 One production packet per asset

Before a generation session, prepare one small packet containing:
1. Exact target asset ID, exact title and intended publication role.
2. Author-approved content blueprint and visual brief.
3. Actual DNAI-002 master PNG attached as an image input (mandatory).
4. Current `VISUAL-PROMPT v1.3` and `VISUAL-REFERENCE-LOCK v1.2`.
5. Relevant written neighbouring briefs and any specific visual continuity instruction.
6. Required output dimensions/aspect ratio and candidate filename.
7. The visual acceptance rubric and a clear instruction that the output is an unapproved candidate.

Do not rely on a link, filename or prose description instead of the actual master image attachment. Do not ask every session to attach all twelve concept images. Use optional references selectively.

### 4.2 Assign account roles deliberately

Recommended operating model:

- **Lead generation account:** produces the first candidate for a specific asset. Prefer using the same account/model/interface for a coherent batch when its outputs meet the quality bar.
- **Independent review account:** critiques the candidate against the written brief and master, identifies semantic/visual defects, and proposes bounded corrections. It should not casually redesign or approve the candidate.
- **Reserve generation account:** used only when the lead account cannot meet the brief or a specific candidate requires a fresh approach. Supply exactly the same approved packet and reference inputs.

If several accounts are used for parallel work, assign distinct assets to them only after the visual briefs are approved. Do not let them invent separate palettes, lettering systems, paper treatments, brand treatments or page grids.

### 4.3 Generate one asset at a time

For each asset:
1. Start a clean generation session.
2. Attach the actual DNAI-002 master PNG and confirm it is visible.
3. Provide only the approved target brief plus required supporting material.
4. Ask for one coherent candidate, not a collage of alternatives or a new style exploration.
5. Inspect wording, spelling, semantic relationships and composition.
6. Compare at full resolution, intended reading size and thumbnail.
7. Record defects and request a bounded revision without changing unrelated successful elements.
8. Keep the candidate outside `assets/` until the author explicitly accepts it.
9. On acceptance, upload under the canonical filename, preserve earlier versions and reconcile the blueprint/register/page references.

A useful initial calibration is to have two accounts produce candidates for the same first publication asset only if a genuine comparison is needed. Select the stronger production route, then keep the rest of the batch consistent. Do not routinely double-generate every asset; it creates review burden and visual inconsistency risk.

### 4.4 Distinguish concept-note artwork from book-wide publication artwork

The twelve existing concept notes already establish the concept-page visual language. New Part-level assets (cover, nine-Part map, Part 1 coverage map, how-to-use orientation, recap and Part 2 preview) have different communication jobs. They should share the book's paper, linework, lettering, restrained palette and hand-drawn character, but they should not be forced into the exact same composition or visual density as a concept note.

The five Pass 07 briefs remain drafts until reviewed/approved. The how-to-use page may be a layout/text page rather than a separate standalone illustration; do not generate an image merely because it appears in the inventory. Pass 09 must settle which surfaces genuinely need artwork and the applicable output specifications.

### 4.5 Acceptance and file handling

- The generation account must not self-certify its own candidate.
- An independent reviewer can identify issues but cannot override the author's final decision.
- The candidate must pass the blocking checks and weighted rubric in `VISUAL_ACCEPTANCE_RUBRIC.md`.
- If the master or candidate pixels cannot be inspected, classify the review as NOT REVIEWABLE; do not invent a score.
- Keep evaluation candidates in the designated evaluation/pilot location with an explicit candidate filename.
- Only the author-approved final PNG enters `assets/`.
- Never overwrite an approved file; increment the version and preserve history.
- Record the actual account/model/interface only if known; do not invent provenance.

### 4.6 Suggested batch order after the production gate

Subject to Pass 09 production specifications and author approval of briefs:

1. **Calibration asset:** Part 1 coverage map (small, clearly bounded scope).
2. **Orientation asset:** Nine-Part series map.
3. **Reader-method asset:** How-to-use treatment, after deciding whether a visual is actually needed.
4. **Synthesis asset:** Part 1 recap visual.
5. **Transition asset:** Part 2 preview visual.
6. **Cover:** finalise after trim, orientation, binding/digital format, title/subtitle and publication metadata decisions.

This order lets the interior visual system and publication format inform the cover rather than designing the cover against unresolved specifications. It is a proposed sequence, not an authorised generation release.

## 5. Changes made

- Root README: clarified canonical ownership and historical-evidence role.
- Book Development Roadmap: corrected current Part 1 status header and recorded this reconciliation.
- Book Page Register: clarified draft-vs-canonical narration relationship and page-source creation rule.
- Topic template: updated reference-lock example to v1.2.
- Context Handoff: added current checkpoint and cross-account production protocol.
- Added this report under `pilot/`.

No concept blueprint, published reader-page copy, selected artwork, artwork binary, approval status, page architecture or print specification was changed. No empty directories were created. No image was generated, promoted or approved.

## 6. Validation and limitations

- All five modified existing documents were fetched from the live default branch before editing and updated using their current blob SHAs.
- The report and modified documents must be re-fetched after commit to confirm content and links.
- Run/recheck the repository integrity workflow after the final commit. The validator does not test semantic source-of-truth correctness, artwork appearance, print legibility or publication quality.
- No fresh pixel-level review of the twelve selected Part 1 images was performed in this pass.

## 7. Next gate

The next Part 1 programme item is **Pass 09 — Physical and Digital Production Specification**. It should verify image dimensions and practical legibility at candidate print sizes, compare portrait/landscape options without cropping or stretching existing 16:9 artwork, define the digital PDF experience, distinguish verified vendor constraints from assumptions, and recommend a provisional production specification.

At the end of Pass 09, present the exact proposed artwork batch, final approved briefs, mandatory/optional reference manifest and acceptance gates for author authorisation. This report does not itself release artwork generation.

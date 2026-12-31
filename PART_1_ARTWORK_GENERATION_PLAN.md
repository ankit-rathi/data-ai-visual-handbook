# Part 1 — Remaining Artwork Generation Plan

**Book:** The Visual Handbook of Data & AI  
**Brand:** FROM DATA TO DECISIONS  
**Author:** Ankit Rathi  
**Date:** 31 December 2026  
**Status:** Recommended production order; individual briefs and final page specifications remain subject to the existing author-review process.

## Purpose

This guide identifies the remaining Part 1 publication artwork, recommends a practical generation order, and provides a lightweight cross-account workflow. It does not reopen or replace the twelve existing selected concept-note images.

## Recommended generation order

Generate one asset at a time, review it, and use the accepted result as additional context for the next asset where useful.

| Order | Asset | Repository ID | Reader purpose | Generation guidance |
|---:|---|---|---|---|
| 1 | Part 1 coverage map | BM-PART1-01 | Show the twelve concepts grouped into the four learning movements and explain the Part's learning journey. | First calibration asset: it tests whether the shared visual language works for a larger, book-level composition. Keep all twelve concepts legible without turning the page into twelve miniature lessons. |
| 2 | Nine-Part series map | BM-FRONT-10 | Show the complete nine-Part journey and locate Part 1 within it. | Make the nine Parts and their progression clear. Do not turn it into the detailed Part 1 concept map or a detailed curriculum for later Parts. |
| 3 | How-to-use orientation visual (optional) | BM-FRONT-06 | Explain how readers use the plain-language narration and sketch note together. | Start with a clean, text-led orientation page. Generate a small supporting diagram only if it genuinely clarifies the reading method. Do not force a standalone illustration. |
| 4 | Part 1 recap visual | BM-PART1-02 | Consolidate the central mental model and essential distinctions developed across Part 1. | Synthesis, not a second contents page and not twelve miniature lessons. Preserve distinctions and avoid implying a simplistic or deterministic data-to-knowledge pipeline. |
| 5 | Part 2 preview visual | BM-PART1-03 | Create a motivating bridge from Part 1 to the next question: how computers represent, store and process data. | Show the transition without teaching binary, hardware, storage architecture or programming as Part 1 content. |
| 6 | Part 1 front cover | BM-COVER-01 | Establish publication identity, title, author and the visual promise of Part 1. | Generate last, after Pass 09 settles the physical/digital format and Pass 10 confirms the full book structure, cover text and production requirements. The existing cover exploration is not approved and must not be treated as a master. |

The first five are the planned Part-level visual assets; the how-to-use visual is conditional. The cover is deliberately last because its dimensions, title treatment, bleed, spine and back-cover requirements depend on production decisions.

## Why this order

1. **Calibrate with the Part 1 map.** It is important, but less commercially and technically constrained than a cover. It tests the visual identity in a larger composition.
2. **Extend to the whole-series map.** Once the first asset establishes the visual treatment, reuse the same visual language while serving a different reader question.
3. **Keep orientation simple.** A text-led page may be clearer and more economical than another illustration.
4. **Create synthesis and transition.** The recap and preview are easier to design once the maps establish the reader's overall journey.
5. **Design the cover after format decisions.** Avoid rework caused by trim, orientation, binding, spine width, bleed or final publication metadata.

## Briefs and source material

The five draft visual briefs and how-to-use guidance are in [Part 1 Pass 07 — Artwork and Visual Teaching Audit](pilot/PART_1_PASS_07_ARTWORK_AND_VISUAL_TEACHING_AUDIT.md). The corresponding draft content and narration are in [Part 1 Pass 06 — Narration and Page Blueprint Drafts](pilot/PART_1_PASS_06_NARRATION_AND_PAGE_BLUEPRINT_DRAFTS.md).

Use these canonical sources rather than copying large amounts of project text into every chat:

- [Part 1 Publication Charter](PART_1_PUBLICATION_CHARTER.md)
- [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md)
- [Project Bible](PROJECT_BIBLE.md)
- [Visual Reference Standard](VISUAL_REFERENCE_STANDARD.md)
- [Visual Generation Prompt](templates/VISUAL_NOTE_PROMPT.md)
- [Part 1 Pass 07 briefs](pilot/PART_1_PASS_07_ARTWORK_AND_VISUAL_TEACHING_AUDIT.md)
- [Part 1 Pass 06 draft content](pilot/PART_1_PASS_06_NARRATION_AND_PAGE_BLUEPRINT_DRAFTS.md)

## Master visual reference

Use the actual approved DNAI-002 master PNG as the single required image reference:

- **Master:** DNAI-002 — Observation and Measurement
- **Path:** `assets/observation-and-measurement-v02.png`
- **Immutable commit:** `a2ad8facc687ca5826ad94e05d26596d68bfe69a`
- **Git blob SHA-1:** `af71f4889f0915c73d85a17c76d7fa67677f65d5`
- **Raw image:** https://raw.githubusercontent.com/ankit-rathi/data-ai-visual-handbook/a2ad8facc687ca5826ad94e05d26596d68bfe69a/assets/observation-and-measurement-v02.png

Download that exact PNG and attach it to the image-generation session. A link in the prompt is not a substitute for attaching the image. The other account can refer to the GitHub repository for the asset-specific brief and content; additional image references are optional, not routine requirements.

The master establishes shared visual character, not a composition to copy. Part-level assets have different communication jobs from concept notes, so do not force the exact layout or density of DNAI-002 onto a map, recap, preview or cover.

## Lightweight cross-account workflow

1. Open the reusable prompt at [PART_1_ARTWORK_GENERATION_PROMPT.md](templates/PART_1_ARTWORK_GENERATION_PROMPT.md).
2. Fill in the target asset ID, name and brief location from the table above.
3. Attach the actual DNAI-002 master PNG.
4. Ask the account to read the relevant brief and draft content from GitHub, then generate one candidate.
5. Review the candidate for meaning, spelling, beginner clarity and recognisable visual consistency. Ask for a revision only when a material issue exists.
6. Keep the candidate outside `assets/` until the author accepts it. After acceptance, upload it with a descriptive versioned filename and update the relevant register/source references.

No numerical score, mandatory neighbour-image bundle or repeated formal review cycle is required for these Part-level assets. A concise author review is sufficient. The author makes the final acceptance decision.

## Production and status cautions

- The Pass 07 visual briefs are drafts, not automatically approved final prompts. Check the relevant brief before generating; resolve only material ambiguity.
- The Pass 08 facing-spread recommendation remains awaiting author approval.
- Final page orientation, trim, binding, paper, print dimensions and export constraints remain open pending Pass 09.
- The first five Part-level assets may be explored as design candidates, but do not claim final print dimensions or publication readiness before Pass 09.
- Do not regenerate, replace or alter the twelve existing selected concept-note images as part of this batch.
- Do not promote a candidate into `assets/` or change a publication status without author approval.
- This guide records a recommended order; it does not itself approve the artwork briefs or authorise publication.

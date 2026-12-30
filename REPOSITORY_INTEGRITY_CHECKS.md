# Repository Integrity Checks

**Purpose:** catch preventable repository and publication-reference errors early, using only the Python standard library.

## Run locally

From the repository root:

```bash
python scripts/check_repository_integrity.py
```

A successful run exits with code 0 and prints `RESULT: PASS`. Any blocking structural issue prints a file-specific error and exits with code 1.

## What is checked

1. **Knowledge inventory:** exactly 132 topic blueprint files, canonical `DNAI-NNN-slug.md` names, unique IDs and a complete 001–132 ID set.
2. **Reader-page identity:** page filename convention, required frontmatter, unique topic IDs, matching topic blueprint, and agreement between frontmatter title and page heading.
3. **Publication state:** only supported page states; published pages must be author-approved and include one selected visual note; placeholders and blocked pages must not embed/select artwork.
4. **Selected artwork reconciliation:** frontmatter image, embedded image and the selected-artwork table in `assets/README.md` must agree. Selected files must exist directly in `assets/`, not in the archive or candidate/evaluation locations.
5. **PNG technical floor:** selected files must be readable PNGs, at least 1280×720 and approximately 16:9.
6. **Reader navigation and local links:** local targets in reader pages must exist; every published page links to the canonical Table of Contents and to its nearest available published previous/next reader page.
7. **Active asset naming:** root-level PNGs use lowercase `<topic-slug>-vNN.png` names and do not use DNAI-prefixed or candidate/evaluation filenames.

The archive is deliberately excluded from active-asset naming and publication checks because it preserves historical versions and known exceptions.

## What is not automated

The script does **not** assess image aesthetics, visual-reference fidelity, OCR/spelling inside PNGs, concept correctness, beginner comprehension, source accuracy, author approval beyond the recorded page metadata, or print readiness. Those remain governed by the topic/editorial review and [Visual Acceptance Rubric](VISUAL_ACCEPTANCE_RUBRIC.md). A passing structural check is not a publication-quality certification.

## Automation

GitHub Actions runs the same command on pushes to `main`, pull requests and manual workflow dispatch. The workflow requires no third-party Python packages, secrets or write permissions. Fix the underlying source/register/page mismatch rather than weakening a check to obtain a green run.

## Known policy boundaries

- `DNAI-018` and `DNAI-112` remain blocked; their swapped v01 binaries are preserved and are not eligible for page selection.
- `DNAI-054` and `DNAI-064` remain author-approved v01 assets with targeted v02 corrections outstanding; they are not published-page selections.
- A future change to the expected concept count, page-state vocabulary, image dimensions or register format must update the validator and this guide together, with an explicit review.

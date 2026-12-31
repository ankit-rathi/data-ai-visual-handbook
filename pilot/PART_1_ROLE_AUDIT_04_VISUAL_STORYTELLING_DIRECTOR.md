# Part 1 — Visual Storytelling Director Audit

**Role Audit 04**  
**Date:** 31 December 2026  
**Scope:** Twelve selected concept-note artworks (DNAI-001–012), three distinct Part-level artworks, their reader-page placement, and the governing visual identity/reference/acceptance standards.  
**Status:** **REPOSITORY-LEVEL VISUAL STORYTELLING AUDIT COMPLETE; IMAGE-LEVEL ACCEPTANCE NOT REVIEWABLE.**  
**Author approval:** All existing author approvals and selections remain unchanged. No new image approval is made by this report.

## 1. Executive judgement

The Part 1 artwork system is structurally coherent and has a clear visual-governance framework. The twelve concept-note assets are present, selected, consistently sized and referenced by their reader pages. The three unique Part-level artworks are also present and consistently sized with one another. The Part 1 recap intentionally reuses the coverage-map artwork; it is not a fourth unique image.

However, the central task of a Visual Storytelling Director—looking at the actual images and judging what the reader sees—could not be completed. The GitHub connector successfully returned the PNG binaries as base64 text and exposed their dimensions and Git blob identifiers, but the available image-rendering path failed even for a single image. The images were not rendered for visual inspection in this session. The DNAI-002 master could not be viewed side by side with the selected artworks.

Under the repository's own Visual Acceptance and Drift-Control Rubric, a candidate whose pixels or master cannot be inspected must be **NOT REVIEWABLE**. It would be misleading to assign visual scores, claim brand consistency, certify spelling, assess visual teaching, or say the artwork is publication-ready based on filenames, dimensions, binary hashes or earlier author approval.

**Two distinct conclusions therefore apply:**

- **Repository and visual-system design:** PASS WITH FOLLOW-UP CHECKS. Asset inventory, placement and common dimensions reconcile; the concept-specific storytelling responsibilities and review criteria are sufficiently defined.
- **Actual image-level storytelling and acceptance:** NOT REVIEWABLE for all fifteen unique images in scope. Existing author approvals are preserved, not revoked; this audit makes no fresh visual acceptance decision.

No image was generated, edited, replaced, renamed, selected, promoted or released. No reader page or publication status was changed.

## 2. Evidence reviewed and method

Reviewed live repository sources on `main`:
- `assets/README.md` and `assets/FOUNDATIONAL_REFERENCE_SET.md`;
- all twelve selected Part 1 PNG binaries via GitHub's base64 file retrieval, including their Git blob SHA-1 and PNG IHDR dimensions;
- the three unique Part-level PNG binaries in `book-pages/`;
- the four Part-level reader-page sources: nine-Part journey, Part 1 coverage map, Part 1 recap and Part 2 preview;
- Pass 07's concept-specific visual teaching responsibilities and image-level watchpoints;
- Role Audit 03's learner-facing concerns;
- `VISUAL_ACCEPTANCE_RUBRIC.md`, `VISUAL_REFERENCE_STANDARD.md`, `PROJECT_BIBLE.md`, `PART_1_ARTWORK_GENERATION_PLAN.md` and the reusable generation prompt.

The review checked asset identity, selected-version/page-reference reconciliation, PNG dimensions/aspect ratios, reader-sequence role, intended storytelling responsibility, style-governance requirements and unresolved visual evidence.

### 2.1 Mandatory visual evidence unavailable

The following required checks could not be carried out:
- side-by-side comparison of each concept note with the actual DNAI-002 master;
- full-resolution inspection for exact text, spelling, symbols, arrows, units, clipping and diagram semantics;
- normal-page-size inspection for hierarchy, readability, balance and density;
- thumbnail inspection for immediate concept recognition;
- direct review of the three Part-level images for titles, labels, sequence, composition, visual hierarchy and legibility;
- print-size, safe-margin, contrast and reproduction assessment.

The binary files were retrieved, but no image was visually rendered. The tool failure is not evidence of an image defect. Equally, metadata is not evidence of image quality.

### 2.2 What the binary evidence establishes

The twelve selected concept-note PNGs all report **1672 × 941 px**, approximately 16:9. The three unique Part-level PNGs all report **1536 × 1024 px**, 3:2 landscape.

This establishes consistent source dimensions within each family. It does not establish visual consistency, effective resolution at a chosen trim size, print DPI, legibility, safe margins or suitability for a particular page layout. Those depend on the actual design and final physical dimensions.

## 3. Asset and placement reconciliation

### 3.1 Twelve concept-note artworks

The live asset register identifies these selected versions, and the retrieved binary paths match the canonical filenames:

| Concept | Selected image | PNG dimensions | Git blob SHA-1 | Visual result |
|---|---|---:|---|---|
| DNAI-001 — Reality, Events and Observations | `assets/reality-events-and-observations-v04.png` | 1672 × 941 | `47e2282925c3b2c06036c614e2cd499d7085f342` | NOT REVIEWABLE |
| DNAI-002 — Observation and Measurement | `assets/observation-and-measurement-v02.png` | 1672 × 941 | `af71f4889f0915c73d85a17c76d7fa67677f65d5` | NOT REVIEWABLE |
| DNAI-003 — Entities, Attributes and Relationships | `assets/entities-attributes-and-relationships-v03.png` | 1672 × 941 | `a266d130450913705f9fdbaf333f783d4ae2ffea` | NOT REVIEWABLE |
| DNAI-004 — Data | `assets/data-v02.png` | 1672 × 941 | `b9b79906c56ff3bcee3e5d8e9137f151df773182` | NOT REVIEWABLE |
| DNAI-005 — Information | `assets/information-v03.png` | 1672 × 941 | `c75dc1fce464932e80740d8361d7c2a9b74eaec9` | NOT REVIEWABLE |
| DNAI-006 — Context and Meaning | `assets/context-and-meaning-v03.png` | 1672 × 941 | `6ae137a8e3f06cce8e1bf1d36b1a0f3eb3d0035b` | NOT REVIEWABLE |
| DNAI-007 — Knowledge | `assets/knowledge-v03.png` | 1672 × 941 | `4d2884d8ffa2c1748c5f7c565e1967811a2a9245` | NOT REVIEWABLE |
| DNAI-008 — Data Types, Values and Units | `assets/data-types-values-and-units-v03.png` | 1672 × 941 | `ad9188f3a9e1127f34644f0587c2d25bb1cca3c9` | NOT REVIEWABLE |
| DNAI-009 — Representation, Formats and Encoding | `assets/representation-formats-and-encoding-v02.png` | 1672 × 941 | `49da0b54c5b0d14b7d3302bc7a3970a25ff4d917` | NOT REVIEWABLE |
| DNAI-010 — Structured, Semi-Structured and Unstructured Data | `assets/structured-semi-structured-and-unstructured-data-v02.png` | 1672 × 941 | `b8ba05a149cac8dc5a4a6a2a261d5a445a0f1cea` | NOT REVIEWABLE |
| DNAI-011 — Metadata | `assets/metadata-v02.png` | 1672 × 941 | `1d7d4e6e32cf11421463c50d3570395a1fb01903` | NOT REVIEWABLE |
| DNAI-012 — Schemas, Semantics and Vocabularies | `assets/schemas-semantics-and-vocabularies-v01.png` | 1672 × 941 | `f2e42f06c01ce109663ba5dfc38751e614d7d8dd` | NOT REVIEWABLE |

All twelve image references are represented in the current selected-artwork register. Earlier versions remain preserved. DNAI-002 remains the primary master at its locked path and hash. The master hash matches the reference standard's recorded Git blob SHA-1; it is not a SHA-256 checksum.

### 3.2 Three unique Part-level artworks

| Reader role | Asset | PNG dimensions | Git blob SHA-1 | Visual result |
|---|---|---:|---|---|
| Nine-Part Journey | `book-pages/nine-part-series-map-v01.png` | 1536 × 1024 | `b4de44c63202a13619519246207119b902d02e83` | NOT REVIEWABLE |
| Part 1 Coverage Map | `book-pages/part-1-coverage-map-v01.png` | 1536 × 1024 | `5c86b1d5dadcf98226e455bfec6b5ebc618eba9d` | NOT REVIEWABLE |
| Part 2 Preview | `book-pages/part-2-preview-v01.png` | 1536 × 1024 | `eaab7c02bc2e4fc349b53a66d03a24df074fe37f` | NOT REVIEWABLE |

The reader-page frontmatter and embedded image references point to these assets. Their current repository metadata records them as author-approved. That existing status is preserved; this pass cannot independently certify the visible content.

### 3.3 Recap reuse and orientation

- `book-pages/015-part-1-recap.md` intentionally reuses `part-1-coverage-map-v01.png`. There is no separate recap image to inspect or commission in this pass.
- The how-to-use orientation is currently text-led; no separate illustration is registered as part of the three-image set.
- The cover exploration is outside this pass's fifteen-image reader-sequence scope and remains unapproved. Cover inspection and approval belong after the production-format decisions.

## 4. Visual storytelling assessment by concept

The following are **image-review criteria and risk hypotheses**, not findings about what the unseen images actually contain. They preserve the concept-specific responsibilities already defined in Pass 07 and make the later visual inspection actionable.

| Concept | The image must make visually clear | Critical storytelling failure to check for when pixels are available |
|---|---|---|
| **DNAI-001 — Reality, Events and Observations** | World, events and selective observation are related but distinct. | Suggesting that observation creates reality, or that every event is observed. |
| **DNAI-002 — Observation and Measurement** | Observation is broader than measurement; measurement uses a defined method to obtain a value for a selected attribute/quantity. | Treating all observations as measurements, or showing a misleading scale, unit, baseline or comparison. This is the primary style master and must be viewed alongside every concept note. |
| **DNAI-003 — Entities, Attributes and Relationships** | Things/concepts, their characteristics and the connections between them. | Attaching an attribute to the wrong entity or drawing a relationship between the wrong things; making it look like a database-schema tutorial. |
| **DNAI-004 — Data** | Data as a recorded representation of selected aspects, distinct from the reality or event represented. | Equating data only with numbers/tables, or making the record appear to be the event itself. |
| **DNAI-005 — Information** | Interpretation of recorded data in relation to a question or purpose. | Depicting information as automatically true, merely “more data”, or an unexplained transformation without a question. |
| **DNAI-006 — Context and Meaning** | The same expression/value can be understood differently in genuinely different circumstances. | Changing the expression between examples, or implying context permits arbitrary interpretation. |
| **DNAI-007 — Knowledge** | Understanding develops by connecting information with evidence, experience and prior understanding, and can be revised. | A deterministic conveyor belt from data to knowledge, a certainty symbol, or a universal plant-care rule. |
| **DNAI-008 — Data Types, Values and Units** | Type, particular value and unit answer different questions; not every value has a physical unit. | Incorrectly assigning the unit as a type/value, or implying every data value has a unit. |
| **DNAI-009 — Representation, Formats and Encoding** | Content, representation, format and encoding are related but distinct. | Using the three terms as synonyms; changing the underlying date/content across examples; confusing the rule with the expression produced by the rule. |
| **DNAI-010 — Structured, Semi-Structured and Unstructured Data** | Different forms/degrees of organisation, preferably applied to comparable content. | Making the categories appear to describe quality, usefulness or meaning; implying rigid universal boundaries. |
| **DNAI-011 — Metadata** | A resource/content and information describing that resource. | Making metadata appear to prove truth, provenance or accuracy, or confusing descriptive annotations with the resource itself. |
| **DNAI-012 — Schemas, Semantics and Vocabularies** | Expected structure, intended meaning and shared terms are separate but related agreements. | Collapsing all three into a generic “standard”, or using the same field label as proof of identical meaning. |

## 5. Visual identity and cross-page storytelling criteria

The project has an appropriately clear hierarchy of visual authority:

1. Approved concept blueprint determines the teaching meaning and scope.
2. DNAI-002 determines the shared visual language.
3. Optional approved neighbours support continuity only.
4. The concept-specific brief determines the composition required to teach the concept.

The intended shared identity is an educator's notebook: warm paper, natural pencil/fineliner linework, confident hand lettering, clear hierarchy, restrained harmonious colour, meaningful illustration, intentional whitespace and an adult, approachable teaching character. The primary goal is **recognisable family resemblance, not identical layouts**.

The eventual pixel review must establish whether each image:
- uses the exact brand `FROM DATA TO DECISIONS` and exact concept title;
- avoids DNAI IDs, Part labels, sequence/page numbers and repository metadata on the artwork;
- maintains natural linework, paper, palette, lettering and illustration consistent with the locked master;
- has one dominant teaching idea and a natural reading path;
- uses diagrams, panels or callouts only where the concept requires them;
- is neither crowded nor artificially sparse;
- keeps labels, arrows, values, units and relationships semantically correct;
- is legible at the intended reading size and recognisable as a concept note at thumbnail size;
- preserves safe margins and is not clipped.

The concept pages should not be forced into one identical composition. DNAI-003 may need relationship structure; DNAI-005/006 may need contrast; DNAI-008/009/012 may need carefully differentiated categories; DNAI-010 may need comparable representations. Composition should serve the concept while retaining the common visual language.

## 6. Part-level visual storytelling risks

The three Part-level assets have different communication jobs from the twelve concept notes. They should share the publication's visual family, but should not be forced into the concept-note composition or density.

### 6.1 Nine-Part Journey — series orientation

When inspectable, verify:
- all nine canonical Parts are present, correctly titled and ordered;
- Part 1 is unmistakably identified as the reader's current starting point;
- the route communicates an overall journey without implying every topic is a strict prerequisite of every later topic;
- labels remain readable at the actual page size and do not become nine miniature infographics;
- the map is a quick orientation, not a second detailed contents page.

### 6.2 Part 1 Coverage Map — scope and learning movements

When inspectable, verify:
- all four learning movements are represented in the correct order;
- the twelve concepts are grouped correctly and their titles/sequence match the canonical architecture;
- the map shows progression without implying an automatic or deterministic data-to-knowledge pipeline;
- the distinction between the world, selected observation and recording is preserved;
- the amount of text remains readable and the map works as an orientation rather than a compressed contents list.

### 6.3 Part 2 Preview — forward bridge

When inspectable, verify:
- the image clearly signals the move from understanding data to understanding computers and software;
- it does not prematurely teach Part 2's technical content;
- it avoids generic “AI” imagery that misrepresents Part 2's scope;
- any text is exact and consistent with the canonical Part 2 title;
- the final question creates curiosity without adding unsupported claims.

### 6.4 Recap reuse

The recap's reuse of the coverage-map image is not, by itself, a visual defect. It is an intentional reuse of one author-approved asset. The instructional risk identified in Role Audit 03 remains: if the same map appears unchanged, the recap narration and surrounding design must create a distinct synthesis/retrieval task. Do not generate duplicate recap artwork simply to avoid reuse. Reconsider only if a reader test or later layout proof demonstrates genuine confusion.

## 7. Image-family dimensions and production implications

| Family | Count | Source dimensions | Aspect ratio | Production implication |
|---|---:|---:|---:|---|
| Concept notes | 12 | 1672 × 941 px | ~1.778:1 | Consistent 16:9 landscape family. Preserve full frame; do not crop or stretch. |
| Part-level maps/preview | 3 | 1536 × 1024 px | 1.5:1 | Consistent 3:2 landscape family, distinct from the concept-note family. Design the page to accommodate the full frame. |

The three Part-level images do not need to be forced to 16:9 merely because the concept notes are 16:9. Their broader map/orientation purposes differ. However, Pass 09 must test how both image families sit on the chosen trim/page dimensions. No physical-size, DPI, safe-area or print-legibility conclusion can be made from pixel dimensions alone.

## 8. Prioritised findings and actions

| ID | Priority | Finding / action | Owner / gate |
|---|---|---|---|
| VSD-04-01 | **Blocking for image acceptance** | Obtain a usable visual-inspection route for the actual fifteen PNGs and the locked DNAI-002 master. | Before any image-level score or acceptance recommendation. |
| VSD-04-02 | **High** | Inspect all twelve concept notes at full resolution, normal page size and thumbnail against DNAI-002; record exact text, semantics, identity, hierarchy and legibility. | Visual review evidence. |
| VSD-04-03 | **High** | Inspect the nine-Part map for canonical titles/order and Part 1 highlighting; inspect the coverage map for all four movements/twelve concepts; inspect the Part 2 preview for a correct, restrained bridge. | Part-level artwork review. |
| VSD-04-04 | **High** | Preserve the distinct 16:9 concept-note and 3:2 Part-level image families in layout; test both at proposed physical page size. | Pass 09 production specification. |
| VSD-04-05 | Medium | Test whether the reused coverage map plus recap narration gives readers a genuinely different synthesis experience. | Editorial integration / novice-reader test. |
| VSD-04-06 | Medium | Confirm exact brand/title text, prohibited metadata, safe margins, no clipping and legibility across all artwork. | Pixel-level QA and production proof. |
| VSD-04-07 | Medium | Keep the cover exploration outside the approved reader sequence; inspect and decide its status only after production format/cover specifications are known. | Pass 09/10 and author approval. |

## 9. Acceptance disposition

The governing rubric requires actual candidate and master inspection at full resolution, normal page size and thumbnail. Since those views were not available:

- **All twelve concept-note images: NOT REVIEWABLE for fresh visual acceptance.**
- **All three unique Part-level images: NOT REVIEWABLE for visual acceptance.**
- **DNAI-002 master comparison: NOT REVIEWABLE in this session.**
- **No weighted scores assigned.**
- **No APPROVE / MINOR CORRECTION / REVISE / REJECT recommendation assigned.**
- **Existing author-approved status and selected versions remain intact.**

This is not a rejection or a claim that the images are defective. It is an evidence limitation. It also does not convert earlier author approval into a new independent quality certification.

## 10. Repository changes and preservation

This pass adds only its audit record and updates the live progress/handoff summaries. It does not change:
- any PNG binary, filename, path, version or Git blob;
- any selected-artwork register entry or author approval;
- any reader-page image reference or page content;
- any concept blueprint or visual brief;
- the DNAI-002 reference lock, visual prompt or acceptance rubric;
- any publication status, layout decision or production specification.

No new dashboard, approval register, asset folder or duplicate visual standard is created.

## 11. Exit decision

**Role Audit 04 — Visual Storytelling Director: COMPLETE AS A REPOSITORY-LEVEL AUDIT; IMAGE-LEVEL REVIEW REMAINS NOT REVIEWABLE.**

The project has a coherent visual-governance system, reconciled artwork inventory and explicit concept-specific storytelling criteria. The actual images cannot yet be certified for visual storytelling, style fidelity, spelling, legibility or print use because the pixels were not visually inspected. The next step for this role is evidence acquisition—not regeneration or silent replacement.

**Next role:** Role Audit 05 — Developmental / Copy Editor. This can proceed as a separate textual role if requested, but it must not treat unreviewed image text as verified. The outstanding image-level checks should be completed when the fifteen PNGs and DNAI-002 master can be supplied in a directly viewable form. Pass 09 physical/digital production specification remains a separate workstream and must test both image aspect-ratio families at actual proposed page size.

The author retains final authority over every artwork and publication decision.

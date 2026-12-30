# Visual Reference Standard

**Project:** The Visual Handbook of Data & AI  
**Status:** Operational control approved for implementation; primary master image selected by author; register locked for implementation.  
**Version:** VISUAL-REFERENCE-LOCK v1.2  
**Applies to:** Every new or revised concept visual note, regardless of image model, ChatGPT account, chat, operator or generation interface.  
**Relationship:** Supplements, and does not replace, VISUAL-IDENTITY v1.1 and VISUAL-PROMPT v1.3.

## 1. Purpose and governing rule

Text instructions describe the intended style but do not transmit the visual evidence needed to reproduce it. A prompt, repository URL, filename, written description or statement that an image exists in GitHub is **not** proof that the image generator has seen it.

**The generator must receive the actual locked DNAI-002 master PNG as a visual input in the generation session.** If the master is not attached or otherwise explicitly supplied to the image model as an image reference, generation must stop. Neighbouring approved images are optional supporting references, not routine prerequisites. Do not substitute a textual description for the mandatory master or claim that a linked image was visually supplied.

The priority is:

1. The approved topic blueprint determines **what the page teaches**.
2. The locked master reference determines **the shared visual language**.
3. Approved neighbouring pages help maintain **local sequence continuity**.
4. The concept-specific visual brief determines **the composition needed to teach this concept**.

The master is a style reference, not a composition template. Do not copy its subject, diagram, labels, layout or story.

## 2. Master reference register

**Current status: FOUNDATIONAL REFERENCE SET v1.0 ESTABLISHED; PRIMARY MASTER ANCHOR LOCKED BY AUTHOR.** The seven author-supplied images for DNAI-001–007 form the canonical foundational reference corpus. They are approved reference exemplars, not seven interchangeable master authorities. DNAI-002 is the author-selected primary style anchor. DNAI-008 v02 remains approved artwork and is preserved, but is not automatically the master.

The author selected DNAI-002 — Observation and Measurement as the primary master because it best represents the original educator's-notebook identity. This author decision is the controlling selection; the remaining six images stay as approved secondary corpus exemplars, not competing master authorities. The selection should favour the image that best expresses the intended educator's-notebook identity across:
- natural, confident hand-lettering and clear hierarchy;
- organic pencil/fineliner drawing and line-weight variation;
- warm paper appearance and restrained, harmonious colour;
- meaningful illustration rather than decorative icon collections;
- relaxed, intentional whitespace and a natural reading path;
- coherent brand/title treatment;
- an adult, approachable teaching page rather than a corporate infographic, slide or rigid card layout.

Do not choose solely because an image is the newest, most polished, most colourful or most information-dense.

| Field | Locked value |
|---|---|
| Reference standard | VISUAL-REFERENCE-LOCK v1.2 |
| Master concept | DNAI-002 — Observation and Measurement |
| Master asset path | `assets/observation-and-measurement-v02.png` |
| Immutable Git commit | `a2ad8facc687ca5826ad94e05d26596d68bfe69a` |
| Git blob SHA (SHA-1) | `af71f4889f0915c73d85a17c76d7fa67677f65d5` |
| Approval / lock date | 30 December 2026 |

Once selected, record the exact asset path, concept ID, version, immutable Git commit URL and Git blob SHA. Add a SHA-256 checksum only after calculating it from the actual PNG bytes; never relabel a Git blob SHA as SHA-256. Do not silently replace the master. A master change requires explicit author approval, a new reference-lock version, a short rationale and an impact review of active prompts and in-flight candidates.


### Foundational reference set — v1.0

The following seven images are the canonical foundational visual reference set. Their active filenames are descriptive and versioned; the original DNAI-prefixed upload paths are retained only as provenance in [the archive register](assets/archive/README.md). The Git blob SHA is recorded as a content-integrity identifier (Git object SHA-1, not a SHA-256 checksum).

| Concept | Active reference asset | Git blob SHA |
|---|---|---|
| DNAI-001 — Reality, Events and Observations | `assets/reality-events-and-observations-v04.png` | `47e2282925c3b2c06036c614e2cd499d7085f342` |
| DNAI-002 — Observation and Measurement | `assets/observation-and-measurement-v02.png` | `af71f4889f0915c73d85a17c76d7fa67677f65d5` |
| DNAI-003 — Entities, Attributes and Relationships | `assets/entities-attributes-and-relationships-v03.png` | `a266d130450913705f9fdbaf333f783d4ae2ffea` |
| DNAI-004 — Data | `assets/data-v02.png` | `b9b79906c56ff3bcee3e5d8e9137f151df773182` |
| DNAI-005 — Information | `assets/information-v03.png` | `c75dc1fce464932e80740d8361d7c2a9b74eaec9` |
| DNAI-006 — Context and Meaning | `assets/context-and-meaning-v03.png` | `6ae137a8e3f06cce8e1bf1d36b1a0f3eb3d0035b` |
| DNAI-007 — Knowledge | `assets/knowledge-v03.png` | `4d2884d8ffa2c1748c5f7c565e1967811a2a9245` |

The seven-image set provides a comparative style corpus for auditing consistency. DNAI-002 is the sole primary style anchor; the other six are secondary exemplars. The locked DNAI-002 master is the only routinely mandatory image input. Attach a neighbouring approved image only when it adds concrete value—for example, a deliberately continued visual motif, a shared multi-page diagram or an explicit cross-page visual sequence. Add at most one further exemplar when a specific visual characteristic needs reinforcement. Avoid reference overload. The primary anchor is DNAI-002, locked by explicit author selection on 30 December 2026.

## 3. Reference inputs for each generation

1. **Master style reference — mandatory.** Supply the exact locked DNAI-002 PNG as an actual image input. It establishes the shared paper, lettering, line quality, palette, illustration character, brand treatment, whitespace and educator's-notebook feel. If it is not visible to the generator, generation is blocked.
2. **Previous and next concept images — optional.** They can help with sequence continuity, but are not routine prerequisites—even when approved artwork exists. Do not delay a concept merely because a neighbouring PNG is unavailable or has not yet been generated.
3. **Additional exemplar — optional and selective.** Use only when a concept-specific visual challenge genuinely benefits from another approved page. State why it is included.

Use currently selected author-approved images when choosing optional neighbours or exemplars, not arbitrary historical versions, evaluation candidates, rejected drafts or unapproved artwork. If a neighbouring image is not supplied, use the approved target blueprint, related written briefs and canonical learning order to preserve sequence and concept boundaries. Record it as **not supplied**; do not invent or claim to have inspected its appearance.

**Conditional exception:** If the approved target brief explicitly requires an exact visual continuation across pages—such as a shared diagram, a recurring illustrated object whose appearance must match, or a multi-page sequence—check whether the written brief fully specifies that continuity. If it does, the written specification is sufficient. If it does not, resolve that specific ambiguity before generation; request the relevant image only if genuinely necessary. This is a concept-specific clarification, not a blanket neighbour-image gate.

## 4. Cross-account portable procedure

This procedure is deliberately independent of ChatGPT memory, account history, model identity and chat continuity.

1. Open the repository's `VISUAL_REFERENCE_STANDARD.md`, `PROJECT_BIBLE.md`, current topic blueprint and `templates/VISUAL_NOTE_PROMPT.md`.
2. Download the exact master PNG from its immutable GitHub commit URL recorded above. Do not rely on a mutable `main` URL once the master is locked.
3. Read the target blueprint, approved visual brief and relevant previous/next or related written briefs to understand sequence and avoid teaching overlap.
4. Attach the actual locked DNAI-002 PNG. A URL in the text prompt alone is insufficient.
5. Decide whether an optional neighbour or secondary exemplar would materially help. If used, verify its selected path/version and identify its role; do not treat it as a competing style authority.
6. If the image-generation interface cannot accept the mandatory master image, do not generate. Move to an interface that can. Missing optional neighbour images do not block generation.
7. Record the reference-lock version, exact master path and commit, any optional reference paths/versions and whether they were supplied, model/interface if known, date, and candidate filename.

A new account or chat must follow this same procedure. No step depends on personal memory or an earlier conversation.

## 5. Mandatory style-preservation instructions

Preserve the master's visual character:
- warm off-white/cream paper and comparable subtle texture;
- natural hand-lettering character, scale relationships and hierarchy;
- pencil/fineliner stroke quality, organic contours and controlled line-weight variation;
- restrained pastel palette and comparable colour relationships;
- illustration proportions, shading and hand-drawn character;
- restrained and consistent brand placement/treatment;
- overall visual density, whitespace, margins and relaxed notebook-like rhythm.

These are style invariants, not a demand for pixel-level imitation. Allow the concept to determine its own diagram, visual metaphor, reading direction, number of elements and spatial arrangement.

Avoid corporate infographic conventions, rigid grids of outlined cards, dashboard-like panels, excessive callout boxes, multiple competing text zones, stock icon collections and mechanically repeated layouts unless the approved concept brief genuinely requires a specific structure. If a structured layout is conceptually necessary, render it with the master's organic drawing language rather than importing a corporate design system.

## 6. Visual acceptance gate

Apply the [Visual Acceptance and Drift-Control Rubric](VISUAL_ACCEPTANCE_RUBRIC.md) for mandatory evidence, blocking gates, weighted scoring and recorded outcomes. The summary below does not replace that rubric.

A candidate cannot pass solely because it follows the written prompt. Compare the actual candidate side by side with the master and available neighbouring references at:
- full resolution;
- normal intended page size;
- thumbnail size.

Assess:
1. paper/background and texture;
2. hand-lettering character, hierarchy and legibility;
3. line quality and illustration treatment;
4. palette and colour relationships;
5. brand/title treatment;
6. composition character, whitespace and visual density;
7. organic educator's-notebook feel versus corporate/card-based drift;
8. concept-specific teaching accuracy and semantic relationships;
9. continuity with neighbouring approved pages without copying their composition.

**Reject / regenerate** if it looks like a different publication, defaults to a corporate infographic/card system, has competing callout boxes or text zones that weaken the main visual, or materially departs from the master in lettering, linework, palette or overall character.

A candidate may retain a different composition when that composition is justified by the concept and still belongs unmistakably to the same visual publication.

Record a short comparison outcome and any material deviations. Do not claim that a pixel-level or side-by-side comparison occurred unless the images were actually inspected together.

The detailed scoring thresholds, hard gates, outcome rules and reusable evidence template are defined in the [Visual Acceptance and Drift-Control Rubric](VISUAL_ACCEPTANCE_RUBRIC.md). Apply that rubric to every candidate.

## 7. Candidate production record

For each candidate, record at minimum:
- DNAI key and exact concept title;
- candidate filename and generation date;
- VISUAL-IDENTITY version and VISUAL-PROMPT version;
- VISUAL-REFERENCE-LOCK version;
- master asset path, version, immutable commit and SHA-256;
- previous/next reference paths and versions, or why unavailable;
- image model/interface if known;
- whether all required reference images were actually supplied to the generator;
- visual comparison outcome and deviations;
- editorial/technical review result and author decision.

This record may be concise. It must distinguish **reference supplied** from **reference merely linked or described**.

## 8. Change control and preservation

- This standard does not alter teaching content, topic architecture, concept order, page format, brand-only artwork identity or approved assets.
- Do not revise existing images merely to force retroactive conformity. Any rework must be separately justified and authorised.
- Preserve DNAI-008 v02 and all other approved artwork and historical versions.
- Do not copy a master image into multiple folders. Keep one canonical PNG in `assets/`; point to it by exact path and immutable commit.
- Do not update the master based on an attractive new candidate without author approval.
- If the master itself is later superseded, retain the old master and its record as historical evidence.

## 9. Current release consequence

The reference-control framework and master register are locked. **New image generation requires the actual DNAI-002 master PNG; neighbouring and secondary images are optional unless a specific unresolved visual-continuity requirement makes one genuinely necessary.** This is an evidence-based simplification, not a relaxation of teaching accuracy, visual identity or candidate review.

# Whole-Book Readiness Pass 09 — Whole-Book Integration and Editorial Completion Checkpoint

**Project:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi | **Brand:** From Data To Decisions  
**Date:** 29 December 2026  
**Status:** Pass 09 integration checkpoint completed; editorial/source/visual production audits remain staged work  
**Scope:** Reconcile author approval through Pass 08; verify whole-book architecture and repository coverage; assess Part transitions, topic/page/asset status consistency, publication blockers, known integration watchpoints, and the next readiness sequence.

## 1. Author approval reconciled

The author explicitly approved work through Pass 08 and authorised Pass 09. This is recorded in the Part 9 DNAI-123–132 blueprints, Part 9 overview/recap, and Part index.

- DNAI-123–132 teaching text and visual briefs: author-approved 29 December 2026.
- Part 9 overview and recap: author-approved 29 December 2026.
- Pass 07 DNAI-113–122 and Part 8 synthesis pages remain author-approved.
- Existing earlier approvals are preserved as recorded. Pass 09 did not silently grant approval to unrelated drafts or unreviewed examples/claims.

This approval covers editorial teaching content and visual briefs, not image files, visual proofs, reader-page publication or final book release.

## 2. Architecture and coverage

The live canonical Knowledge Architecture still defines nine Parts and 132 concepts, with permanent DNAI identifiers independent of page numbering or Part membership. The sequence remains:

1. Understanding the world and data (001–012)
2. Understanding computers and software (013–026)
3. Working with data (027–043)
4. Organising data (044–057)
5. Learning from data (058–075)
6. Machine learning (076–093)
7. Generative AI (094–111)
8. Agents and AI applications (112–122)
9. Trustworthy data and AI (123–132)

**No concept was added, removed, merged, split, renumbered or reordered.** The live tree contains all 132 topic blueprint files and all 18 Part overview/recap files. Part 9 has completed draft authoring and author approval through Pass 08.

## 3. Whole-book learning journey and Part hand-offs

The nine-Part progression is coherent at the architecture level:

- **Parts 1–2:** begin with reality, observations and meaning; then introduce representation, computers, software and basic system concepts.
- **Part 3:** moves from files/databases into ingestion, transformation, pipelines, processing, quality, deployment and operations.
- **Part 4:** adds organisational structure, ownership, products, interoperability, cataloguing, lineage, quality, observability, lifecycle and stewardship.
- **Part 5:** develops analytics and measurement, then explicit mathematical foundations, probability/statistics, causal reasoning, experiments, forecasting and decision analysis.
- **Part 6:** frames ML problems and methods, training/evaluation, generalisation, failure modes, model families and deployment/monitoring.
- **Part 7:** moves from neural/language model foundations through retrieval, RAG, limitations, evaluation, cost and production operations.
- **Part 8:** shifts from human-centred AI applications into agentic systems, feedback, tools, planning, state, orchestration, multi-agent coordination, MCP, permissions and agent evaluation.
- **Part 9:** synthesises security, privacy, governance, fairness, explanations, traceability, reliability, safety, risk controls and compliance across the lifecycle.

The transition from DNAI-111 production operations to DNAI-112 human-centred interaction and then DNAI-113 agentic systems remains intentional: production operation, user interaction and goal-directed action are related but distinct teaching responsibilities. Part 9 is a cross-cutting trust synthesis, not a claim that trust begins only at the end of the book.

## 4. Registers and current status reconciliation

Live repository and canonical registers report:

| Surface | Current status |
|---|---|
| Concept blueprint files | 132 present (DNAI-001–132) |
| Part overview/recap pages | 18 present (Parts 1–9) |
| Reader-page files | 23 total |
| Published reader pages | 19 |
| Editorial placeholders | DNAI-016 and DNAI-017 |
| Blocked reader pages | DNAI-018 and DNAI-112 |
| PNG assets in `assets/` | 31, including retained versions and documented exceptions |
| Approved shared visual identity | VISUAL-IDENTITY v1.1 |
| Matching reusable visual prompt | VISUAL-PROMPT v1.1 |
| New image generation from Pass 09 | None |
| Reader pages newly published from Pass 09 | None |

Part-page status index now records Parts 1–6 author-approved, Part 7 approved following Pass 06, Part 8 approved following Pass 07, and Part 9 approved following Pass 08.

## 5. Preserved publication and asset exceptions

- DNAI-018 and DNAI-112 remain blocked because their stored v01 files are swapped/wrong-topic artwork. Preserve the existing files for traceability; do not embed or publish them as the wrong concepts. DNAI-112's next valid visual target remains v02.
- DNAI-016/017 remain editorial placeholders with no selected production artwork.
- DNAI-054 and DNAI-064 have known semantic corrections needed in v02; preserve approved v01 versions. DNAI-044 v02 remains optional, not an assumed defect.
- DNAI-012 and DNAI-013 remain in their reconciled author-approved/published states as described by the live Roadmap and asset/page registers.
- No asset was moved, renamed, overwritten, deleted, generated or promoted in Pass 09.

## 6. Cross-book watchpoints carried forward

These are documented audit items, not silent permission to rewrite approved content:

1. **Prerequisite classification:** Pass 04 flagged DNAI-064 as a potentially overstated prerequisite for DNAI-075; DNAI-076 has a broad prerequisite set; and DNAI-091 embeddings may be helpful rather than essential for DNAI-105 semantic retrieval. Resolve as essential vs helpful through the planned dependency audit.
2. **Forward prerequisite / sequence:** DNAI-047's live prerequisite list has included later DNAI-049. Verify and correct through Pass 14's dependency audit; do not teach a later concept as an assumed prior prerequisite.
3. **Part boundary and terminology:** Preserve the distinction between Data Mesh/Data Fabric/self-service platforms, model evaluation vs GenAI evaluation vs agent evaluation, agent tool use vs MCP, application state vs model context window, and governance vs risk assessment vs controls vs compliance.
4. **Visual identity metadata migration:** The released VISUAL-IDENTITY v1.1 requires brand mark + exact concept title only; no DNAI ID, Part title/number or series label appears on new artwork. Some older blueprint visual-header fields and historical assets still carry legacy Part/DNAI header instructions or labels. Do not treat those historical instructions as the current artwork policy. Passes 17–19 must reconcile applicable briefs to the released standard before image production; legacy PNGs are not automatically rework candidates.
5. **Part 9 regulation and trust claims:** Specific law, standards, jurisdiction, sector, role and date claims need primary-source checking and qualification in Pass 16; the current concept text deliberately avoids a universal compliance claim.
6. **Companion-page and visual split:** The visual note must independently teach the central mental model; companion pages deepen it rather than supply missing essentials or merely repeat it. Check this in Pass 20 and the visual integration pass.

## 7. Readiness conclusion

Pass 09 confirms **complete concept blueprint file coverage and a coherent nine-Part learning architecture**, with the author-approved teaching/brief status through DNAI-132 now reconciled. It does **not** establish that all 132 blueprints have undergone a final independent sentence-by-sentence subject-matter and source audit, that all 18 Part pages are published, that all visual briefs have been reconciled against identity v1.1, or that the book is visually or technically publication-ready.

The project is editorially complete in concept coverage, but remains in the planned staged readiness programme. Outstanding work includes detailed subject-matter audits, dependency and boundary review, terminology/example continuity, source/evidence review, visual-brief alignment, companion text, supporting publication content, independent quality/readiness review, controlled image production, visual integration, physical prototype/reader testing and final release audit.

## 8. Verification boundary

This checkpoint fetched the live `main` branch's Knowledge Architecture, Project Bible, Visual Production Plan, Roadmap, Context Handoff, Part index, book-page register, asset register, selected topic blueprints, blocked reader pages and Pass 08 report. The recursive GitHub tree was verified as non-truncated with 132 topic blueprint files, 18 Part pages, 23 reader-page files and 31 PNG assets.

This was an architecture, inventory, status and cross-book integration checkpoint—not a full text extraction and line-by-line review of all 132 blueprint files or 23 reader pages, automated link/anchor/path validation, complete external source audit, pixel-level inspection of 31 PNGs, normal-size/thumbnail proof, print prototype or user study. The next planned passes own those more detailed checks.

## 9. Next sequence

Continue with the existing 27-pass programme, without creating a parallel dashboard or changing the architecture:

- **Pass 10–13:** detailed SME and beginner-teaching audits by concept range.
- **Pass 14:** dependency, prerequisite and boundary audit.
- **Pass 15:** terminology and example continuity.
- **Pass 16:** technical evidence and reference audit.
- **Pass 17–19:** visual brief integration and identity v1.1 alignment by concept range.
- **Pass 20:** companion text integration.
- **Pass 21:** whole-book learning-unit integration.
- **Pass 22:** supporting publication content.
- **Pass 23:** independent quality/readiness audit.
- **Pass 24–27:** controlled visual production, whole-book visual integration, physical prototype/reader testing, final publication/release audit.

**Pass 09 is complete. No image generation or publication release was authorised.**

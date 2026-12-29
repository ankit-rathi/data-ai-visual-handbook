# Whole-Book Readiness Pass 01 — Governance Realignment and Production-System Reset

**Date:** 29 December 2026  
**Repository:** [ankit-rathi/data-ai-visual-handbook](https://github.com/ankit-rathi/data-ai-visual-handbook)  
**Baseline commit:** `0fe51cf2589e0aacf92345a2fb7574f931c85751`  
**Scope:** Canonical concept identity, artwork identity, visual prompt/standards, templates, active status language, filename policy and handover governance.

## Outcome

**COMPLETE.** The approved brand-only artwork decision and stable concept-ID decision are now expressed in the active governing documents and reusable prompt. The visual identity and prompt have been advanced together to **VISUAL-IDENTITY v1.1 / VISUAL-PROMPT v1.1**. No artwork was generated, edited, renamed, deleted or re-approved.

## Decisions now canonical

1. **Concept IDs are stable keys, not sequence numbers.** `DNAI-NNN` identifies a concept permanently and does not encode Part, canonical reading order, volume or page number. Reordering concepts never renumbers existing IDs.
2. **Artwork identity is brand-only.** Concept artwork displays the exact brand mark **FROM DATA TO DECISIONS** and the exact concept title. It must not display DNAI IDs, Part numbers/titles, series labels, sequence numbers, page numbers or repository/navigation metadata. This applies to all Parts; no Part 9 label is pending.
3. **Repository metadata stays in the repository.** Part membership, concept IDs, sequence positions, page paths, asset filenames and approval states remain in front matter, indexes, filenames and navigation as appropriate.
4. **Reader-page paths are retained provisionally.** The existing `pages/NNN_slug.md` prefix is a mutable reading-order locator, not identity. Pass 01 assessed a migration but did not rename files: doing so before a complete inbound-link and publication dependency audit would add risk without demonstrated benefit. Pass 02 will map references and decide whether a separate migration is worthwhile.
5. **Legacy artwork is preserved.** Old embedded FND/Part labels do not trigger a blanket image revision. Revise an existing image only when a concept-specific review demonstrates a material defect in accuracy, comprehension, current identity or production suitability. Preserve previous versions.

## Files updated

- `KNOWLEDGE_ARCHITECTURE.md` — permanent ID definition separated from canonical learning order.
- `PROJECT_BIBLE.md` — brand-only identity, no series-label scheme, updated identity version, filename/sequence distinction and Part-page ID language.
- `VISUAL_PRODUCTION_PLAN.md` — production gates and identity checks aligned to v1.1 and no longer dependent on Part labels.
- `templates/VISUAL_NOTE_PROMPT.md` — fully rewritten as VISUAL-PROMPT v1.1; explicit metadata-only ID/Part context and strict no-render rule.
- `templates/TOPIC_TEMPLATE.md` — stable ID and mutable reading position separated; removed visual-header-label field.
- `BOOK_PAGE_PRODUCTION_SYSTEM.md` and `templates/BOOK_PAGE_TEMPLATE.md` — stable page IDs explicitly independent of sequence.
- `assets/README.md` — artwork labels reclassified as historical content, not a future mandatory migration; Part is internal classification.
- `README.md` — stable-ID explanation and stale DNAI-013 status corrected.
- `BOOK_DEVELOPMENT_ROADMAP.md` — DNAI-013 now correctly recorded as published; added the 27-pass programme and next gate.
- `CONTEXT_HANDOFF.md` — current decisions, versions and next-pass instructions updated.

## Repository and production-system assessment

- Existing folder structure remains proportionate; no structural redesign was justified.
- Topic IDs and page positions were conflated in some governing text. The canonical architecture now explicitly separates them.
- The reader-page numeric filename prefix is a maintenance coupling to sequence. It is tolerated for now, not treated as a permanent identifier. Pass 02 must map inbound links, navigation, page registers and generated references before any migration decision.
- Historical reports may still describe earlier label/identity decisions. They are evidence of what was decided at the time, not current policy. Do not rewrite them merely to make history appear consistent; current canonical documents supersede them.
- The earlier roadmap incorrectly said DNAI-013 companion text awaited review. That active statement has been corrected; the published page and approval record remain unchanged.
- The visual production plan previously treated a confirmed Part/series label as an illustration-readiness prerequisite. That gate is removed; editorial approval, concept brief approval and controlled-batch release remain required.

## Preservation and scope boundaries

- No image binaries, image filenames, selected versions, visual approvals or reader-page publication states were modified.
- No topic blueprint content was bulk-converted; only the reusable topic template changed.
- No concept was added, removed, split, merged, reordered or renumbered.
- No reader-page files were renamed.
- No new image-generation permission is granted by this pass. Passes 01–23 of the 27-pass programme are textual/editorial groundwork.

## Validation

- Fetched live `main` before editing; baseline was `0fe51cf2589e0aacf92345a2fb7574f931c85751`.
- Checked replacement targets before applying them; the visual prompt was replaced as a complete file.
- Active standards were checked for obsolete identity versions, Part-label generation requirements, sequence-based ID definitions and stale DNAI-013 review language.
- The resulting tree was checked for the report and intended governing-file changes; the commit was created as a fast-forward update to `main` and the remote head was independently re-fetched.
- This pass does not claim a full repository-wide link/path audit or pixel-level review of existing artwork; those are explicitly in Pass 02 and later visual stages.

## Remaining risks / carry-forward

1. Pass 02 must exhaustively map links and image references and reconcile statuses across all repository files.
2. Some topic blueprints and historical records may retain older Part/series metadata. Part membership remains useful internal metadata; stale or conflicting active fields should be handled in Pass 02/03, not by a blind mass edit.
3. Existing artwork may visibly carry legacy identifiers/Part labels. Preserve it unless a material defect justifies a versioned revision.
4. The numeric reader-page filename prefix remains sequence-coupled; revisit only after Pass 02's link-graph evidence.

## Next recommended pass

**Pass 02 — Repository Integrity and Status Reconciliation.** Exhaustively inspect the live repository's files, statuses, links, image paths, concept IDs, indexes, cross-references and active documentation. Distinguish current policy from historical evidence; fix actual broken links and stale active status claims; do not migrate reader-page paths unless the link-graph assessment demonstrates a clear net benefit. Update Roadmap and handoff, report limitations and commit directly to `main`. Stop for author review.

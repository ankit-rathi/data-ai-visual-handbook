# Manual Asset Approval and Reader Integration Pass 02

**Date:** 29 December 2026  
**Repository:** `ankit-rathi/data-ai-visual-handbook`  
**Branch:** `main`  
**Baseline:** `f2d187fc1f82e8b764e5a83d8c5ba027c0f42a24`

## 1. Objective

Integrate the author's explicitly approved visual notes for DNAI-012 and DNAI-013 and reconcile their topic blueprints, reader pages, asset register, navigation, project README, roadmap and handover. Preserve image binaries and unrelated approvals.

## 2. DNAI-012 — approved and published

The author explicitly approved the visual note previously stored as `assets/schemas-semantics-and-vocabularies-candidate-v01.png`. This explicit approval supersedes the earlier candidate designation.

The asset path was normalised to the production filename:

`assets/schemas-semantics-and-vocabularies-v01.png`

The new path reuses the exact pre-existing Git blob SHA. The PNG bytes were not decoded, edited, recompressed or otherwise changed.

Completed integration:
- Updated `topics/DNAI-012-schemas-semantics-and-vocabularies.md` to identify the selected production image, record author-approved artwork status and link directly to the asset.
- Replaced the placeholder at `pages/012_schemas-semantics-and-vocabularies.md` with a published reader page. It embeds the approved image and explains schema, semantics and vocabulary as distinct but related ideas; uses the two-garden-team plant-care example; distinguishes structure from meaning and shared terms; avoids claiming that structural validity guarantees semantic correctness; and adds reader-safe navigation.
- Updated `assets/README.md` selected-artwork index and binary register; removed the obsolete unapproved-candidate classification.
- Updated the root README published-page list and placeholder description.
- Updated the Roadmap and Context Handoff.

## 3. DNAI-013 — approved artwork integrated; text approval still pending

The approved visual note is present at `assets/bits-bytes-and-binary-v01.png`. It is treated as author-approved production artwork under the author's explicit instruction.

Completed asset integration:
- Updated `topics/DNAI-013-bits-bytes-and-binary.md` to link the author-approved image and distinguish visual approval from the still-pending companion-text approval.
- Added DNAI-013 to the asset register with status: author-approved visual; embedded in editorial draft; companion-text approval pending.
- Embedded the approved visual in `pages/013_bits-bytes-and-binary.md` and drafted companion explanation directly from the existing blueprint. The draft preserves its boundaries: no circuit/electronics lesson, no advanced binary arithmetic, no detailed UTF-8/Unicode, no pixel/audio-sampling lesson and no RAM/storage pre-teaching.
- Kept the page status as `editorial-draft`, not published, because the topic blueprint explicitly says the text is ready for author review and does not record author approval of the teaching text. The image is approved; only companion-text approval is outstanding.
- Updated the root README, Roadmap and handover to state this distinction accurately.

The page draft covers bit, byte and binary; the correct place-value example `101₂ = 5₁₀`; the eight-bit grouping; the qualified `01000001`/ASCII-compatible encoding example; the conceptual photograph-to-bits zoom; and the need for interpretation rules.

## 4. Publication inventory after this pass

| Status | Count |
|---|---:|
| Published reader pages | 18 |
| Editorial placeholders/drafts | 3 |
| Blocked pages | 2 |
| **Total reader-page files** | **23** |
| PNG assets in `assets/` | 31 |

Published set: DNAI-001–012, DNAI-014–015, DNAI-025, DNAI-028, DNAI-037 and DNAI-044. Editorial placeholders/drafts: DNAI-013, DNAI-016 and DNAI-017. Blocked: DNAI-018 and DNAI-112.

## 5. Preservation and verification boundaries

- DNAI-012's path was renamed by reusing the exact existing Git blob; its PNG binary is unchanged.
- DNAI-013's uploaded PNG binary was not modified.
- No other image binary was changed.
- The DNAI-018/DNAI-112 swapped-content files remain preserved, unselected and blocked.
- DNAI-054 and DNAI-064 remain deferred pending their specified technical v02 corrections.
- Topic/page front matter, image references, blueprint references, status metadata, asset-register entries and root README navigation were reconciled for the two concepts.
- The author confirmed that both uploaded visual notes had already undergone their own visual review. This pass did not independently reopen the PNGs at full resolution, inspect them at intended print size or perform print proofs.
- DNAI-013 is not marked published until the author approves its companion teaching text.

## 6. Next action

Review and approve the DNAI-013 companion-page text. Once approved, change its page status from `editorial-draft` to `published` and update the published-artwork index and publication counts. DNAI-016 and DNAI-017 remain the next image-dependent placeholders.

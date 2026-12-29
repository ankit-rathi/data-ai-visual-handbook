# Pass 6 — Paired Review and Sequential Authoring

**Date:** 27 December 2026  
**Branch:** `main`  
**Scope:** Stream A — paired editorial review of DNAI-111 and DNAI-112, with visual-series label proposals; Stream B — sequential authoring of DNAI-018 Algorithms and its reader page.

## Outcome

Pass 6 is complete. The initial paired review and sequential drafting were followed by the author approval checkpoint recorded at the end of this file. Current outcome: DNAI-018, DNAI-111 and DNAI-112 teaching texts and visual briefs are author-approved; the Part 2, Part 7 and Part 8 series labels are confirmed. DNAI-018 and DNAI-112 now have uploaded, author-approved images and published reader pages; DNAI-111 has no image or reader page yet.

**Historical draft-stage note (superseded):** At the beginning of this pass, author approval and image generation were still pending. The final author checkpoint below records the decisions that superseded that initial status.

## Stream A — DNAI-111 and DNAI-112 paired review

### DNAI-111 — Deploying and Operating Generative AI Systems

**File:** `topics/DNAI-111-deploying-and-operating-generative-ai-systems.md`

Review findings:
- The release → serve → observe → respond → improve lifecycle is a distinct and necessary teaching responsibility.
- The distinction between service health and output quality is essential and correctly present.
- Versioning the model alone is insufficient; the blueprint correctly includes prompts/instructions and relevant application configuration.
- The support-reply example gives the reader a concrete production situation without requiring a specific vendor stack.
- The boundaries with DNAI-093 (predictive ML deployment), DNAI-109 (generative output evaluation), DNAI-110 (inference and cost) and DNAI-043 (data-system operations) are appropriate.
- Privacy-aware logging, imperfect feedback signals and the limits of rollback are acknowledged without turning this into a Part 9 lesson.

**Editorial assessment:** Coherent and appropriately scoped. No blocking conceptual gap or architecture change identified. During author review, preserve the distinction between operational evidence and proof of output quality; avoid implying that monitoring or rollback makes a system inherently safe.

**Initial status before author checkpoint:** Editorial review complete; approval pending. Superseded by the final author checkpoint below.

### DNAI-112 — Human-Centred AI Applications and Interaction

**File:** `topics/DNAI-112-human-centred-ai-applications-and-interaction.md`

Review findings:
- Starting from the person's goal rather than the AI feature gives the topic a clear organising principle.
- The interaction sequence—goal, AI role, useful output/context, review/correction, user control and responsible learning—is coherent.
- The blueprint correctly treats uncertainty and evidence as context-dependent; it does not prescribe invented confidence percentages or imply that citations guarantee correctness.
- Correction, rejection, recovery, accessibility and calibrated trust are meaningful responsibilities, not decorative UI features.
- The support-worker example shows assistance rather than prematurely introducing agentic tool use.
- The boundaries with DNAI-020/DNAI-022, DNAI-108/DNAI-109/DNAI-111, DNAI-113 and Part 9 are appropriate.
- The caveat that a human approval step is not automatically effective is important and should be retained.

**Editorial assessment:** Coherent and appropriately scoped. No blocking conceptual gap or architecture change identified. During author review, preserve the principle that human control should be proportionate to consequence and that users should not be made responsible for discovering every hidden system failure.

**Initial status before author checkpoint:** Editorial review complete; approval pending. Superseded by the final author checkpoint below.

### Paired sequence decision

The sequence is sound:

**DNAI-110 Inference and Cost → DNAI-111 Deploying and Operating Generative AI Systems → DNAI-112 Human-Centred AI Applications and Interaction → DNAI-113 AI Agents and Agentic Systems**

It moves from generation mechanics, to production operation, to the person's interaction with an AI application, and then to systems that pursue tasks with greater autonomy. No sequence or architecture change is recommended.

### Original visual-series label proposals (superseded by confirmed decisions below)

The Project Bible establishes the Part 1 label pattern but does not yet define the labels for all parts. To keep the identity consistent while allowing each label to identify its part, these are proposed:

| Part | Proposed label pattern | Status |
|---|---|---|
| Part 2 — Understanding computers and software | `COMPUTERS & SOFTWARE • DNAI-XXX` | Confirmed at author checkpoint |
| Part 7 — Generative AI | `GENERATIVE AI • DNAI-XXX` | Confirmed at author checkpoint |
| Part 8 — Agents and AI applications | `AGENTS & AI APPLICATIONS • DNAI-XXX` | Confirmed at author checkpoint |

For DNAI-018, the Part 2 proposal appears as `COMPUTERS & SOFTWARE • DNAI-018`. For DNAI-111 and DNAI-112, the corresponding labels use their exact topic IDs.

These labels were proposals at the time of the initial review. The author confirmed them at the checkpoint below, and the Project Bible now records them as canonical. The relevant blueprints have been updated with their exact part labels.

## Stream B — DNAI-018 Algorithms

### Files created or updated

- `topics/DNAI-018-algorithms.md` — new teaching blueprint.
- `pages/018_algorithms.md` — replaced the existing navigation placeholder with a companion reader page.

### Teaching responsibility

DNAI-018 introduces an algorithm as a precise, finite procedure that takes input, follows defined steps and produces an intended output. It establishes the relationship between a problem, input, procedure, decisions, stopping condition and result.

The worked example is finding the tallest plant in a small group:
- Start with the first plant as the tallest seen so far.
- Compare each following plant with the current tallest.
- Update the remembered plant only when a taller one is found.
- Stop after all plants have been checked and report the remembered plant.

This demonstrates sequence, conditional choice, repetition and termination without becoming a programming tutorial.

### Boundaries and sequence

- **DNAI-017 — Programming Languages:** how instructions are expressed; DNAI-018 teaches the logic and procedure those instructions express.
- **DNAI-019 — Data Structures:** how data is organised; DNAI-018 teaches the procedure that works on data.
- Formal complexity analysis, Big O notation, algorithm catalogues, code syntax and advanced design paradigms are explicitly deferred.

The sequence DNAI-017 → DNAI-018 → DNAI-019 is coherent. No architecture change is proposed.

### Readiness — current state after the author checkpoint

| Gate | DNAI-018 |
|---|---|
| Teaching text author-approved | Yes |
| Visual brief author-approved | Yes |
| Part 2 series label confirmed | Yes — `COMPUTERS & SOFTWARE • DNAI-018` |
| Image | v01 uploaded and author-approved; known series-label defect documented |
| Reader page | Published at `pages/018_algorithms.md` |
| Book-wide production release | Pending; the existing image does not release scaled production |

## Repository and documentation updates

- Added the DNAI-018 topic blueprint.
- Replaced the DNAI-018 navigation placeholder with a reader-facing page linked to the architecture, previous concept, next concept and blueprint.
- Updated README status for DNAI-018 and the paired DNAI-111/DNAI-112 review.
- No existing approved images or reader pages were overwritten.
- All changes were committed directly to `main`.

## Pre-approval recommendation (historical; superseded by the author checkpoint)

Conduct one focused author-approval checkpoint:

1. Confirm or revise the three proposed series labels (Part 2, Part 7 and Part 8).
2. Approve or request edits to the DNAI-111 and DNAI-112 teaching text as a pair.
3. Approve or request edits to the DNAI-018 teaching text.
4. Review each visual brief separately only after its teaching text is approved.

After that checkpoint, update the Project Bible and blueprints with the confirmed labels and approvals. Then move the first approved concept into visual production using the reusable visual-note prompt. In parallel, continue sequential drafting with **DNAI-019 — Data Structures**; do not wait for image generation to complete before continuing the text-first authoring pipeline.


## Author approval checkpoint — 27 December 2026

The author has completed the approval checkpoint. Decisions are recorded in the topic blueprints and Project Bible.

### Confirmed visual-series labels

| Part | Confirmed label |
|---|---|
| Part 2 — Understanding computers and software | `COMPUTERS & SOFTWARE • DNAI-XXX` |
| Part 7 — Generative AI | `GENERATIVE AI • DNAI-XXX` |
| Part 8 — Agents and AI Applications | `AGENTS & AI APPLICATIONS • DNAI-XXX` |

Use each concept's exact topic ID after the separator (for example, `DNAI-018`, `DNAI-111`, `DNAI-112`). The Project Bible is updated as the canonical source for these confirmed labels.

### Teaching-text decisions

- **DNAI-018 — Algorithms:** Approved. The input–steps/decisions–output–stopping-condition model, tallest-plant example, correctness/practicality discussion and boundary with DNAI-017/DNAI-019 are retained. No architecture change is needed.
- **DNAI-111 — Deploying and Operating Generative AI Systems:** Approved as part of the DNAI-111/DNAI-112 pair. Preserve the recurring release–serve–observe–respond–improve lifecycle, version the consequential system configuration, and distinguish service health from output quality.
- **DNAI-112 — Human-Centred AI Applications and Interaction:** Approved as part of the pair. Preserve task-first design, understandable AI contribution, correction/recovery, meaningful agency, accessibility and calibrated trust. A human approval click alone is not meaningful control.

The paired sequence remains **DNAI-110 → DNAI-111 → DNAI-112 → DNAI-113**. No topic reordering or architecture change is required.

### Visual-brief decisions

Visual briefs were reviewed and approved only after their corresponding teaching texts were approved.

- **DNAI-018:** Approved with the comparison loop made explicit: update the remembered plant only when the next plant is taller; otherwise keep the current one; stop when no plants remain.
- **DNAI-111:** Approved with service signals and sampled quality evidence shown as distinct observation streams. Make **service health ≠ output quality** unmistakable; monitoring is evidence for investigation, not proof.
- **DNAI-112:** Approved with the AI contribution clearly labelled as a suggestion and the person's deliberate decision to use/send it visibly separate. Do not imply that a review step guarantees safety or correctness.

### Production status

At the time of the author checkpoint, image generation was authorised for all three topics. Since then, DNAI-018 v01 and DNAI-112 v01 have been uploaded and are author-approved; DNAI-111 remains without an image. The DNAI-018 artwork carries the earlier `FOUNDATIONS • DNAI-018` label; preserve it and correct the label only in a future approved revision. These existing images are not a substitute for the fresh representative evaluation set defined in `VISUAL_PRODUCTION_PLAN.md`.

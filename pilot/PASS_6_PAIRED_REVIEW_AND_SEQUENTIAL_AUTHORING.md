# Pass 6 — Paired Review and Sequential Authoring

**Date:** 27 December 2026  
**Branch:** `main`  
**Scope:** Stream A — paired editorial review of FND-111 and FND-112, with visual-series label proposals; Stream B — sequential authoring of FND-18 Algorithms and its reader page.

## Outcome

Pass 6 is complete. The initial paired review and sequential drafting were followed by the author approval checkpoint recorded at the end of this file. Current outcome: FND-18, FND-111 and FND-112 teaching texts and visual briefs are author-approved; the Part 2, Part 7 and Part 8 series labels are confirmed. FND-18 and FND-112 now have uploaded, author-approved images and published reader pages; FND-111 has no image or reader page yet.

**Historical draft-stage note (superseded):** At the beginning of this pass, author approval and image generation were still pending. The final author checkpoint below records the decisions that superseded that initial status.

## Stream A — FND-111 and FND-112 paired review

### FND-111 — Deploying and Operating Generative AI Systems

**File:** `topics/FND-111-deploying-and-operating-generative-ai-systems.md`

Review findings:
- The release → serve → observe → respond → improve lifecycle is a distinct and necessary teaching responsibility.
- The distinction between service health and output quality is essential and correctly present.
- Versioning the model alone is insufficient; the blueprint correctly includes prompts/instructions and relevant application configuration.
- The support-reply example gives the reader a concrete production situation without requiring a specific vendor stack.
- The boundaries with FND-93 (predictive ML deployment), FND-109 (generative output evaluation), FND-110 (inference and cost) and FND-43 (data-system operations) are appropriate.
- Privacy-aware logging, imperfect feedback signals and the limits of rollback are acknowledged without turning this into a Part 9 lesson.

**Editorial assessment:** Coherent and appropriately scoped. No blocking conceptual gap or architecture change identified. During author review, preserve the distinction between operational evidence and proof of output quality; avoid implying that monitoring or rollback makes a system inherently safe.

**Initial status before author checkpoint:** Editorial review complete; approval pending. Superseded by the final author checkpoint below.

### FND-112 — Human-Centred AI Applications and Interaction

**File:** `topics/FND-112-human-centred-ai-applications-and-interaction.md`

Review findings:
- Starting from the person's goal rather than the AI feature gives the topic a clear organising principle.
- The interaction sequence—goal, AI role, useful output/context, review/correction, user control and responsible learning—is coherent.
- The blueprint correctly treats uncertainty and evidence as context-dependent; it does not prescribe invented confidence percentages or imply that citations guarantee correctness.
- Correction, rejection, recovery, accessibility and calibrated trust are meaningful responsibilities, not decorative UI features.
- The support-worker example shows assistance rather than prematurely introducing agentic tool use.
- The boundaries with FND-20/FND-22, FND-108/FND-109/FND-111, FND-113 and Part 9 are appropriate.
- The caveat that a human approval step is not automatically effective is important and should be retained.

**Editorial assessment:** Coherent and appropriately scoped. No blocking conceptual gap or architecture change identified. During author review, preserve the principle that human control should be proportionate to consequence and that users should not be made responsible for discovering every hidden system failure.

**Initial status before author checkpoint:** Editorial review complete; approval pending. Superseded by the final author checkpoint below.

### Paired sequence decision

The sequence is sound:

**FND-110 Inference and Cost → FND-111 Deploying and Operating Generative AI Systems → FND-112 Human-Centred AI Applications and Interaction → FND-113 AI Agents and Agentic Systems**

It moves from generation mechanics, to production operation, to the person's interaction with an AI application, and then to systems that pursue tasks with greater autonomy. No sequence or architecture change is recommended.

### Original visual-series label proposals (superseded by confirmed decisions below)

The Project Bible establishes the Part 1 label pattern but does not yet define the labels for all parts. To keep the identity consistent while allowing each label to identify its part, these are proposed:

| Part | Proposed label pattern | Status |
|---|---|---|
| Part 2 — Understanding computers and software | `COMPUTERS & SOFTWARE • FND-XX` | Confirmed at author checkpoint |
| Part 7 — Generative AI | `GENERATIVE AI • FND-XX` | Confirmed at author checkpoint |
| Part 8 — Agents and AI applications | `AGENTS & AI APPLICATIONS • FND-XX` | Confirmed at author checkpoint |

For FND-18, the Part 2 proposal appears as `COMPUTERS & SOFTWARE • FND-18`. For FND-111 and FND-112, the corresponding labels use their exact topic IDs.

These labels were proposals at the time of the initial review. The author confirmed them at the checkpoint below, and the Project Bible now records them as canonical. The relevant blueprints have been updated with their exact part labels.

## Stream B — FND-18 Algorithms

### Files created or updated

- `topics/FND-18-algorithms.md` — new teaching blueprint.
- `pages/018_algorithms.md` — replaced the existing navigation placeholder with a companion reader page.

### Teaching responsibility

FND-18 introduces an algorithm as a precise, finite procedure that takes input, follows defined steps and produces an intended output. It establishes the relationship between a problem, input, procedure, decisions, stopping condition and result.

The worked example is finding the tallest plant in a small group:
- Start with the first plant as the tallest seen so far.
- Compare each following plant with the current tallest.
- Update the remembered plant only when a taller one is found.
- Stop after all plants have been checked and report the remembered plant.

This demonstrates sequence, conditional choice, repetition and termination without becoming a programming tutorial.

### Boundaries and sequence

- **FND-17 — Programming Languages:** how instructions are expressed; FND-18 teaches the logic and procedure those instructions express.
- **FND-19 — Data Structures:** how data is organised; FND-18 teaches the procedure that works on data.
- Formal complexity analysis, Big O notation, algorithm catalogues, code syntax and advanced design paradigms are explicitly deferred.

The sequence FND-17 → FND-18 → FND-19 is coherent. No architecture change is proposed.

### Readiness — current state after the author checkpoint

| Gate | FND-18 |
|---|---|
| Teaching text author-approved | Yes |
| Visual brief author-approved | Yes |
| Part 2 series label confirmed | Yes — `COMPUTERS & SOFTWARE • FND-18` |
| Image | v01 uploaded and author-approved; known series-label defect documented |
| Reader page | Published at `pages/018_algorithms.md` |
| Book-wide production release | Pending; the existing image does not release scaled production |

## Repository and documentation updates

- Added the FND-18 topic blueprint.
- Replaced the FND-18 navigation placeholder with a reader-facing page linked to the architecture, previous concept, next concept and blueprint.
- Updated README status for FND-18 and the paired FND-111/FND-112 review.
- No existing approved images or reader pages were overwritten.
- All changes were committed directly to `main`.

## Pre-approval recommendation (historical; superseded by the author checkpoint)

Conduct one focused author-approval checkpoint:

1. Confirm or revise the three proposed series labels (Part 2, Part 7 and Part 8).
2. Approve or request edits to the FND-111 and FND-112 teaching text as a pair.
3. Approve or request edits to the FND-18 teaching text.
4. Review each visual brief separately only after its teaching text is approved.

After that checkpoint, update the Project Bible and blueprints with the confirmed labels and approvals. Then move the first approved concept into visual production using the reusable visual-note prompt. In parallel, continue sequential drafting with **FND-19 — Data Structures**; do not wait for image generation to complete before continuing the text-first authoring pipeline.


## Author approval checkpoint — 27 December 2026

The author has completed the approval checkpoint. Decisions are recorded in the topic blueprints and Project Bible.

### Confirmed visual-series labels

| Part | Confirmed label |
|---|---|
| Part 2 — Understanding computers and software | `COMPUTERS & SOFTWARE • FND-XX` |
| Part 7 — Generative AI | `GENERATIVE AI • FND-XX` |
| Part 8 — Agents and AI Applications | `AGENTS & AI APPLICATIONS • FND-XX` |

Use each concept's exact topic ID after the separator (for example, `FND-18`, `FND-111`, `FND-112`). The Project Bible is updated as the canonical source for these confirmed labels.

### Teaching-text decisions

- **FND-18 — Algorithms:** Approved. The input–steps/decisions–output–stopping-condition model, tallest-plant example, correctness/practicality discussion and boundary with FND-17/FND-19 are retained. No architecture change is needed.
- **FND-111 — Deploying and Operating Generative AI Systems:** Approved as part of the FND-111/FND-112 pair. Preserve the recurring release–serve–observe–respond–improve lifecycle, version the consequential system configuration, and distinguish service health from output quality.
- **FND-112 — Human-Centred AI Applications and Interaction:** Approved as part of the pair. Preserve task-first design, understandable AI contribution, correction/recovery, meaningful agency, accessibility and calibrated trust. A human approval click alone is not meaningful control.

The paired sequence remains **FND-110 → FND-111 → FND-112 → FND-113**. No topic reordering or architecture change is required.

### Visual-brief decisions

Visual briefs were reviewed and approved only after their corresponding teaching texts were approved.

- **FND-18:** Approved with the comparison loop made explicit: update the remembered plant only when the next plant is taller; otherwise keep the current one; stop when no plants remain.
- **FND-111:** Approved with service signals and sampled quality evidence shown as distinct observation streams. Make **service health ≠ output quality** unmistakable; monitoring is evidence for investigation, not proof.
- **FND-112:** Approved with the AI contribution clearly labelled as a suggestion and the person's deliberate decision to use/send it visibly separate. Do not imply that a review step guarantees safety or correctness.

### Production status

At the time of the author checkpoint, image generation was authorised for all three topics. Since then, FND-18 v01 and FND-112 v01 have been uploaded and are author-approved; FND-111 remains without an image. The FND-18 artwork carries the earlier `FOUNDATIONS • FND-18` label; preserve it and correct the label only in a future approved revision. These existing images are not a substitute for the fresh representative evaluation set defined in `VISUAL_PRODUCTION_PLAN.md`.

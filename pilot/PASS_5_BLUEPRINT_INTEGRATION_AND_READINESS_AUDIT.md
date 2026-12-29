# Historical editorial Pass 5 — Blueprint Integration and Readiness Audit

**Date:** 27 December 2026  
**Branch:** `main`  
**Scope:** Integrate Pass 4 coverage decisions into the authoring system, draft the two newly added concept blueprints, and assess readiness for visual-note generation.

> **Historical workstream note:** This was Pass 5 in the earlier editorial-authoring sequence, not Pass 5 of the later repository-wide audit. Its DNAI-111/112 draft-status statements were superseded by the author approval checkpoint in [Pass 6](PASS_6_PAIRED_REVIEW_AND_SEQUENTIAL_AUTHORING.md). The current repository-wide Pass 5 is [the Visual Production System Audit](PASS_5_VISUAL_PRODUCTION_SYSTEM_AUDIT.md). Preserve this file as historical decision evidence; do not use its old next-action instructions as current status.

## Outcome

Pass 5 is complete at the level supported by the current repository. Two new text blueprints have been created, future blueprint integration requirements have been recorded, and project status documentation has been aligned.

**This is not an author-approval or image-generation sign-off.** The two new blueprints and their visual briefs remain drafts for author review.

## Repository baseline

At the start of this pass, the `topics/` directory contained detailed blueprints DNAI-001 through DNAI-017. The Pass 4 integration targets—Data Products, Data Quality and Validation, Data Observability, Data Stewardship and Governance, Privacy, AI Governance, Fairness and Bias, and AI Risk Assessment and Controls—did not yet have individual topic blueprint files.

Accordingly, this pass did not pretend to edit those absent blueprints. Their required teaching responsibilities and boundaries are now recorded in `KNOWLEDGE_ARCHITECTURE.md` for application when those blueprints are authored.

## New blueprints drafted

### DNAI-111 — Deploying and Operating Generative AI Systems

File: `topics/DNAI-111-deploying-and-operating-generative-ai-systems.md`

Teaching responsibility:
- Production release and versioning of a generative AI application configuration.
- Serving real requests.
- Observing service health separately from output quality.
- Incident investigation, response, rollback and safe improvement.
- Distinction from inference mechanics, generative AI evaluation and predictive ML deployment.

Readiness:
- Text blueprint drafted.
- Visual brief proposed, not approved.
- Part 7 visual header convention unresolved.
- Image generation not authorised.

### DNAI-112 — Human-Centred AI Applications and Interaction

File: `topics/DNAI-112-human-centred-ai-applications-and-interaction.md`

Teaching responsibility:
- Start with the person's goal rather than the AI feature.
- Make the system's role and relevant limitations understandable.
- Support review, correction, rejection and recovery.
- Communicate useful uncertainty and evidence without fabricated confidence.
- Preserve user agency and consider accessibility and calibrated trust.
- Prepare for agentic systems without teaching agent architecture early.

Readiness:
- Text blueprint drafted.
- Visual brief proposed, not approved.
- Part 8 visual header convention unresolved.
- Image generation not authorised.

## Pass 4 integration recorded for future blueprints

The architecture now records these requirements:
- **Data Products:** consumer problem, usefulness, fitness for purpose, discoverability, usability, trust, adoption and feedback.
- **Data Quality and Validation:** quality relative to intended use and consumer expectations; keep operational signal monitoring distinct.
- **Data Observability:** signals and investigation that help operators and consumers understand data-product behaviour.
- **Data Stewardship and Governance:** responsible collection/use, purpose, ownership, accountability, access and downstream consequences.
- **Privacy, Consent and Data Minimisation:** purpose limitation, appropriate collection, consent where applicable, minimisation, retention and careful handling.
- **AI Governance:** organisational accountability, roles, policies, oversight and lifecycle obligations.
- **Fairness and Bias:** affected groups, unequal outcomes, context and evaluation; distinguish from statistical bias/confounding.
- **AI Risk Assessment and Controls:** proportionate controls, ownership, residual risk, monitoring and reassessment.

No standalone Data Ethics or Data Product Consumer Evaluation topic is added.

## Sequence and overlap review

The proposed hand-offs are coherent:
- DNAI-110 (Inference and Cost) → DNAI-111 (Deploying and Operating Generative AI Systems): generation mechanics and resource trade-offs lead into operating the production system.
- DNAI-111 → DNAI-112 (Human-Centred AI Applications and Interaction): the running system is considered from the person's task and experience.
- DNAI-112 → DNAI-113 (AI Agents and Agentic Systems): human-centred interaction establishes goals, visibility and control before introducing systems that pursue tasks and use tools.

Important boundaries:
- DNAI-111 does not reteach DNAI-093 deployment, DNAI-109 evaluation or DNAI-110 inference.
- DNAI-112 does not become a general HCI textbook or teach agent/tool-use architecture.
- Part 9 remains responsible for the wider disciplines of security, privacy, fairness, safety and governance.

## Visual production readiness

| Gate | DNAI-111 | DNAI-112 |
|---|---|---|
| Text blueprint drafted | Yes | Yes |
| Five-part conceptual depth considered | Yes | Yes |
| Prerequisites and adjacent boundaries defined | Yes | Yes |
| Example and central mental model defined | Yes | Yes |
| Visual brief drafted | Yes | Yes |
| Visual brief author-approved | No | No |
| Part series/header convention confirmed | No | No |
| Image generation authorised | No | No |
| Companion reader page created | No | No |

The visual production prompt requires an approved blueprint, an approved visual brief and the exact series label. Neither topic currently meets those gates. Do not generate images yet.

## Documentation updated

- `KNOWLEDGE_ARCHITECTURE.md`: records Pass 5 integration requirements and clarifies which future blueprints must carry them.
- `README.md`: updates the candidate concept count to 132 and records the status of DNAI-111 and DNAI-112.
- `topics/DNAI-111-deploying-and-operating-generative-ai-systems.md`: new draft.
- `topics/DNAI-112-human-centred-ai-applications-and-interaction.md`: new draft.

## Recommended next step

Conduct an author review of DNAI-111 and DNAI-112 as a pair:
1. Approve or revise their teaching text.
2. Confirm the Part 7 and Part 8 visual header conventions.
3. Review and approve each visual brief separately.
4. Only then move either concept to image generation.

In parallel, continue authoring the remaining concepts in book order, beginning with DNAI-018 — Algorithms, using the depth contract and the Pass 4 integration requirements where relevant.

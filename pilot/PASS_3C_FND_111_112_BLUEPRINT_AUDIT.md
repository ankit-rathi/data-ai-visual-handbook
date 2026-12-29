# Pass 3C — Topic blueprint audit: DNAI-111 and DNAI-112

**Date:** 27 December 2026  
**Status:** Complete for the existing Part 7/8 blueprints  
**Scope:** The two late-added blueprints, their prerequisites and hand-off, the approved series labels, image/page state and their boundaries with the future agentic and trustworthy-AI topics.

## 1. Overall assessment

DNAI-111 and DNAI-112 are distinct and appropriately placed:

- **DNAI-111 — Deploying and Operating Generative AI Systems** closes Part 7 by moving from inference mechanics and cost into the production lifecycle of a generative AI system.
- **DNAI-112 — Human-Centred AI Applications and Interaction** opens Part 8 by shifting the perspective from the operating system to the person using an AI application.

The DNAI-111 → DNAI-112 transition is strong: first understand how a generative AI service is released and operated; then understand how a person should experience and control an application built on it. No title, position or sequence change is recommended.

## 2. DNAI-111 — Deploying and Operating Generative AI Systems

The teaching responsibility is appropriately operational rather than model-centric. Its release → serve → observe → respond → improve lifecycle is recurring, not a one-time deployment pipeline.

The blueprint correctly distinguishes:
- Inference mechanics and runtime economics (DNAI-110).
- Generative output/task evaluation (DNAI-109).
- Predictive ML deployment and monitoring (DNAI-093).
- General data-system deployment and operations (DNAI-043).
- Generative-AI-specific configuration changes, including model, prompt/instructions, retrieval settings and application configuration.

The important distinction between **service health and output quality** is explicit. Monitoring is treated as evidence for investigation, not proof. The blueprint also avoids claiming that all systems use retrieval, that feedback is a complete quality measure, or that rollback erases effects that have already occurred.

**Status:** Teaching text and visual brief approved; no image or reader page exists yet. The existing image-generation instruction correctly authorises an isolated evaluation candidate, not book-wide production.

## 3. DNAI-112 — Human-Centred AI Applications and Interaction

The teaching responsibility is appropriately centred on the person's goal, the AI's role, understandable output, correction/recovery, accessibility and meaningful user control.

The customer-support reply example makes the key distinction visible: an AI-generated suggestion is not a verified fact or a completed action, and the person retains a deliberate choice. The blueprint correctly cautions that:
- A human approval click does not automatically create meaningful control.
- Sources do not guarantee correctness.
- Feedback is incomplete and may be biased.
- Accessibility is a core design responsibility.
- A conversational interface is not automatically usable or safe.
- Human-centred interaction does not replace privacy, fairness, security or governance.

Its boundary with DNAI-113 is important: DNAI-112 teaches the human interaction; DNAI-113 will teach the agentic system's ability to pursue tasks and act. The blueprint already states that distinction.

**Status correction:** The opening status correctly recorded the v01 image as uploaded and author-approved, but the final “Image generation” section still said generation was authorised. That instruction has been corrected to say the v01 image is uploaded and author-approved and should be preserved.

## 4. Future-topic boundaries to preserve

No blueprints currently exist for DNAI-113–132. The architecture and the two existing blueprints establish the following requirements for their future authoring:

- DNAI-113 must explain the agentic system itself, not repeat the human-centred interaction lesson.
- DNAI-114's observe–reason–act loop is a recurring control-loop mental model within an agent system, not a second definition of an agent.
- DNAI-115 explains tool invocation/function calling; DNAI-120 explains MCP as a protocol for connecting AI clients and tool providers. Teach the durable connection problem first and avoid a version-specific MCP manual.
- DNAI-116 planning/task decomposition differs from DNAI-118 workflow orchestration. Adaptive planning and predefined workflow coordination can work together but are not synonyms.
- DNAI-117 agent/application state and memory must not be confused with DNAI-102 model context windows.
- DNAI-121 agent permissions, sandboxes and human approval should extend DNAI-026 identity/access foundations without reteaching them.
- DNAI-122 agent evaluation should focus on end-to-end behaviour, reliability and failure recovery, distinct from DNAI-109 output evaluation.
- Part 9 should cover security, privacy, governance, fairness, explainability, provenance, robustness, safety, risk and regulation without turning DNAI-112's interaction principles into a generic governance checklist.

These requirements are recorded in the cross-topic boundary table in `KNOWLEDGE_ARCHITECTURE.md`.

## 5. Files changed

- `topics/DNAI-112-human-centred-ai-applications-and-interaction.md`
- `pilot/PASS_3C_FND_111_112_BLUEPRINT_AUDIT.md` (this record)

No approved artwork was modified. DNAI-112's uploaded v01 remains preserved and author-approved.

## 6. Pass outcome

**Pass 3C is complete.** Both existing blueprints align with their intended place in the architecture and with the confirmed Part 7/8 series labels. DNAI-112's stale image-generation instruction has been corrected. No new topic or sequence change is required.

**Pass 3 — audit of existing topic blueprints is now complete for all 45 files:** DNAI-001–43 and DNAI-111–112. The future concepts DNAI-044–110 and DNAI-113–132 do not yet have blueprints and must be authored against the current architecture, Project Bible, template and boundary contracts. This is not a claim that the whole 132-concept teaching corpus is complete.

**Next:** Pass 4 — reader experience audit of all 13 published pages and 9 editorial placeholders.

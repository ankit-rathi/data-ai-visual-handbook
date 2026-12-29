# DNAI-121 — Permissions, Sandboxes and Human Approval

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 121  
**Prerequisites:** DNAI-026; DNAI-112; DNAI-115 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-120  
**Next concept:** DNAI-122  
**Planned image:** `assets/permissions-sandboxes-and-human-approval-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-121`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

An agent should only access the tools, data and actions needed for its task. A sandbox limits what execution can affect; approval gives a person a meaningful decision point for consequential actions.

## Teaching responsibility

- **Teaching shape:** Process / system
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** Agent capability should be bounded by least-privilege permissions, isolated execution where appropriate, and human approval for actions whose impact, uncertainty or irreversibility warrants it.
- **Beginner-friendly explanation:** An agent should only access the tools, data and actions needed for its task. A sandbox limits what execution can affect; approval gives a person a meaningful decision point for consequential actions.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Define goal and policy → grant narrow capability → run in constrained environment → inspect proposed or actual action → require approval when policy says → execute, deny or recover.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

An assistant may draft an email freely but must show recipient and content and obtain confirmation before sending it externally.

## Important limits and common confusion

A confirmation click is not meaningful if the person lacks context or cannot refuse. Sandboxes are not perfect security boundaries; permissions can be misconfigured and approval fatigue undermines oversight. Risk-based controls, logs, revocation and recovery matter.

## Boundaries and coherence

**This page teaches:** permissions, sandboxes and human approval and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-122 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-026 identity/authentication/authorisation; DNAI-112 human agency; DNAI-115 tools; DNAI-120 connections; DNAI-123 security; DNAI-130 oversight.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** Agent capability should be bounded by least-privilege permissions, isolated execution where appropriate, and human approval for actions whose impact, uncertainty or irreversibility warrants it.
- **Main visual or example:** An assistant may draft an email freely but must show recipient and content and obtain confirmation before sending it externally.
- **Natural reading path:** Define goal and policy → grant narrow capability → run in constrained environment → inspect proposed or actual action → require approval when policy says → execute, deny or recover.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** Agent capability should be bounded by least-privilege permissions, isolated execution where appropriate, and human approval for actions whose impact, uncertainty or irreversibility warrants it.
- **Must show:** the concept's actual mechanism, its relationship to the surrounding system and at least one relevant boundary.
- **Must not imply:** guaranteed correctness, unrestricted autonomy, universal implementation, or that model-generated intent is automatically executed/authorised.
- **Omit:** code, vendor logos, unnecessary protocol/version detail, dense architecture maps and generic decorative AI imagery.
- **Density intention:** one dominant mental model, a small example and a concise limitation. Concept-led composition; not a fixed page template.

## Companion reader page

- Expand the practical reasoning and qualifications that would overcrowd the visual.
- Include an additional scenario or failure case where it adds learning value.
- Link the adjacent concepts listed above and preserve their boundaries.
- Do not force the image to carry implementation details, a full checklist or every exception.

## Review and approval

- Teaching text: Author-approved 29 December 2026
- Architecture and boundary review: Pass 07 and author-approved 29 December 2026
- Visual brief: Author-approved 29 December 2026
- Image: Not generated
- Reader page: Not created
- Author review date: 29 December 2026

## Files

- Blueprint: `topics/DNAI-121-permissions-sandboxes-and-human-approval.md`
- Reader page: `pages/121_permissions-sandboxes-and-human-approval.md`
- Approved image: `assets/permissions-sandboxes-and-human-approval-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
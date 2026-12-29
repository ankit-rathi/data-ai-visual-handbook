# DNAI-118 — Workflows, Orchestration and Automation

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 118  
**Prerequisites:** DNAI-038; DNAI-113 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-117  
**Next concept:** DNAI-119  
**Planned image:** `assets/workflows-orchestration-and-automation-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-118`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

Workflows make multi-step work repeatable and coordinated. They may be fixed, rule-based or include AI decisions; orchestration manages how the pieces run together.

## Teaching responsibility

- **Teaching shape:** Process / system
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** A workflow defines or coordinates steps, triggers, dependencies, hand-offs and execution across tasks or systems; automation runs some of those steps with reduced manual effort.
- **Beginner-friendly explanation:** Workflows make multi-step work repeatable and coordinated. They may be fixed, rule-based or include AI decisions; orchestration manages how the pieces run together.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Trigger → run defined step(s) → check conditions/dependencies → route or hand off → record outcome → retry, stop or alert.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

A document intake flow receives a file, extracts fields, validates them, sends exceptions to a person and stores approved results.

## Important limits and common confusion

Automation can amplify errors and may fail at boundaries. Retries can duplicate side effects; build idempotency, timeouts, exception paths and ownership. Workflow orchestration is not the same as an agent's adaptive planning.

## Boundaries and coherence

**This page teaches:** workflows, orchestration and automation and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-119 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-038 data pipelines; DNAI-113 agents; DNAI-116 planning; DNAI-115 tools; DNAI-121 controls.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** A workflow defines or coordinates steps, triggers, dependencies, hand-offs and execution across tasks or systems; automation runs some of those steps with reduced manual effort.
- **Main visual or example:** A document intake flow receives a file, extracts fields, validates them, sends exceptions to a person and stores approved results.
- **Natural reading path:** Trigger → run defined step(s) → check conditions/dependencies → route or hand off → record outcome → retry, stop or alert.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** A workflow defines or coordinates steps, triggers, dependencies, hand-offs and execution across tasks or systems; automation runs some of those steps with reduced manual effort.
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

- Blueprint: `topics/DNAI-118-workflows-orchestration-and-automation.md`
- Reader page: `pages/118_workflows-orchestration-and-automation.md`
- Approved image: `assets/workflows-orchestration-and-automation-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
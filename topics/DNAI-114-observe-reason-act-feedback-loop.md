# DNAI-114 — The Observe–Reason–Act Feedback Loop

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 114  
**Prerequisites:** DNAI-113 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-113  
**Next concept:** DNAI-115  
**Planned image:** `assets/observe-reason-act-feedback-loop-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-114`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

An agent does not need to plan everything perfectly at the start. It can take a step, inspect what happened and adjust—while respecting a stopping rule and boundaries.

## Teaching responsibility

- **Teaching shape:** Process / system
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** Agent behaviour can be understood as a repeated cycle: observe the current situation, reason about a next step, act, and use the resulting feedback to decide what happens next.
- **Beginner-friendly explanation:** An agent does not need to plan everything perfectly at the start. It can take a step, inspect what happened and adjust—while respecting a stopping rule and boundaries.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Observe available state → reason about goal and options → choose action → execute → observe outcome → continue, revise, stop or escalate.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

A calendar assistant checks available times, proposes a slot, tries a permitted calendar action and checks whether the event was created.

## Important limits and common confusion

Feedback may be incomplete, delayed, noisy or misleading. A loop can repeat, drift or take harmful actions unless it has limits, monitoring, stop conditions and recovery. The cycle is a mental model, not a universal implementation.

## Boundaries and coherence

**This page teaches:** the observe–reason–act feedback loop and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-115 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-113 agent definition; DNAI-115 action execution; DNAI-116 planning; DNAI-117 state; DNAI-121 controls; DNAI-122 recovery.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** Agent behaviour can be understood as a repeated cycle: observe the current situation, reason about a next step, act, and use the resulting feedback to decide what happens next.
- **Main visual or example:** A calendar assistant checks available times, proposes a slot, tries a permitted calendar action and checks whether the event was created.
- **Natural reading path:** Observe available state → reason about goal and options → choose action → execute → observe outcome → continue, revise, stop or escalate.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** Agent behaviour can be understood as a repeated cycle: observe the current situation, reason about a next step, act, and use the resulting feedback to decide what happens next.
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

- Blueprint: `topics/DNAI-114-observe-reason-act-feedback-loop.md`
- Reader page: `pages/114_observe-reason-act-feedback-loop.md`
- Approved image: `assets/observe-reason-act-feedback-loop-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
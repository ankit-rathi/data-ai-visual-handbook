# DNAI-116 — Planning and Task Decomposition

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 116  
**Prerequisites:** DNAI-113 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-115  
**Next concept:** DNAI-117  
**Planned image:** `assets/planning-and-task-decomposition-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-116`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

A plan is a working approach for reaching a goal. Decomposition makes a large task easier to act on, check and recover from.

## Teaching responsibility

- **Teaching shape:** Process / system
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** Planning converts a broad goal into manageable steps, dependencies and decision points; an agent may revise the plan as it learns what is possible or what results occur.
- **Beginner-friendly explanation:** A plan is a working approach for reaching a goal. Decomposition makes a large task easier to act on, check and recover from.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Goal and constraints → outline steps/dependencies → choose next step → check progress/results → revise plan or stop.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

To prepare a meeting brief, an assistant identifies attendees and topic, gathers approved materials, drafts an agenda and checks missing inputs before presenting it.

## Important limits and common confusion

A plan is not proof that steps are feasible or correct. Over-planning wastes time; under-planning misses dependencies. Plans need bounded scope, verification, deadlines and a way to ask for clarification or abandon unsafe goals.

## Boundaries and coherence

**This page teaches:** planning and task decomposition and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-117 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-113 agents; DNAI-114 feedback loop; DNAI-115 tools; DNAI-118 workflows; DNAI-121 controls.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** Planning converts a broad goal into manageable steps, dependencies and decision points; an agent may revise the plan as it learns what is possible or what results occur.
- **Main visual or example:** To prepare a meeting brief, an assistant identifies attendees and topic, gathers approved materials, drafts an agenda and checks missing inputs before presenting it.
- **Natural reading path:** Goal and constraints → outline steps/dependencies → choose next step → check progress/results → revise plan or stop.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** Planning converts a broad goal into manageable steps, dependencies and decision points; an agent may revise the plan as it learns what is possible or what results occur.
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

- Blueprint: `topics/DNAI-116-planning-and-task-decomposition.md`
- Reader page: `pages/116_planning-and-task-decomposition.md`
- Approved image: `assets/planning-and-task-decomposition-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
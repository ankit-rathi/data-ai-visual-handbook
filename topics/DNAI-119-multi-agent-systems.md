# DNAI-119 — Multi-Agent Systems

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 119  
**Prerequisites:** DNAI-113; DNAI-116 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-118  
**Next concept:** DNAI-120  
**Planned image:** `assets/multi-agent-systems-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-119`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

Several agents may divide a task or offer different perspectives, but a coordinator or explicit protocol is needed to combine their work and control costs and risks.

## Teaching responsibility

- **Teaching shape:** Foundational / comparative
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** A multi-agent system distributes work among multiple agent roles or instances that coordinate, exchange information or produce results for a shared task.
- **Beginner-friendly explanation:** Several agents may divide a task or offer different perspectives, but a coordinator or explicit protocol is needed to combine their work and control costs and risks.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Define roles and shared goal → assign bounded tasks → agents work or exchange results → reconcile/verify → final output and oversight.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

A research workflow has one agent find sources, another summarise them, and a coordinator checks citations and contradictions before drafting.

## Important limits and common confusion

More agents do not automatically improve quality. Coordination can create conflicts, duplicated work, latency, cost, privacy exposure and correlated errors. Independent roles are not truly independent if they share the same blind spots or evidence.

## Boundaries and coherence

**This page teaches:** multi-agent systems and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-120 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-113 agents; DNAI-116 planning; DNAI-118 orchestration; DNAI-122 evaluation; DNAI-121 controls.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** A multi-agent system distributes work among multiple agent roles or instances that coordinate, exchange information or produce results for a shared task.
- **Main visual or example:** A research workflow has one agent find sources, another summarise them, and a coordinator checks citations and contradictions before drafting.
- **Natural reading path:** Define roles and shared goal → assign bounded tasks → agents work or exchange results → reconcile/verify → final output and oversight.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** A multi-agent system distributes work among multiple agent roles or instances that coordinate, exchange information or produce results for a shared task.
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

- Blueprint: `topics/DNAI-119-multi-agent-systems.md`
- Reader page: `pages/119_multi-agent-systems.md`
- Approved image: `assets/multi-agent-systems-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
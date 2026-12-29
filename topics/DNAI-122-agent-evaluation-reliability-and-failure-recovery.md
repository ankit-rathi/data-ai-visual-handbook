# DNAI-122 — Agent Evaluation, Reliability and Failure Recovery

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 122  
**Prerequisites:** DNAI-109; DNAI-111; DNAI-113; DNAI-121 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-121  
**Next concept:** DNAI-123  
**Planned image:** `assets/agent-evaluation-reliability-and-failure-recovery-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-122`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

An agent evaluation asks whether it achieves the task correctly and safely, follows its boundaries, uses tools appropriately and recovers when things go wrong.

## Teaching responsibility

- **Teaching shape:** Process / system
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** Agents should be evaluated as systems completing tasks over multiple steps, including tool use, constraint adherence, recovery and final outcomes—not only the quality of a single generated response.
- **Beginner-friendly explanation:** An agent evaluation asks whether it achieves the task correctly and safely, follows its boundaries, uses tools appropriately and recovers when things go wrong.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Define task and constraints → run representative scenarios → score outcome, steps, tool behaviour and policy compliance → test failures/adversarial cases → inspect traces → improve and re-test.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

Test a scheduling agent on normal requests, conflicting calendars, missing details, unavailable tools, duplicate events and a user cancellation.

## Important limits and common confusion

Success on a small benchmark does not guarantee real-world reliability. Runs can vary; judge/model scores may be biased; simulations miss context. Measure cost, latency, unsafe actions, recovery and human hand-off as well as task success; monitor after release.

## Boundaries and coherence

**This page teaches:** agent evaluation, reliability and failure recovery and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-123 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-109 generative evaluation; DNAI-111 operations; DNAI-113 agents; DNAI-114 loop; DNAI-121 controls; Part 9 risk/safety.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** Agents should be evaluated as systems completing tasks over multiple steps, including tool use, constraint adherence, recovery and final outcomes—not only the quality of a single generated response.
- **Main visual or example:** Test a scheduling agent on normal requests, conflicting calendars, missing details, unavailable tools, duplicate events and a user cancellation.
- **Natural reading path:** Define task and constraints → run representative scenarios → score outcome, steps, tool behaviour and policy compliance → test failures/adversarial cases → inspect traces → improve and re-test.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** Agents should be evaluated as systems completing tasks over multiple steps, including tool use, constraint adherence, recovery and final outcomes—not only the quality of a single generated response.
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

- Blueprint: `topics/DNAI-122-agent-evaluation-reliability-and-failure-recovery.md`
- Reader page: `pages/122_agent-evaluation-reliability-and-failure-recovery.md`
- Approved image: `assets/agent-evaluation-reliability-and-failure-recovery-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
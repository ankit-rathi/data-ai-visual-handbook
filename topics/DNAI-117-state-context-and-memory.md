# DNAI-117 — State, Context and Memory

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 117  
**Prerequisites:** DNAI-102; DNAI-113 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-116  
**Next concept:** DNAI-118  
**Planned image:** `assets/state-context-and-memory-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-117`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

An AI application may need to remember the task's progress and relevant facts, but that is application-level state and memory—not the same thing as the model's limited context window.

## Teaching responsibility

- **Teaching shape:** Comparative / relational
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** An agent/application state records what is currently happening; context is information available for a decision; memory is information retained or retrieved across steps or sessions when designed to do so.
- **Beginner-friendly explanation:** An AI application may need to remember the task's progress and relevant facts, but that is application-level state and memory—not the same thing as the model's limited context window.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Task starts → store relevant state → retrieve/select context for a step → act and update state → persist only what is appropriate → resume or discard.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

A booking assistant tracks destination, dates, unresolved preferences and completed searches, while avoiding retaining unnecessary sensitive details after the task.

## Important limits and common confusion

Memory can be stale, incorrect, incomplete, over-broad or privacy-invasive. Persistence does not guarantee retrieval or correct use. Separate session context, durable memory, system records and model context; provide correction, retention and deletion policies.

## Boundaries and coherence

**This page teaches:** state, context and memory and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-118 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-102 context windows; DNAI-113 agents; DNAI-114 loop; DNAI-121 permissions/privacy; DNAI-124 privacy (Part 9).

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** An agent/application state records what is currently happening; context is information available for a decision; memory is information retained or retrieved across steps or sessions when designed to do so.
- **Main visual or example:** A booking assistant tracks destination, dates, unresolved preferences and completed searches, while avoiding retaining unnecessary sensitive details after the task.
- **Natural reading path:** Task starts → store relevant state → retrieve/select context for a step → act and update state → persist only what is appropriate → resume or discard.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** An agent/application state records what is currently happening; context is information available for a decision; memory is information retained or retrieved across steps or sessions when designed to do so.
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

- Blueprint: `topics/DNAI-117-state-context-and-memory.md`
- Reader page: `pages/117_state-context-and-memory.md`
- Approved image: `assets/state-context-and-memory-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
# DNAI-113 — AI Agents and Agentic Systems

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 113  
**Prerequisites:** DNAI-112 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-112  
**Next concept:** DNAI-114  
**Planned image:** `assets/ai-agents-and-agentic-systems-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-113`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

An AI agent is a system that can select and carry out steps toward a goal, often using tools and feedback, rather than only returning one response.

## Teaching responsibility

- **Teaching shape:** Foundational / comparative
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** An agentic AI system uses a model or other decision mechanism to pursue a defined goal through a sequence of steps, state and actions, within constraints.
- **Beginner-friendly explanation:** An AI agent is a system that can select and carry out steps toward a goal, often using tools and feedback, rather than only returning one response.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

Goal → interpret situation → choose step → act or ask → observe result → continue, stop or hand off.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

A travel-planning assistant gathers preferences, compares options through permitted services and proposes an itinerary; booking remains outside its authority unless explicitly enabled.

## Important limits and common confusion

Agentic does not mean fully autonomous, reliable or conscious. Many systems called agents are bounded workflows; autonomy is a design choice and must be constrained. Distinguish an agentic system from the underlying language model and from a chatbot that only responds.

## Boundaries and coherence

**This page teaches:** ai agents and agentic systems and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-114 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-112 human-centred interaction; DNAI-114 loop; DNAI-115 tools; DNAI-116 planning; DNAI-117 state; DNAI-121 controls; DNAI-122 evaluation.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** An agentic AI system uses a model or other decision mechanism to pursue a defined goal through a sequence of steps, state and actions, within constraints.
- **Main visual or example:** A travel-planning assistant gathers preferences, compares options through permitted services and proposes an itinerary; booking remains outside its authority unless explicitly enabled.
- **Natural reading path:** Goal → interpret situation → choose step → act or ask → observe result → continue, stop or hand off.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** An agentic AI system uses a model or other decision mechanism to pursue a defined goal through a sequence of steps, state and actions, within constraints.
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

- Blueprint: `topics/DNAI-113-ai-agents-and-agentic-systems.md`
- Reader page: `pages/113_ai-agents-and-agentic-systems.md`
- Approved image: `assets/ai-agents-and-agentic-systems-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
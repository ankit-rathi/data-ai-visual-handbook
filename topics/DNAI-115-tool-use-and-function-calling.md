# DNAI-115 — Tool Use and Function Calling

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 115  
**Prerequisites:** DNAI-022; DNAI-113 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-114  
**Next concept:** DNAI-116  
**Planned image:** `assets/tool-use-and-function-calling-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-115`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

Tool use lets an AI system request an operation—such as search, calculation or creating a draft—rather than relying only on text it generates.

## Teaching responsibility

- **Teaching shape:** Process / system
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** A model-enabled application can expose specific external capabilities as tools; the model proposes a structured call and the surrounding application validates and executes it, then returns a result.
- **Beginner-friendly explanation:** Tool use lets an AI system request an operation—such as search, calculation or creating a draft—rather than relying only on text it generates.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

User goal → model selects available tool and arguments → application validates permissions/schema → tool runs → result returns to model/application → response or next step.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

A finance assistant requests a calculator operation for a sum; the application checks the arguments, runs the calculator and gives the result back for explanation.

## Important limits and common confusion

A model's tool-call proposal is not itself execution or authorisation. Tools can fail, return untrusted content or have side effects. Validate inputs, outputs and access; do not grant broad capability just because the model asks.

## Boundaries and coherence

**This page teaches:** tool use and function calling and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-116 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-022 APIs; DNAI-113 agents; DNAI-114 loop; DNAI-120 MCP; DNAI-121 permission controls.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** A model-enabled application can expose specific external capabilities as tools; the model proposes a structured call and the surrounding application validates and executes it, then returns a result.
- **Main visual or example:** A finance assistant requests a calculator operation for a sum; the application checks the arguments, runs the calculator and gives the result back for explanation.
- **Natural reading path:** User goal → model selects available tool and arguments → application validates permissions/schema → tool runs → result returns to model/application → response or next step.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** A model-enabled application can expose specific external capabilities as tools; the model proposes a structured call and the surrounding application validates and executes it, then returns a result.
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

- Blueprint: `topics/DNAI-115-tool-use-and-function-calling.md`
- Reader page: `pages/115_tool-use-and-function-calling.md`
- Approved image: `assets/tool-use-and-function-calling-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
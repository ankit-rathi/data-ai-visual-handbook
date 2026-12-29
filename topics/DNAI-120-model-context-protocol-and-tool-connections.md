# DNAI-120 — Model Context Protocol (MCP) and Tool Connections

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 120  
**Prerequisites:** DNAI-022; DNAI-115 (helpful foundations; reviewed and author-approved 29 December 2026)  
**Previous concept:** DNAI-119  
**Next concept:** DNAI-121  
**Planned image:** `assets/model-context-protocol-and-tool-connections-v01.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-120`  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

Instead of building a bespoke connection for every tool and AI client, a protocol can standardise how capabilities are described and requested, while each application still decides what to expose and permit.

## Teaching responsibility

- **Teaching shape:** Comparative / relational
- **Why this concept needs its own page:** Part 8 moves from human-centred AI interaction (DNAI-112) into systems that pursue tasks, use tools, maintain state, coordinate steps and require explicit boundaries and evaluation. This page owns one distinct mechanism or system responsibility within that journey.
- **One-sentence central idea:** Tool-connection protocols define a standard way for AI applications to discover or invoke external tools and access selected context; MCP is one protocol ecosystem for this purpose.
- **Beginner-friendly explanation:** Instead of building a bespoke connection for every tool and AI client, a protocol can standardise how capabilities are described and requested, while each application still decides what to expose and permit.
- **Why it matters:** Without this idea, readers may confuse a model response with a system that takes steps, or assume multi-step AI behaviour is automatically reliable, safe or appropriately controlled.

## Core teaching

AI client → protocol connection → tool/context provider advertises capabilities → client requests an operation → provider responds → application checks and uses result.

Explain the terms in ordinary language and show how the concept fits into a larger application. Use a small example, not an architecture catalogue.

## Example

A desktop AI client connects to a separately hosted file-search service through a supported protocol, but the user/application still grants access to selected files and actions.

## Important limits and common confusion

A protocol does not make tools safe, trustworthy, universally compatible or authorised. Validate provider identity, capability descriptions, arguments, returned content and permissions; protocol and version support vary. MCP is an example, not all tool use.

## Boundaries and coherence

**This page teaches:** model context protocol (mcp) and tool connections and its role in bounded AI applications and agentic systems.

**It does not teach:** the full agent architecture, model internals, a general software engineering course, comprehensive security/governance practice, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** human-centred AI interaction (DNAI-112), generative AI capabilities and limitations (Part 7), software interfaces and APIs (DNAI-022), and related concepts listed above.

**Later ideas it prepares for:** DNAI-121 and the remaining Part 8/Part 9 concepts, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-022 APIs; DNAI-115 tool use; DNAI-121 permissions; DNAI-123 security.

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; topic-specific author review may adjust wording or prerequisites, but no architecture change is proposed here.

## Visual brief

- **What the image must make clear:** Tool-connection protocols define a standard way for AI applications to discover or invoke external tools and access selected context; MCP is one protocol ecosystem for this purpose.
- **Main visual or example:** A desktop AI client connects to a separately hosted file-search service through a supported protocol, but the user/application still grants access to selected files and actions.
- **Natural reading path:** AI client → protocol connection → tool/context provider advertises capabilities → client requests an operation → provider responds → application checks and uses result.
- **Essential labels:** goal/task; system or component names that matter to this concept; result/feedback; limit or control.
- **Takeaway:** Tool-connection protocols define a standard way for AI applications to discover or invoke external tools and access selected context; MCP is one protocol ecosystem for this purpose.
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

- Blueprint: `topics/DNAI-120-model-context-protocol-and-tool-connections.md`
- Reader page: `pages/120_model-context-protocol-and-tool-connections.md`
- Approved image: `assets/model-context-protocol-and-tool-connections-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.
# DNAI-126 — Fairness and Bias in Data and AI

**Part:** 9 — Trustworthy Data and AI  
**Position:** Concept 126  
**Prerequisites:** DNAI-054 monitoring; DNAI-058 statistics; DNAI-123 security; DNAI-125 governance; DNAI-131 risk. (helpful context; confirm essential vs helpful during author review)  
**Previous concept:** DNAI-125  
**Next concept:** DNAI-127  
**Planned image:** `assets/fairness-and-bias-v01.png`  
**Required visual header label:** exact concept title + FROM DATA TO DECISIONS (no Part/series label; Part 9 series label remains unconfirmed)  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

Bias can enter data, labels, design, measurement and deployment; fairness asks whether system outcomes and treatment are acceptable across people and groups.

## Teaching responsibility

- **Teaching shape:** Foundational / analytical
- **Why this concept needs its own page:** Part 9 brings together the trust responsibilities that apply across the data and AI lifecycle. This page owns one distinct lens or control responsibility within that synthesis.
- **One-sentence central idea:** Fairness is context-dependent and must be examined through data, system choices, outcomes and affected people—not assumed from a neutral-looking model.
- **Beginner-friendly explanation:** Bias can enter data, labels, design, measurement and deployment; fairness asks whether system outcomes and treatment are acceptable across people and groups.
- **Why it matters:** A system can be useful yet still create unacceptable harm, expose people or data, make unfair decisions, or be difficult to govern and review. This concept helps readers recognise and manage one specific trust responsibility.

## Core teaching

Define affected groups and decision → inspect data/measurement → choose relevant fairness questions → compare performance and outcomes → investigate causes → mitigate, involve stakeholders and monitor.

Explain the terms in ordinary language and connect the concept to the wider lifecycle. Use one grounded scenario and a simple mental model, not a catalogue of frameworks or regulations.

## Example

A screening model may show similar overall accuracy but different false-negative rates for groups; investigate data coverage, job criteria and consequences before deciding what correction is appropriate.

## Important limits and common confusion

There is no single fairness metric that satisfies every setting. Group definitions, trade-offs, legal constraints and real-world harms require context and stakeholder judgement; metrics can hide within-group variation.

## Boundaries and coherence

**This page teaches:** fairness and bias in data and ai and its distinct role in trustworthy data and AI systems.

**It does not teach:** a universal compliance checklist, a complete security or governance programme, vendor-specific implementation, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** data lifecycle and stewardship (Part 3), organisational ownership and governance (Part 4), and the related concepts listed above.

**Later ideas it prepares for:** the remaining Part 9 concepts and whole-book trust synthesis, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-054 monitoring; DNAI-058 statistics; DNAI-123 security; DNAI-125 governance; DNAI-131 risk..

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; this draft proposes no architecture change. Author review may refine teaching scope and prerequisite classification.

## Visual brief

- **What the image must make clear:** Fairness is context-dependent and must be examined through data, system choices, outcomes and affected people—not assumed from a neutral-looking model.
- **Main visual or example:** A screening model may show similar overall accuracy but different false-negative rates for groups; investigate data coverage, job criteria and consequences before deciding what correction is appropriate.
- **Natural reading path:** Define affected groups and decision → inspect data/measurement → choose relevant fairness questions → compare performance and outcomes → investigate causes → mitigate, involve stakeholders and monitor.
- **Essential labels:** the concept's key actors/data/system boundaries; main decision or process; evidence/result; relevant limit or control.
- **Takeaway:** Fairness is context-dependent and must be examined through data, system choices, outcomes and affected people—not assumed from a neutral-looking model.
- **Must show:** the actual mechanism or decision logic, its relationship to the surrounding lifecycle and at least one important limitation.
- **Must not imply:** a universal rule, guaranteed protection, zero risk, or that one metric/document/control proves trustworthiness.
- **Omit:** vendor logos, unqualified legal claims, dense framework catalogues and generic decorative AI imagery.
- **Density intention:** one dominant mental model, a grounded example and a concise qualification. Concept-led composition; not a fixed page template.

## Companion reader page

- Expand the practical reasoning, qualifications and trade-offs that would overcrowd the visual.
- Include an additional scenario or failure case where it adds learning value.
- Link the adjacent concepts and preserve their boundaries.
- Date and qualify jurisdiction-sensitive or rapidly changing claims; cite primary sources when specific standards or laws are discussed.
- Do not force the image to carry implementation details, a full checklist or every exception.

## Review and approval

- Teaching text: Author-approved 29 December 2026
- Architecture and boundary review: Pass 08 and author-approved 29 December 2026
- Visual brief: Author-approved 29 December 2026
- Image: Not generated
- Reader page: Not created
- Author review date: 29 December 2026

## Files

- Blueprint: `topics/DNAI-126-fairness-and-bias.md`
- Reader page: `pages/126_fairness-and-bias.md`
- Approved image: `assets/fairness-and-bias-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.

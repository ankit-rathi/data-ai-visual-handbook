# DNAI-123 — Security and Threat Modelling

**Part:** 9 — Trustworthy Data and AI  
**Position:** Concept 123  
**Prerequisites:** DNAI-026 identity/access; DNAI-121 agent permissions; DNAI-124 privacy; DNAI-131 risk controls. (helpful context; confirm essential vs helpful during author review)  
**Previous concept:** DNAI-122  
**Next concept:** DNAI-124  
**Planned image:** `assets/security-and-threat-modelling-v01.png`  
**Required visual header label:** exact concept title + FROM DATA TO DECISIONS (no Part/series label; Part 9 series label remains unconfirmed)  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

Security asks what must be protected, from whom, and how a system could be attacked or misused. Threat modelling makes those questions explicit before and during design.

## Teaching responsibility

- **Teaching shape:** Foundational / process
- **Why this concept needs its own page:** Part 9 brings together the trust responsibilities that apply across the data and AI lifecycle. This page owns one distinct lens or control responsibility within that synthesis.
- **One-sentence central idea:** A system's assets, trust boundaries, likely threats, weaknesses and mitigations should be considered together—not as a last-minute checklist.
- **Beginner-friendly explanation:** Security asks what must be protected, from whom, and how a system could be attacked or misused. Threat modelling makes those questions explicit before and during design.
- **Why it matters:** A system can be useful yet still create unacceptable harm, expose people or data, make unfair decisions, or be difficult to govern and review. This concept helps readers recognise and manage one specific trust responsibility.

## Core teaching

Define system and assets → map data, actors and trust boundaries → identify threats and attack paths → assess likelihood/impact → choose mitigations → test and revisit.

Explain the terms in ordinary language and connect the concept to the wider lifecycle. Use one grounded scenario and a simple mental model, not a catalogue of frameworks or regulations.

## Example

A data assistant handles customer records. Map the user, application, model service, tools and storage; identify threats such as unauthorised access, prompt injection and data leakage; then limit access, validate outputs and monitor.

## Important limits and common confusion

Threat models are useful abstractions, not exhaustive predictions. Security changes with deployment, adversaries and dependencies; controls reduce risk but do not guarantee safety.

## Boundaries and coherence

**This page teaches:** security and threat modelling and its distinct role in trustworthy data and AI systems.

**It does not teach:** a universal compliance checklist, a complete security or governance programme, vendor-specific implementation, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** data lifecycle and stewardship (Part 3), organisational ownership and governance (Part 4), and the related concepts listed above.

**Later ideas it prepares for:** the remaining Part 9 concepts and whole-book trust synthesis, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-026 identity/access; DNAI-121 agent permissions; DNAI-124 privacy; DNAI-131 risk controls..

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; this draft proposes no architecture change. Author review may refine teaching scope and prerequisite classification.

## Visual brief

- **What the image must make clear:** A system's assets, trust boundaries, likely threats, weaknesses and mitigations should be considered together—not as a last-minute checklist.
- **Main visual or example:** A data assistant handles customer records. Map the user, application, model service, tools and storage; identify threats such as unauthorised access, prompt injection and data leakage; then limit access, validate outputs and monitor.
- **Natural reading path:** Define system and assets → map data, actors and trust boundaries → identify threats and attack paths → assess likelihood/impact → choose mitigations → test and revisit.
- **Essential labels:** the concept's key actors/data/system boundaries; main decision or process; evidence/result; relevant limit or control.
- **Takeaway:** A system's assets, trust boundaries, likely threats, weaknesses and mitigations should be considered together—not as a last-minute checklist.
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

- Blueprint: `topics/DNAI-123-security-and-threat-modelling.md`
- Reader page: `pages/123_security-and-threat-modelling.md`
- Approved image: `assets/security-and-threat-modelling-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.

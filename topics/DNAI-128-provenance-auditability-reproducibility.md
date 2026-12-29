# DNAI-128 — Provenance, Auditability and Reproducibility

**Part:** 9 — Trustworthy Data and AI  
**Position:** Concept 128  
**Prerequisites:** DNAI-027 lifecycle; DNAI-054 lineage/monitoring; DNAI-111 operations; DNAI-123 security; DNAI-125 governance. (helpful context; confirm essential vs helpful during author review)  
**Previous concept:** DNAI-127  
**Next concept:** DNAI-129  
**Planned image:** `assets/provenance-auditability-reproducibility-v01.png`  
**Required visual header label:** exact concept title + FROM DATA TO DECISIONS (no Part/series label; Part 9 series label remains unconfirmed)  
**Status:** Teaching text and visual brief author-approved 29 December 2026. No image generated.

## Purpose

Provenance records where data or outputs came from and how they changed; auditability supports reconstruction and review; reproducibility means being able to repeat a process with sufficiently similar conditions and results.

## Teaching responsibility

- **Teaching shape:** Foundational / process
- **Why this concept needs its own page:** Part 9 brings together the trust responsibilities that apply across the data and AI lifecycle. This page owns one distinct lens or control responsibility within that synthesis.
- **One-sentence central idea:** Trustworthy work needs traceable inputs, versions, transformations, decisions and execution context.
- **Beginner-friendly explanation:** Provenance records where data or outputs came from and how they changed; auditability supports reconstruction and review; reproducibility means being able to repeat a process with sufficiently similar conditions and results.
- **Why it matters:** A system can be useful yet still create unacceptable harm, expose people or data, make unfair decisions, or be difficult to govern and review. This concept helps readers recognise and manage one specific trust responsibility.

## Core teaching

Capture source and permissions → record transformations and versions → track configuration/model/code → log relevant decisions and actions → preserve evidence → reconstruct or rerun and compare.

Explain the terms in ordinary language and connect the concept to the wider lifecycle. Use one grounded scenario and a simple mental model, not a catalogue of frameworks or regulations.

## Example

A data report records source tables, extraction date, transformations, query/version, code and assumptions so a reviewer can trace a number and rerun the pipeline.

## Important limits and common confusion

Logs may omit context or expose sensitive data; reproducibility may be limited by randomness, changing services, data access or hardware. A trace is not proof that inputs or conclusions are correct.

## Boundaries and coherence

**This page teaches:** provenance, auditability and reproducibility and its distinct role in trustworthy data and AI systems.

**It does not teach:** a universal compliance checklist, a complete security or governance programme, vendor-specific implementation, or the central lessons of adjacent DNAI concepts.

**Earlier ideas it relies on:** data lifecycle and stewardship (Part 3), organisational ownership and governance (Part 4), and the related concepts listed above.

**Later ideas it prepares for:** the remaining Part 9 concepts and whole-book trust synthesis, without teaching their central lessons early.

**Related topics and distinctions:** DNAI-027 lifecycle; DNAI-054 lineage/monitoring; DNAI-111 operations; DNAI-123 security; DNAI-125 governance..

**Architecture decision:** Keep this concept distinct within the approved 132-concept sequence; this draft proposes no architecture change. Author review may refine teaching scope and prerequisite classification.

## Visual brief

- **What the image must make clear:** Trustworthy work needs traceable inputs, versions, transformations, decisions and execution context.
- **Main visual or example:** A data report records source tables, extraction date, transformations, query/version, code and assumptions so a reviewer can trace a number and rerun the pipeline.
- **Natural reading path:** Capture source and permissions → record transformations and versions → track configuration/model/code → log relevant decisions and actions → preserve evidence → reconstruct or rerun and compare.
- **Essential labels:** the concept's key actors/data/system boundaries; main decision or process; evidence/result; relevant limit or control.
- **Takeaway:** Trustworthy work needs traceable inputs, versions, transformations, decisions and execution context.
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

- Blueprint: `topics/DNAI-128-provenance-auditability-reproducibility.md`
- Reader page: `pages/128_provenance-auditability-reproducibility.md`
- Approved image: `assets/provenance-auditability-reproducibility-v01.png`

**Approval rule:** A correctly named PNG manually uploaded to `assets/` is treated as author-approved artwork. Preserve earlier approved versions and use the next version number for revisions.

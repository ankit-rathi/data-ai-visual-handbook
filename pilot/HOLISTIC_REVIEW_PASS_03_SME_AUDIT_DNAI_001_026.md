# Holistic Review Pass 03 — Detailed SME and Beginner-Teaching Audit, DNAI-001–026

**Date:** 29 December 2026  
**Branch:** `main`  
**Scope:** Concept-level review of the first 26 topic blueprints across Part 1 and Part 2. Check first-principles definitions, beginner entry points, examples, limitations, concept boundaries, prerequisites, visual-storytelling intent, companion-page responsibilities and current publication/asset status.

## 1. Overall result

The first two Parts have a sound conceptual progression and do not require a sequence change. The teaching responsibilities are generally distinct, the examples are accessible, and the blueprints consistently guard against premature technical detail.

Part 1 moves from reality and observation through measurement, entities, data, information, context, knowledge, types/units, representation, organisation, metadata and shared structure/meaning. Part 2 moves from binary representation through hardware, memory/storage, operating systems, programming languages, algorithms, data structures, software, networks, APIs, distributed systems, cloud, containers/serverless and identity/access.

No new concept, split, merge or renumbering is justified by this pass.

## 2. Coverage

Reviewed current-main topic blueprints:
- **Part 1:** DNAI-001–012.
- **Part 2:** DNAI-013–026.

Review dimensions:
- Concept identity and position.
- Purpose and central teaching responsibility.
- Definitions and beginner explanations.
- Examples, assumptions and limitations.
- Explicit exclusions and boundaries with neighbouring topics.
- Prerequisites and sequence hand-offs.
- Suggested visual structure, reading path, labels and takeaway.
- Companion-page responsibility and current image/publication state where recorded.

This is a concept-level SME/editorial review of the blueprints, not a final sentence-by-sentence source audit or a fresh inspection of every rendered image. Existing author approvals remain intact except for the already-approved DNAI-013 publication.

## 3. Findings and corrections applied

### TQ-26-01 — Measurement wording should not imply precision is automatic

**File:** `topics/DNAI-002-observation-and-measurement.md`

The blueprint said measurement makes some observations “more precise and comparable”. Precision has a specific technical meaning and a measurement is not automatically precise or accurate. The published reader page already correctly says measurement makes an observation more specific and notes that measurement is not automatically perfect or free from error.

**Correction:** Replaced “more precise” with “more specific” and added the explicit qualification that measurement does not automatically make an observation more accurate or precise. This aligns the blueprint with its published companion page and preserves the beginner-level boundary from formal measurement theory.

### TQ-26-02 — Algorithm prerequisite/context wording was internally inconsistent

**File:** `topics/DNAI-018-algorithms.md`

The blueprint correctly stated that no formal technical prerequisite is required and that an algorithm can be understood without a programming language or computer. A later section nevertheless said the concept “relies on” computers executing instructions and operating systems managing processes, implying prerequisites that the core algorithm concept does not need.

**Correction:** Reframed this as earlier context: DNAI-017 offers one way to express computational instructions, but an algorithm can be understood without a programming language or computer; operating-system process management is not a prerequisite. The approved teaching responsibility and visual brief were not changed.

### TQ-26-03 — DNAI-025 publication metadata contradicted the live published page

**File:** `topics/DNAI-025-containers-and-serverless-computing.md`

The blueprint identified its uploaded, author-approved v01 image but still said book-wide production release was pending, despite the reader page being published and the image being selected.

**Correction:** Changed “Planned image” to a direct “Selected image” link and reconciled the status to author-approved artwork selected for a published reader page. The image binary and reader page were not changed.

## 4. Editorial findings and controls to carry forward

1. **Measurement and precision:** retain the distinction among specificity, accuracy and precision. DNAI-002 should remain conceptual; formal error analysis is outside its scope.
2. **Entities are contextual:** DNAI-003 correctly avoids equating entities with physical objects or formal database entities. Preserve the context-dependent explanation.
3. **Data versus information:** DNAI-004's record is a representation, not the transaction itself. DNAI-005's interpretation does not infer fraud, intent or facts absent from the record. Preserve this evidence discipline.
4. **Context versus knowledge:** DNAI-006 explains ambiguity without implying all interpretations are equally valid. DNAI-007 treats knowledge as developing and revisable, not certainty.
5. **Type/value/unit:** DNAI-008 correctly notes that not every value has a physical unit and that its examples are not a universal type system.
6. **Representation versus organisation:** DNAI-009 explains representation, format and encoding as practical beginner distinctions; DNAI-010 separately teaches organisation categories. Do not collapse the two or imply unstructured content is meaningless.
7. **Metadata versus shared structure/meaning:** DNAI-011 and DNAI-012 have distinct jobs. Metadata describes resources; schemas describe expected structure; semantics concerns meaning; vocabularies align terms. Preserve the caveat that none guarantees truth or quality.
8. **Binary representation:** DNAI-013 correctly distinguishes bit, byte and binary, shows eight bits per byte, and avoids implying every byte is a character. Its published companion text is now approved.
9. **Hardware versus memory/storage:** DNAI-014 provides the component-level mental model; DNAI-015 deepens working memory versus persistent storage. Preserve “persistence is not backup” and avoid suggesting every system has the same architecture.
10. **OS/process versus programming language:** DNAI-016 correctly distinguishes program and process. DNAI-017 correctly avoids a universal compile-versus-interpret dichotomy. Do not introduce concurrency or compiler internals prematurely.
11. **Algorithm versus data structure:** DNAI-018's tallest-plant procedure shows input, comparison, conditional update, repetition, output and stopping condition. DNAI-019 then explains how organisation supports operations. Preserve the fact that the example finds the tallest; it does not sort.
12. **Software, network and API boundaries:** DNAI-020–022 distinguish applications, services, network protocols and APIs. An API is not synonymous with HTTP/REST/JSON or the network itself.
13. **Distributed failure:** DNAI-023 correctly explains partial failure and the uncertainty of timeouts; retries can repeat operations. Keep advanced consensus/consistency theory out of this beginner page.
14. **Cloud and execution abstractions:** DNAI-024–025 correctly distinguish cloud resource provision, containers and serverless. Containers share the host kernel; serverless does not mean server-free; the approaches can coexist.
15. **Identity and access:** DNAI-026 clearly separates identification, authentication and authorisation and introduces least privilege without equating access control with all of security.

## 5. Prerequisite classification watchlist

Several blueprints use prerequisite lists that may mix essential knowledge with helpful context. The lists should not make the reader believe every earlier topic must be mastered before a concept can be understood. Reassess these during a focused dependency pass:

- DNAI-017 lists bits, hardware and operating systems as prerequisites; some may be helpful context rather than essential to understanding what a programming language is.
- DNAI-019 lists bits, memory/storage and algorithms; the distinction between essential and helpful context should be explicit.
- DNAI-020 lists operating systems, programming languages, algorithms and data structures; the application/service distinction may be understandable without mastery of every building block.
- DNAI-021 lists binary representation as a prerequisite; it may be useful background but is not necessarily essential to understanding networks and protocols.
- DNAI-026 lists cloud computing as a prerequisite; identity, authentication and authorisation apply well beyond cloud environments.

These are not all confirmed errors. The author-approved teaching text should not be silently changed. The next dependency-focused pass should classify each as **essential**, **helpful context** or **applied later**, then propose any metadata changes with rationale.

## 6. Visual storytelling assessment at blueprint level

The strongest visual stories in this range are concept-led:
- DNAI-001–002 use one garden/rain/plant context to distinguish reality, observation and measurement.
- DNAI-004–005 use the same illustrative transaction record to distinguish data from interpretation.
- DNAI-006 uses the word “bank” to make context-dependent meaning visible.
- DNAI-007 uses a gardener's learning journey to show how information, evidence and experience contribute to knowledge.
- DNAI-008–012 use plant records and two-team exchange to teach type/unit, representation, organisation, metadata and shared meaning.
- DNAI-013–015 connect a familiar photograph to bits, hardware and memory/storage.
- DNAI-016–017 use running software and a garden log to explain OS/process and language execution.
- DNAI-018–019 use a tallest-plant procedure and repeated plant records to distinguish algorithm from data organisation.
- DNAI-020–026 progress from software capabilities through communication, interfaces, distributed operation, cloud resources, execution abstractions and access decisions.

This creates useful continuity without requiring one example to be forced onto every topic. During the later rendered-artwork audit, check that repeated plant/garden motifs do not become monotonous and that each image's central visual metaphor is still the clearest way to teach its own concept.

## 7. Status and preservation controls

- DNAI-001–015: published reader pages and selected author-approved artwork, except DNAI-016/017 which remain editorial placeholders without selected production artwork.
- DNAI-018: teaching text and visual brief remain approved, but publication is blocked because the two preserved v01 image files contain swapped topic content. Do not rename, overwrite, delete or embed either original.
- DNAI-019–024 and DNAI-026: approved teaching/visual briefs remain at their recorded evaluation-pilot or pre-production status; do not infer production release or image approval.
- DNAI-025: selected author-approved image and published reader page; metadata reconciled in this pass.
- No image generation, image editing or image deletion was performed.

## 8. Limitations

This pass does not:
- Re-open and inspect all Part 1/2 image binaries at full resolution, normal page size and thumbnail.
- Audit all published reader-page prose line by line.
- Verify every cross-reference and asset path across the entire repository.
- Perform a full external source/citation audit.
- Complete the essential/helpful prerequisite classification for every topic.
- Approve DNAI-016/017 companion text or authorise their image generation.

## 9. Next pass

**Holistic Review Pass 04 — Detailed SME and Beginner-Teaching Audit, DNAI-027–057.** Review Part 3 and Part 4 in controlled batches, including data storage/model/query/processing topics and the organisational data concepts. Pay particular attention to ingestion versus transformation versus ETL/ELT; batch versus streaming/CDC; pipeline versus orchestration; architecture versus domains/products/platforms; Data Mesh versus Data Fabric; contracts/catalogues/lineage/provenance/quality/observability; and governance versus stewardship. Verify that prerequisites are genuinely essential, examples remain technically grounded and time-sensitive concepts are framed durably.

---

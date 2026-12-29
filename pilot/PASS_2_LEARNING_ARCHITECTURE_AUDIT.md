# Pass 2 — Learning architecture audit

**Date:** 27 December 2026  
**Status:** Complete  
**Scope:** The nine-part learning journey, all 132 concept positions, macro-sequencing, mathematical foundations, coverage decisions, cross-topic boundaries and transitions. This pass audits the architecture as a learning map; it does not certify the detailed teaching text of every future or existing blueprint.

## 1. Overall verdict

**The nine-part architecture is coherent and should remain in its current order.**

The journey moves from the world and representation, through computing and data systems, into organisational data practice, analytics and decisions, machine learning, generative AI, agentic applications and trustworthy use. The sequence supports the book's first-principles intent and avoids organising the book as a catalogue of tools.

The 132 positions form continuous ranges across the nine parts:

| Part | Topic range | Count | Learning responsibility |
|---|---:|---:|---|
| 1 — Understanding the world and data | DNAI-001–12 | 12 | Reality, observation, representation, meaning and knowledge |
| 2 — Understanding computers and software | DNAI-013–26 | 14 | Digital representation, computing mechanisms, software and access |
| 3 — Working with data | DNAI-027–43 | 17 | Storage, databases, movement, processing, analytical platforms and operations |
| 4 — Organising and managing data | DNAI-044–57 | 14 | Architecture, ownership, products, interoperability, quality and governance |
| 5 — Learning from data and making decisions | DNAI-058–75 | 18 | Analytics, measurement, mathematics, statistics, evidence and decisions |
| 6 — Machine learning | DNAI-076–93 | 18 | ML framing, learning paradigms, training, model families, evaluation and deployment |
| 7 — Generative AI | DNAI-094–111 | 18 | Neural/sequence foundations, language models, generation, retrieval, evaluation and operations |
| 8 — Agents and AI applications | DNAI-112–122 | 11 | Human interaction, agent capabilities, tools, planning, state, workflows and control |
| 9 — Trustworthy data and AI | DNAI-123–132 | 10 | Security, privacy, governance, fairness, explainability, resilience, safety and compliance |
| **Total** | **DNAI-001–132** | **132** | |

The number is a planning inventory, not a production quota or a promise that all 132 concepts will necessarily remain separate after the detailed blueprint audit.

## 2. Sequence review

### Part 1 — Understanding the world and data

**Accepted.** Reality → observation → entities and relationships → data → information → context and meaning → knowledge is a strong first-principles progression. Types/values/units, representation, data organisation, metadata and schemas then move from meaning to how data is expressed and described.

Watchpoint for the topic audit: keep the distinction between data as a recorded representation, information as interpretation for a question, context as the conditions that shape meaning, and knowledge as an understanding supported by evidence and experience. These ideas are close and must not collapse into synonyms.

### Part 2 — Understanding computers and software

**Accepted.** Bits and bytes → hardware → memory/storage → operating systems/processes → programming languages → algorithms/data structures → software/services → networks/APIs → distributed systems/cloud/deployment abstractions → identity and access is a sensible progression from physical/digital foundations to software systems.

Watchpoint: distinguish memory from persistent storage; algorithms from programs and data structures; networks from APIs; cloud as a resource-delivery model from distributed systems; and identity fundamentals from later agent-specific permissions.

### Part 3 — Working with data

**Accepted.** The completed Pass 8 review already established a coherent practical sequence: storage and databases → modelling and query → ingestion and transformation → processing patterns and orchestration → analytical platforms and execution → testing and operations.

The DNAI-026 → DNAI-027 and DNAI-043 → DNAI-044 transitions are conceptually sound. No additions, removals or reordering are recommended.

### Part 4 — Organising and managing data

**Accepted at architecture level.** Architecture → domains/ownership → data products → Mesh/Fabric/self-service → contracts/catalogues/lineage → quality/observability/master/reference data → lifecycle/stewardship/governance moves from structure and responsibility into delivery, trust and ongoing management.

Watchpoint: DNAI-046 Data Products must begin with consumer need and outcome, not only publisher packaging. DNAI-047 Data Mesh and DNAI-048 Data Fabric should be taught as approaches/patterns, not mutually exclusive products or synonyms for data architecture. DNAI-052 lineage/provenance must remain distinct from the broader AI/data evidential traceability in DNAI-128.

### Part 5 — Learning from data and making decisions

**Accepted with a sequencing watchpoint.** Analytics, metrics and visualisation establish why data is interpreted; explicit mathematical foundations then prepare readers for probability, statistics and later ML. The four mathematical foundations are a justified addition for a beginner-facing book.

The order of Sampling (DNAI-067) and Descriptive Statistics (DNAI-068) should be tested against the actual teaching blueprints. The current order can work if sampling first establishes population/sample distinctions and descriptive statistics then explains how observed data are summarised. If the teaching drafts require sample summaries before sampling concepts, revisit this local order with evidence; no change is made now.

Watchpoint: keep mathematical optimisation (DNAI-064) distinct from decision analysis (DNAI-075), and statistical bias/confounding (DNAI-073) distinct from societal/model fairness (DNAI-126).

### Part 6 — Machine learning

**Accepted.** The sequence moves from AI/ML framing and problem definition through learning paradigms, data splits, model/loss concepts, training, generalisation and failure modes, then model families, embeddings, evaluation and deployment. It provides the conceptual bridge to neural networks and generative models.

Watchpoint: ensure DNAI-091 Vectors and Embeddings builds on, rather than repeats, DNAI-063 Vectors and Matrices. Keep model evaluation/calibration distinct from monitoring after deployment.

### Part 7 — Generative AI

**Accepted.** Neural/sequence foundations → tokens → language-model prediction → attention → transformers → foundation models → training/adaptation → context and prompting → decoding → retrieval/RAG → limitations/evaluation → inference economics → operations is a defensible conceptual route.

Watchpoint: the blueprint for DNAI-094 should give just enough neural-network and sequence-model grounding without prematurely teaching the transformer architecture. DNAI-111 should extend, not repeat, DNAI-093 ML deployment and DNAI-043 general data-system operations.

### Part 8 — Agents and AI applications

**Accepted.** Human-centred application design before agent architecture is a strong choice: it frames technology around human goals and meaningful control. The sequence then progresses through agent systems, the observe–reason–act loop, tools, planning, state/memory, workflows, multi-agent systems, MCP, permissions and evaluation.

Watchpoint: this part has the greatest risk of overlap among adjacent concepts. Preserve these distinctions:
- agent system vs the observe–reason–act loop;
- tool invocation vs MCP as a connection protocol;
- adaptive planning vs workflow orchestration;
- persistent agent memory vs the model's context window;
- data-pipeline orchestration vs agent/application workflow orchestration;
- general identity/access vs agent-specific capability limits, sandboxes and human approval.

MCP (DNAI-120) is a named protocol and therefore more time-sensitive than the surrounding conceptual topics. Its future blueprint should teach the durable client/server/tool-connection problem first, use MCP as a concrete protocol example, and avoid making the page a version-specific implementation guide. Reassess whether it still earns a standalone concept page when its blueprint is authored.

### Part 9 — Trustworthy data and AI

**Accepted.** Security and privacy precede governance, fairness, transparency, traceability, resilience, safety, risk controls and regulation. This creates a useful final synthesis without implying that trust is only considered after a system is built; the architecture already states that trust principles should recur throughout earlier parts.

Watchpoint: distinguish governance (roles, accountability and lifecycle oversight), risk assessment/control design, external regulation/compliance and operational safety/oversight. Keep DNAI-128 broader than data lineage alone.

## 3. Cross-topic boundary improvements recorded

The existing boundary table was useful but did not explicitly protect several important distinctions that will become vulnerable as the remaining blueprints are authored. The following boundary contracts have now been added to `KNOWLEDGE_ARCHITECTURE.md`:

- Data lineage/provenance (DNAI-052) vs provenance, auditability and reproducibility (DNAI-128).
- Data-system operations (DNAI-043), ML deployment/monitoring (DNAI-093) and generative-AI operations (DNAI-111).
- Human-centred AI applications (DNAI-112) vs agent systems (DNAI-113).
- General identity/access (DNAI-026) vs agent permissions, sandboxes and human approval (DNAI-121).
- APIs/interfaces (DNAI-022) vs data contracts/interoperability (DNAI-050).
- Data architecture (DNAI-044) vs Data Mesh and Data Fabric (DNAI-047/48).
- Agent systems vs the observe–reason–act loop (DNAI-113/114).
- Tool use vs MCP connections (DNAI-115/120).
- Planning vs workflow orchestration (DNAI-116/118).
- Agent state/memory vs model context windows (DNAI-117/DNAI-102).
- Data pipeline orchestration vs agent workflow orchestration (DNAI-038/DNAI-118).

These are teaching boundaries, not new concepts or architecture changes.

## 4. Part hand-offs

The eight transitions are sound at the level of the current architecture:

- Part 1 → 2: recorded representations become things computers encode and process.
- Part 2 → 3: computing mechanisms become practical data systems.
- Part 3 → 4: working systems require organisational ownership, shared meaning and accountability.
- Part 4 → 5: managed data becomes evidence for analysis and decisions.
- Part 5 → 6: statistical and mathematical foundations support learning from data.
- Part 6 → 7: generative AI builds on machine learning and deep learning.
- Part 7 → 8: generating an answer differs from an application that uses tools and pursues tasks.
- Part 8 → 9: greater capability and autonomy increase the importance of trust, security and oversight.

These transitions should be explained in concise part introductions or opening-page bridges, not by adding more concept pages.

## 5. Corrections made

- Added explicit cross-topic boundaries for overlaps that were not adequately documented.
- Replaced the stale “Current pilot” section with an accurate historical note about the original Data/Information pilot. Current production gates remain in `VISUAL_PRODUCTION_PLAN.md`.
- No topic was added, removed, renumbered or reordered.
- No existing topic blueprint, reader page or approved image was changed in this pass.

## 6. Deferred checks

The following require actual topic teaching text and cannot be settled by the contents list alone:

1. Part 5 sampling/descriptive-statistics order.
2. The exact depth and prerequisite load of the four mathematical foundations.
3. Whether MCP remains a standalone concept after its blueprint is developed.
4. Whether the DNAI-112/DNAI-113 and DNAI-115–121 boundaries are sufficiently distinct in the teaching drafts.
5. The balance between data governance, AI governance, risk controls, safety and compliance.
6. Whether any of the 132 concepts should merge or split after full teaching blueprints exist.

These remain watchpoints, not blockers or approved changes.

## 7. Pass outcome

**Pass 2 is complete.** The canonical 132-concept architecture remains intact. The nine-part journey is coherent at macro level, the mathematics bridge is justified, and the important overlaps identified in this review are now explicit boundary contracts.

This pass does not claim that every topic blueprint has been authored or that every teaching responsibility has been verified in prose. That is the purpose of the next pass.

**Next:** Pass 3 — topic-blueprint audit, beginning with the existing 45 blueprints and checking their teaching content, boundaries, metadata, approval state and visual briefs.

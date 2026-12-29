# Whole-Book Readiness Pass 14 — Dependency and Boundary Audit, DNAI-001–132

**Project:** The Visual Handbook of Data & AI — Ankit Rathi / From Data To Decisions  
**Date:** 29 December 2026  
**Scope:** Live prerequisite declarations, earlier-concept references, cross-topic boundaries, sequence and conceptual hand-offs across all 132 topic blueprints; canonical Knowledge Architecture; findings from Passes 04 and 09–13 and prior holistic audits.  
**Status:** Audit complete; corrective recommendations documented. No author-approved blueprint wording or approval state changed.

## Audit method

Fetched the live recursive repository tree and confirmed 132 topic blueprint files. Reviewed prerequisite and “earlier ideas it relies on” declarations across the concept set and cross-checked known dependency watchpoints against the canonical sequence and teaching-boundary descriptions.

Categories used:
- **Essential prerequisite:** without the earlier idea, the core explanation is likely not understandable on first encounter; a brief inline definition would not adequately resolve the gap.
- **Helpful context:** supports richer understanding, but a beginner can follow the concept with a short local explanation or example.
- **Related / downstream connection:** useful to mention or link, but not a gate to understanding the present concept.
- **Forward reference:** introduced before a later topic that develops the referenced idea. Valid when previewed as context and not assumed known.
- **Boundary / conceptual overlap:** shared vocabulary or workflow context but different central teaching responsibilities.

Prerequisite metadata sometimes groups these categories together. The main recommendation is clearer classification—not a rigid prerequisite graph or a single strict linear course.

## Executive outcome

- **Architecture retained:** nine Parts and 132 concepts; no add, remove, split, merge, renumber or reorder recommendation.
- The sequence is broadly coherent: first principles → computer/software foundations → data systems → organisational data → analytics/math/statistics/decisions → ML → GenAI → agentic applications → trustworthy data and AI.
- The main risks are over-declared prerequisites and Part 9's mutually referring trust concepts, which form a useful framework but should not be treated as a strict serial prerequisite chain.
- Several prerequisite fields include context that the concept itself can introduce in one sentence. A small Essential / Helpful / Related classification would improve clarity where useful.
- No teaching text, visual brief, Part sequence, approval, artwork or reader-page status changed.

## Confirmed watchpoints and recommendations

### 1. DNAI-075 Decision Analysis — calculus is not essential

Current prerequisite list includes DNAI-064 Calculus, Gradients and Optimisation alongside analytics, metrics, probability, estimation, hypothesis testing, causal reasoning, experiments, bias/confounding and forecasting.

**Finding:** General decision analysis can be taught with alternatives, objectives, constraints, consequences, uncertainty, expected values and trade-offs without calculus.

**Recommendation:** Mark DNAI-064 **helpful / optional technical extension**, not essential. Classify other prerequisites according to the depth actually used; provide a concise local reminder where needed. Do not imply optimisation is a prerequisite for structured decision-making.

### 2. DNAI-076 AI/ML/Deep Learning — prerequisite list is too broad as a gate

Current list includes DNAI-004 Data, DNAI-007 Knowledge, DNAI-018 Algorithms, DNAI-058 Analytics, DNAI-061 Mathematical Thinking, DNAI-065 Probability, DNAI-067 Sampling and DNAI-075 Decision Analysis.

**Finding:** The broad AI/ML taxonomy and distinction between rule-based AI, machine learning and deep learning can be understood conceptually without prior mastery of sampling, decision analysis or probability. Those ideas become increasingly useful in later ML mechanisms, evaluation and training.

**Recommendation:** Split into a small essential conceptual foundation (data and computation/algorithm intuition, briefly defined) and helpful context (analytics, math, probability, sampling, decision analysis). Avoid implying a beginner must complete all of Part 5 before understanding AI/ML/DL. Later technical ML concepts can name stronger prerequisites individually.

### 3. DNAI-105 Information Retrieval and Semantic Search — embeddings should not be a gate

Current prerequisite list includes DNAI-091 Vectors and Embeddings.

**Finding:** Retrieval/search can be explained with lexical/keyword, metadata, structured, semantic and hybrid methods. Embeddings are one approach to semantic representation, not a universal prerequisite.

**Recommendation:** Classify DNAI-091 as **helpful for embedding-based retrieval**. Database/query concepts are useful context; introduce them locally if the example depends on them. Preserve the approved decision that embeddings are not a hard prerequisite for general semantic retrieval.

### 4. DNAI-107 RAG — vector search should not be a universal prerequisite

Current prerequisite list includes DNAI-106 Vector Search.

**Finding:** RAG combines retrieval with generation; retrieval can use keyword, metadata, database, vector or hybrid methods. Vector search is not the only retrieval strategy.

**Recommendation:** Keep DNAI-105 Information Retrieval as the principal retrieval foundation; mark DNAI-106 **helpful implementation pattern**, not essential to RAG's general definition. Include a brief lexical or hybrid example and explain vector search as one common option. Preserve the distinction between retrieval, supplied context and generated output.

### 5. Part 9 DNAI-123–132 — reciprocal and forward prerequisite references

Current Part 9 metadata uses later concepts as prerequisites for earlier concepts. Examples:
- DNAI-123 Threat Modelling references DNAI-124 Privacy and DNAI-131 Risk Controls.
- DNAI-124 Privacy references DNAI-123 Security, DNAI-125 Governance and DNAI-132 Compliance.
- DNAI-125 Governance references DNAI-126 Fairness, DNAI-131 Risk and DNAI-132 Compliance.
- DNAI-126 Fairness references DNAI-123 Security, DNAI-125 Governance and DNAI-131 Risk.
- DNAI-127 Transparency/Interpretability/Explainability references DNAI-128 Provenance, which follows it; “feature importance” is also named in its prerequisite line but is not a standalone concept ID in the canonical architecture and needs a local definition or clear source-concept reference.
- DNAI-128 Provenance references DNAI-123 Security and DNAI-125 Governance.
- DNAI-129 Robustness/Reliability/Resilience references DNAI-122 Agent Recovery, a preceding Part 8 concept, plus monitoring and operations.
- DNAI-130 Safety/Oversight references DNAI-132 Regulation, a later concept.
- DNAI-131 Risk Assessment references DNAI-126 Fairness, DNAI-130 Safety and DNAI-132 Compliance, all later concepts.
- DNAI-132 Regulation/Compliance references DNAI-128 Auditability and DNAI-131 Risk Assessment.

**Finding:** These are legitimate relationships in a trust framework, but not all are one-way learning prerequisites. Taken literally, they create cycles and forward dependencies that contradict the approved order.

**Recommendation:** Treat Part 9 as a **progressive framework with cross-links**, not a strict prerequisite chain. Identify the minimum ideas needed for each concept's core responsibility, define shared terms locally, and mark later concepts as related / later connection rather than prerequisite. Preserve DNAI-123–132 order. Part 9 synthesis should explain that these responsibilities interact, rather than imply readers must master all trust topics before learning any one of them.

### 6. Part 8 DNAI-113–122 — generally coherent, mostly helpful cross-dependencies

- DNAI-113 Agentic Systems uses DNAI-112 human-centred applications as helpful foundations; appropriate, not a hard prerequisite.
- DNAI-114 feedback loop and DNAI-116 planning/task decomposition reference DNAI-113 as helpful context; each can be explained independently with the agent connection introduced locally.
- DNAI-115 tool use/function calling appropriately needs API/interface context DNAI-022 and benefits from DNAI-113.
- DNAI-117 state/context/memory appropriately references DNAI-102 context window and DNAI-113; preserve distinctions among model context, app state and persistent memory.
- DNAI-118 workflow/orchestration references DNAI-038 pipelines and DNAI-113; pipeline vocabulary is helpful, but agent orchestration must remain distinct.
- DNAI-119 multi-agent systems benefits from DNAI-113 and DNAI-116.
- DNAI-120 MCP appropriately uses DNAI-022 APIs and DNAI-115 tool connection as foundations; protocol-specific claims remain a Pass 16 source-check.
- DNAI-121 permissions/sandboxes/human approval connects DNAI-026 identity/access, DNAI-112 human-centred interaction and DNAI-115 tools.
- DNAI-122 agent evaluation/reliability/failure recovery connects DNAI-109 GenAI evaluation, DNAI-111 operations, DNAI-113 agents and DNAI-121 controls. This is a sound synthesis if each is briefly recalled rather than requiring specialist mastery.

**Recommendation:** Retain Part 8 sequence; classify most system/agent concepts as helpful context unless the local example needs a mechanism. Maintain the distinction between tool proposal, permission and execution, and between agent reasoning loops and conventional workflow orchestration.

### 7. Part 4 DNAI-047 Data Mesh — DNAI-049 is later context, not prerequisite

The live DNAI-047 prerequisite list is DNAI-044–046; its body correctly introduces the self-service-platform principle briefly and DNAI-049 develops it later.

**Finding:** Current live prerequisite metadata is aligned. The earlier concern is resolved as a historical watchpoint; do not reintroduce DNAI-049 as a prerequisite.

**Recommendation:** Keep DNAI-049 as a later development / cross-reference. Explain the principle briefly within DNAI-047's four-principle model.

### 8. Part 2–4 technical dependencies — mostly plausible, but avoid blanket mastery requirements

Declared dependencies across computing, databases, ingestion/transformation, pipelines, architecture, data products, contracts, lineage, quality, observability and governance generally follow the canonical progression.

Keep these boundary pairs explicit:
- DNAI-009 representation/formats/encoding vs DNAI-010 organisation categories; DNAI-011 metadata vs DNAI-012 schema/semantics/vocabulary.
- DNAI-014 hardware roles vs DNAI-015 memory/storage; DNAI-016 OS/processes vs DNAI-017 programming languages and DNAI-020 software/apps/services.
- DNAI-018 algorithms (procedure) vs DNAI-019 data structures (organisation); neither requires a specific programming language.
- DNAI-021 network/protocol vs DNAI-022 API/interface vs DNAI-023 distributed coordination and partial failure.
- DNAI-027 files/object storage vs DNAI-028 database/DBMS; DNAI-029 domain data model vs DNAI-030 relational tables/keys/constraints vs DNAI-031 non-relational database patterns.
- DNAI-033 ingestion vs DNAI-034 transformation vs DNAI-035 ETL/ELT; DNAI-036 batch vs DNAI-037 streaming/events/CDC vs DNAI-038 pipeline orchestration.
- DNAI-039 storage/analytical platform patterns vs DNAI-040 format/partition/compression vs DNAI-041 distributed query execution.
- DNAI-042 system/data testing vs DNAI-043 production operation; DNAI-053 quality/validation vs DNAI-054 operational observability.
- DNAI-044 architecture vs DNAI-045 domain ownership vs DNAI-046 product vs DNAI-047 Mesh vs DNAI-048 Fabric vs DNAI-049 platform.
- DNAI-051 catalogue/glossary vs DNAI-052 lineage/provenance; DNAI-055 master/reference data vs DNAI-056 lifecycle/retention vs DNAI-057 stewardship/governance.

**Recommendation:** Most prerequisite lists are useful scaffolds, but some should be labelled helpful or handled through local explanation. Avoid teaching the same full definition in multiple concepts; use a one-line recall and link to the canonical home.

### 9. Part 5–6 statistics, math and ML — sequence sound, technical gates should be scoped

- DNAI-061–064 build a sensible math progression, but not all downstream concepts require the full sequence. Probability and distributions should be taught as conceptual tools before formal mathematical mastery.
- DNAI-067–074 provide a sensible statistical/evidence progression. The full list of prior statistical topics on DNAI-075 is reasonable as a synthesis map but should not make every item a strict barrier if a short recap is enough.
- DNAI-078/079 supervised and unsupervised learning share problem framing but neither is necessarily a strict prerequisite to the other.
- DNAI-080 reinforcement learning benefits from algorithms/probability and the ML map, but is not a required stage before all ML.
- DNAI-081 train/validation/test split is central to model evaluation; supervised-learning framing is helpful but can be locally introduced.
- DNAI-083 training/optimisation needs gradient intuition for a gradient-based example; DNAI-064 calculus is not necessarily essential to a high-level training-loop explanation if gradient is defined visually. Keep gradient/descent direction technically correct.
- DNAI-084–093 build coherently on training, generalisation and evaluation; each should introduce only the specific model/task terms required by its example.
- DNAI-089 clustering/dimensionality reduction and DNAI-091 embeddings should not imply all dimensionality reduction or retrieval is unsupervised or embedding-based.

**Recommendation:** Preserve order and technical progression, but label prerequisites by the actual depth needed for the concept's own central model—not expert implementation requirements.

### 10. Part 1 foundations — avoid circularity through context, not prerequisites

DNAI-001–008 form a sound reality/observation/measurement/entity/data/information/context/knowledge/type progression. DNAI-009–012 extend representation, organisation, metadata and shared schema/meaning.

**Recommendation:** Keep foundational hand-offs lightweight and forward-facing. Later technical topics can refer back without re-teaching entire pages. Preserve DNAI-004/005/006 boundaries: data as recorded representation; information as interpreted meaning; context as conditions shaping interpretation.

## Boundary and graph-health disposition

- **No confirmed sequence violation requiring architecture change** was found.
- Classification issue: DNAI-064 is over-strong as prerequisite for DNAI-075.
- Scope/classification issue: DNAI-076 has a broad conceptual prerequisite list; split essential vs helpful.
- Classification issue: DNAI-091 embeddings are over-strong as gate for DNAI-105; DNAI-106 vector search is over-strong as gate for general DNAI-107 RAG.
- Cycle risk: Part 9 cross-topic trust links should not be strict prerequisites.
- Terminology reference issue: DNAI-127 mentions “feature importance” without a canonical standalone concept ID; define locally or cite the proper source concept.
- DNAI-047 live prerequisite declaration is sound; DNAI-049 remains later context.
- This audit did not build a machine-readable DAG or run automated cycle detection against a formal dependency file; it reviewed live declarations and their semantic/sequence implications. A formal graph register is not recommended unless future updates show a maintenance problem.

## Recommended disposition by category

| Category | Recommendation |
|---|---|
| Essential prerequisites | Retain only where first-encounter understanding genuinely depends on prior concept; explain missing bridge locally |
| Helpful context | Label as helpful; do not block reading or imply expert mastery |
| Related concepts | Short cross-reference/recall, not prerequisite metadata |
| Later concept | Preview lightly, then link forward; do not assume prior knowledge |
| Part 9 trust topics | Interacting framework, not strict serial prerequisite chain |
| Part 8 agent concepts | Keep sequence; classify foundations as helpful unless local example needs them |
| Part 5/6 math/statistics | Teach only depth needed for the concept's central model; distinguish intuition from formal technique |

## Next pass

**Pass 15 — Terminology and Example Continuity Audit across all 132 concepts.** Carry forward dependency classifications, Part 9 cross-links, DNAI-127 “feature importance” wording and concept boundary pairs. Check whether terms and examples reinforce one another without repetition, hidden prerequisites or inconsistent definitions.

## Approval and production boundary

This audit records recommended classifications and clarifications; it is not author approval to edit existing approved blueprints. No blueprint text, prerequisite field, visual brief, concept order, Part membership, artwork, reader page, approval or publication status changed. No image generation or production release is authorised.

## Coverage and limitations

Confirmed all 132 live topic blueprint files and reviewed prerequisite declarations, earlier-concept references, canonical order and known cross-range boundaries. This is a semantic dependency/boundary audit, not sentence-by-sentence copy-edit, external technical-source audit, full companion-page review, pixel/print proof or reader study. Formal automated graph-cycle analysis remains out of scope because no canonical machine-readable dependency graph currently owns these declarations.

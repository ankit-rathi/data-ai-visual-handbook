# Whole-Book Readiness Pass 13 — SME and Beginner-Teaching Audit, DNAI-100–132

**Project:** The Visual Handbook of Data & AI — Ankit Rathi / From Data To Decisions  
**Date:** 29 December 2026  
**Scope:** SME and beginner-teaching audit of DNAI-100–132: model training/adaptation/context, GenAI use and operations, agentic systems, and trustworthy data/AI concepts.  
**Status:** Audit complete; recommendations recorded; prior author approval and artwork/publication states preserved.

## Findings

### GenAI concepts and operations (DNAI-100–112)
- DNAI-100 pre-training should stay distinct from fine-tuning and inference; explain the broad training objective without implying every model uses the same corpus, objective or training recipe.
- DNAI-101 fine-tuning, instruction tuning and alignment are related but not synonyms. Alignment is a broader, imperfect goal influenced by whose preferences and constraints are represented; it does not guarantee truth, safety or compliance.
- DNAI-102 context window and positional information are distinct. The context budget can include instructions, user input, history, retrieved documents/tool outputs and generation depending on system; exact accounting varies. Persistent application memory is DNAI-117, not context-window capacity.
- DNAI-103 prompting changes the input at use time, not model weights. Clear prompts may reduce ambiguity but cannot guarantee factuality or control; preserve the boundary with fine-tuning, retrieval and agent/tool execution.
- DNAI-104 sampling/temperature/decoding needs implementation caveats: temperature changes distribution sharpness in common implementations but effects and supported controls vary; decoding is the selection procedure, not the model's knowledge or factual verification.
- DNAI-105 information retrieval/semantic search must include lexical, metadata, semantic and hybrid methods. Embeddings are helpful in some approaches, not a universal prerequisite; retrieval quality and source relevance need evaluation.
- DNAI-106 vector search is a search method over vector representations, not a synonym for semantic search or a vector database. Approximate methods trade exactness for speed and may need recall/latency evaluation.
- DNAI-107 RAG links retrieval with generation and supplied evidence; it does not guarantee grounded answers, freshness, citation correctness, access permissions or truth. Preserve retrieval/source boundaries and failure modes.
- DNAI-108 hallucination/model limitation is not one single defect mechanism; fluent outputs can be unsupported, false or mismatched. Do not imply hallucination can be eliminated by prompting or RAG.
- DNAI-109 GenAI evaluation should include task quality, factuality/grounding, safety, robustness, latency/cost and human judgement as appropriate; no single score or judge is definitive.
- DNAI-110 inference/cost should connect request workload, model/service choices, token/context, throughput, latency and compute/energy trade-offs without treating vendor pricing or performance as timeless.
- DNAI-111 deployment/operation of GenAI systems extends general ML operations with prompt/model/version control, output-quality and safety signals, retrieval/tool dependencies and human escalation. It must not repeat DNAI-093 predictive model deployment or imply automatic retraining.
- DNAI-112 human-centred AI applications should preserve user goals, agency, transparency, accessibility, interaction quality and meaningful control. It is distinct from agents that pursue multi-step goals and execute tools.

### Part 8 — agentic systems (DNAI-113–122)
- The topic boundary plan is coherent: agent system (113), feedback loop (114), tool/function call (115), planning/decomposition (116), state/context/memory (117), orchestration/workflows (118), multi-agent coordination (119), MCP connections (120), permission/sandbox/human approval (121), and system-level evaluation/recovery (122).
- Keep agentic AI distinct from reinforcement learning, chatbots, a language model alone, and conventional deterministic workflow automation. “Agent” is an umbrella label with varying degrees of autonomy; state the chosen working definition and avoid universal architecture claims.
- Tool proposal versus validated execution/authorisation is an essential safety distinction; tool results may fail, have side effects or contain untrusted content.
- Planning is adaptive and provisional; task decomposition is not guaranteed optimal and must connect to dependencies, checks and recovery.
- DNAI-117 must distinguish current prompt/context window, application-managed state, persistent memory and retrieval; “memory” is overloaded and should be defined per layer.
- DNAI-118 orchestration is the control of dependencies, timing, state and recovery; it is not necessarily the agent's reasoning loop or a pipeline transformation.
- DNAI-119 multi-agent systems need explicit role/coordination, communication, shared-state and conflict costs; multiple agents do not automatically improve outcomes.
- DNAI-120 MCP is one protocol for tool/context connection, not a universal requirement or guarantee of compatibility, safety or permissions. Verify exact protocol claims in Pass 16 because the standard evolves.
- DNAI-121 human approval must be meaningful, risk-based and informed; sandbox/least-privilege boundaries can be misconfigured or incomplete.
- DNAI-122 evaluates task completion, tool actions, constraint compliance, cost/latency, recovery and handoff over multiple steps; small benchmarks and model-judge scores are not definitive.

### Part 9 — trustworthy data and AI (DNAI-123–132)
- The sequence separates threat modelling, privacy, governance, fairness, transparency, provenance/auditability, robustness, safety/oversight, risk controls and regulation/compliance. Preserve these distinct responsibilities and show how they apply across the lifecycle rather than as one final checklist.
- DNAI-123 security/threat modelling should keep assets, actors, trust boundaries, attack paths and mitigations connected; a threat model is not exhaustive or a guarantee.
- DNAI-124 privacy, consent and minimisation should not imply consent is always the sole lawful basis or freely given; anonymisation can be imperfect and requirements are context/jurisdiction-specific.
- DNAI-125 governance is roles, policies, decision rights and oversight across lifecycle, not only a committee/document; it must stay distinct from external legal compliance (132) and risk assessment/control (131).
- DNAI-126 fairness/bias should name affected groups, outcomes and trade-offs; no single fairness metric resolves every context. Distinguish statistical bias (DNAI-073) from social/system fairness and avoid asserting neutrality from model design alone.
- DNAI-127 transparency, interpretability and explainability are related but not identical. An explanation may be partial, audience-dependent or misleading; do not equate an explanation with proof of causation or model correctness.
- DNAI-128 provenance/auditability/reproducibility should connect evidence and versioned inputs/model/code/prompt/process to later inspection; perfect reproducibility can be limited by nondeterminism, changing services and access to artifacts.
- DNAI-129 robustness/reliability/resilience should distinguish stable performance under variation, consistent operation and recovery/adaptation after disruption; no single stress test proves robustness.
- DNAI-130 safety, misuse and oversight should distinguish intended use, foreseeable harm, malicious/abusive use, control and intervention. A policy prompt or test alone does not guarantee safety.
- DNAI-131 risk assessment/control should identify affected parties, severity, likelihood/uncertainty, control owner and residual risk; scores are estimates and low-probability severe harm may still warrant action.
- DNAI-132 regulation/compliance must be qualified by jurisdiction, sector, role, use, risk class and date. Avoid presenting one law/framework or vendor checklist as universal; primary-source and qualified legal review belong in Pass 16.

## Cross-range and beginner-teaching concern

The Part 8/9 files use a deliberately compact, standardised authoring shell. It preserves identity, purpose, teaching shape, central idea, core teaching, example, limitations, boundaries, visual brief and companion-page role. However, the “Beginner-friendly explanation” fields are often one sentence that repeats the Purpose or Central idea, and the generic “Why it matters” language repeats across many concepts. The detailed Core teaching/example/limits carry most of the substance.

**Recommendation:** In Pass 20 (companion-text alignment) or a targeted author-approved editorial revision, replace repeated boilerplate with concept-specific plain-language explanations, examples and reader questions. Do not expand every blueprint mechanically or impose a fixed word count. Because Pass 07/08 approval is explicit, this is a proposed improvement—not an unapproved edit in this audit.

## Recommendations / dispositions

1. Retain the nine-Part / 132-concept architecture and distinct topic responsibilities.
2. No new concept, split, merge, renumbering or Part reorder is justified by this pass.
3. Pass 14 should classify all essential/helpful prerequisites and check Part 8/9 dependencies; do not treat “helpful” prerequisites as gates.
4. Pass 15 should reconcile terms for context, memory, tool, function call, workflow, orchestration, agent, multi-agent, MCP, oversight, governance, risk, safety, fairness, explainability, auditability and compliance.
5. Pass 16 should source-check evolving model/agent/MCP claims and all jurisdiction/date-sensitive legal/regulatory material using primary sources.
6. Pass 20 should improve reader-facing explanations and ensure companion pages deepen the visual rather than fill a missing core explanation.

## Approval and production boundary

This is a technical/editorial audit, not author acceptance of proposed revisions. Existing author approvals remain intact. No blueprint, visual brief, image, reader page, concept sequence, approval or publication status changed. No image generation or production release is authorised.

## Coverage and limitations

Reviewed the live blueprint range 100–132 and governing standards at SME/teaching-design level, incorporating Pass 06–08 author decisions and prior approvals. This is not a complete external-source fact-check, line-by-line reader-page audit, image proof or user study.

**Next:** Pass 14 — Dependency and Boundary Audit across all 132 concepts.
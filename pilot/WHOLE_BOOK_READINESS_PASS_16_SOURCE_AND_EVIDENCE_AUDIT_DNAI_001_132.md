# Whole-Book Readiness Pass 16 — Source and Evidence Audit (DNAI-001–132)

**Project:** The Visual Handbook of Data & AI  
**Author / brand:** Ankit Rathi / From Data To Decisions  
**Date:** 29 December 2026  
**Status:** Audit completed; source-readiness findings and verification plan recorded. No approved teaching content silently edited.  
**Scope:** Source/evidence readiness, claim qualification, citation expectations, time-sensitive and jurisdiction-dependent assertions, and high-risk technical claims across the canonical 132-concept blueprint set.  
**Repository basis:** Live topic blueprint inventory DNAI-001–132; Project Bible; Knowledge Architecture; Roadmap and Handoff; Readiness Passes 10–15; sampled direct review of foundational, data-system, analytics, ML, GenAI, agent and trust blueprints; prior detailed SME audit findings.  
**Important scope statement:** This is a whole-book **source-readiness and evidence-risk audit**, not a claim that every sentence across 132 concepts has been independently matched to a primary source. The live repository does not provide a consistent, complete claim-to-source bibliography for all 132 blueprints. No full line-by-line external verification or exhaustive reference extraction was completed in this pass.

## 1. Executive result

The book's concept architecture and teaching approach remain sound. The blueprints generally demonstrate good evidence discipline through explicit assumptions, limits, boundary statements, and avoidance of universal guarantees. This is especially visible in probability/statistics, data-system operation, model evaluation, retrieval, agent permissions, security and regulation topics.

**The principal gap is traceability, not a finding that the whole book is factually wrong:** the repository needs a controlled way to attach authoritative evidence to claims that are specific, contentious, fast-changing, quantitative, implementation-dependent or legally consequential. Conceptual explanations of stable fundamentals may not need a citation on every sentence, but they still need technically correct definitions and references available for editorial verification.

No concept addition, removal, split, merge, renumbering or reorder is recommended.

## 2. Evidence-readiness findings

### A. Stable first-principles concepts — lower external-source risk, retain technical review
DNAI-001–020 introduce reality/observation, measurement, entities, data/information, representation, binary, hardware, operating systems, programming and algorithms. These are mostly stable conceptual topics and beginner examples.

**Evidence expectation:** verify technical definitions and any numeric/unit/encoding examples against dependable textbooks, standards or official technical documentation. Cite when a claim depends on a specific encoding, hardware behaviour, formal definition or implementation. Keep philosophical framing clearly distinguished from an empirical claim.

### B. Networking, systems and data platforms — implementation and vendor caveats
DNAI-021–057 cover networks/protocols, APIs, distributed systems, cloud/container/serverless, identity/access, databases, ingestion/transformation, ETL/ELT, batch/stream/CDC, orchestration, architecture, Mesh/Fabric/platforms, catalogues, lineage, quality, observability, master/reference data, retention and governance.

**Evidence expectation:** use protocol/standards documents and vendor-neutral technical references for protocol roles, failure semantics, data formats, storage/query behaviour and security mechanisms. Treat cloud/serverless characteristics, product capabilities, architecture patterns and performance/cost claims as implementation-dependent. Do not present a vendor feature or a popular architecture as a universal definition or guarantee.

### C. Analytics, mathematics and statistical reasoning — high precision in wording
DNAI-058–075 cover analytics types, metrics/KPIs, visualisation, mathematics, probability, distributions, sampling, descriptive statistics, estimation, hypothesis testing, correlation/regression/causation, experiments, bias/confounding, forecasting and decision analysis.

**Evidence expectation:** use authoritative statistical/methodological texts for definitions and interpretation. Claims about p-values, confidence/coverage, significance, effect size, randomisation, causal inference, forecast uncertainty, expected value and decision rules must preserve their assumptions and framework. A simplified example should be labelled as such and not silently generalised into a real-world guarantee.

Existing SME audits already flag the following as important safeguards:
- p-values are conditional on the null model and assumptions; they are not the probability the null is true.
- Statistical significance is not effect size, practical importance or causal proof.
- Random sampling and random assignment are different.
- Regression coefficients are not inherently causal.
- Forecasts are uncertain and evaluation must respect time order.
- Expected value is one decision tool, not a universal choice rule.

### D. Machine learning — claims depend on task, data and evaluation design
DNAI-076–093 cover AI/ML/DL, problem framing, learning paradigms, data splits, models/parameters/loss, training, generalisation, overfit/underfit, leakage, shift/drift, task families, embeddings, evaluation/calibration and deployment/monitoring.

**Evidence expectation:** cite authoritative ML textbooks, peer-reviewed sources or primary technical documentation when explaining algorithms, formal metrics, training procedures or benchmark claims. State the task, data and evaluation setting. Avoid universal claims about what “the model” learns, what a metric proves, whether a method is unbiased, or whether a benchmark result transfers to production.

Already identified safeguards:
- Keep training, validation and test roles distinct; repeated tuning on test data compromises independence.
- Split design must account for time, groups, leakage, representativeness and imbalance.
- Generalisation is not guaranteed by a held-out score.
- Calibration, ranking, classification performance and decision usefulness are different.
- Distribution shift and model drift are related but distinct.
- Embeddings and dimensionality reduction are not universal prerequisites for all retrieval or learning methods.

### E. Generative AI — rapidly evolving practice and service-specific claims
DNAI-094–112 cover neural/sequence models, tokenisation, language models, attention, transformers, foundation/LLM/multimodal models, pre-training, fine-tuning, alignment, context windows, prompting, decoding, retrieval, vector search, RAG, hallucinations, evaluation, inference/cost, operations and human-centred applications.

**Evidence expectation:** separate foundational mechanism from current model/service behaviour. Cite primary papers or official technical documentation for architecture, training objective, context limit, supported controls, tool capabilities, benchmark numbers, model release details, cost/latency/energy figures and claimed performance. Mark dates/versions and scope. Do not imply all models use one recipe or share one capability.

Existing audit safeguards:
- Pre-training, fine-tuning, instruction tuning and alignment are related but not interchangeable.
- Context capacity is not persistent application memory; exact token accounting depends on system.
- Prompting can reduce ambiguity but does not guarantee truth, control or safety.
- Temperature/decoding behaviour and exposed controls vary by implementation.
- Retrieval can be lexical, metadata-based, semantic or hybrid; vector search is one approach.
- RAG does not guarantee grounding, freshness, citation correctness, permission safety or truth.
- No single GenAI evaluation score or judge is definitive.
- Vendor pricing and performance are not timeless.

### F. Agents and AI applications — protocol, product and autonomy claims need precision
DNAI-113–122 cover agentic systems, observe–reason–act, tools/function calling, planning, state/context/memory, workflow orchestration, multi-agent systems, MCP, permissions/sandboxes/human approval and agent evaluation/recovery.

**Evidence expectation:** use protocol specifications, official documentation, implementation details and reliable empirical research for concrete claims. Date/version any protocol behaviour, compatibility, API, capability, benchmark or deployment claim. Clearly distinguish a standard/protocol from a product, a tool from the model, a proposed action from an authorised execution, and a bounded workflow from greater autonomy.

Avoid claiming:
- An agent loop is inherently autonomous, iterative or reliable.
- MCP or another protocol makes a tool safe, trustworthy, compatible or authorised.
- Tool descriptions or model-generated intent constitute permission.
- Multi-agent systems necessarily outperform single-agent or deterministic workflows.
- Memory/state approaches are equivalent across implementations.

### G. Trustworthy data and AI — high-stakes, context-dependent and sometimes legal
DNAI-123–132 cover security/threat modelling, privacy/consent/minimisation, governance, fairness/bias, transparency/interpretability/explainability, provenance/auditability/reproducibility, robustness/reliability/resilience, safety/misuse/oversight, risk assessment/controls and regulation/compliance.

**Evidence expectation:** use primary legislation/regulator publications, recognised standards, official frameworks, peer-reviewed methods and appropriately scoped technical sources. Record jurisdiction, effective/revision date, applicability, role and system context for legal or standards claims. Distinguish normative recommendations from binding requirements and explanatory models from formal compliance obligations.

Specific controls:
- Do not present a fairness metric as universally sufficient or fairness as context-free.
- Distinguish interpretability, explainability, transparency, provenance and auditability.
- Do not claim robustness, reliability, resilience or safety from one test or score.
- Threat models and risk assessments are useful abstractions, not exhaustive guarantees.
- A governance policy or vendor assertion does not establish legal compliance.
- Laws differ by jurisdiction, sector, role, risk category and date; legal advice may be needed for application to a real deployment.

## 3. Source and citation gaps

1. **Claim-to-source traceability:** the repository has no complete, consistent bibliography or evidence ledger covering every concept's technical claims and examples.
2. **Source types:** a future review needs to distinguish primary standards/specifications, official regulator or vendor documentation, peer-reviewed research, textbooks, secondary explainers and illustrative examples.
3. **Time sensitivity:** model/service capabilities, pricing, protocol versions, benchmarks, cloud implementation details and AI law/standards can change; a citation without a date/version may become misleading.
4. **Quantitative claims:** any numerical result, benchmark, prevalence/risk estimate, cost/performance claim or example presented as empirical needs its source, context, units and method. Purely hypothetical example values should be marked illustrative.
5. **Legal/standards statements:** identify jurisdiction, document/version, publication/effective date and whether the statement is law, regulator guidance, standard, framework or project recommendation.
6. **Definition claims:** overlapping terms should be sourced or explicitly presented as the book's practical teaching definition, not falsely attributed to a single universal formal definition.
7. **Images and companion pages:** visual notes must not introduce unsupported facts, numbers, named standards, product behaviour or stronger claims than the approved blueprint. Companion pages should carry references and qualifications that would clutter the visual.

## 4. Recommended evidence ledger (future editorial workflow)

Do not create 132 separate source dumps or force a citation on every sentence. Use a lightweight table or blueprint section for claims that need traceability:

| Field | Purpose |
|---|---|
| Concept ID and claim | Identify the specific assertion, not just the topic |
| Claim type | Definition / mechanism / quantitative / empirical / implementation / legal / normative |
| Source and link | Traceable source; prefer primary or authoritative |
| Source authority | Standard/specification, regulator, primary research, textbook, official docs, secondary source |
| Version/date/jurisdiction | Preserve time and scope |
| Evidence note | What the source supports and what it does not |
| Editorial disposition | Verified / qualified / replace / needs author decision / illustrative |
| Review date | Revisit evolving claims |

A single authoritative source may support multiple closely related claims, but the ledger should point to the specific assertion and scope.

## 5. Priority verification queue

**Priority 1 — legal, standards and high-stakes claims**
- DNAI-123–132: security/privacy/governance/fairness/explainability/provenance/robustness/safety/risk/regulation. Identify any specific law, standard, regulator, framework or compliance obligation and verify its current scope and date.
- DNAI-026, 121 and 123–124: identity/access, permissions, security and privacy claims involving real-world controls or threat statements.

**Priority 2 — rapidly changing technology and service claims**
- DNAI-094–112 and 113–122: current model architectures/capabilities, context limits, decoding controls, RAG and retrieval behaviour, model/service evaluation, cost, operations, MCP versions/compatibility and agent execution.
- DNAI-024–025 and 039–049: cloud/serverless/container characteristics, platform capability and architecture claims where implementation or vendor matters.

**Priority 3 — quantitative/statistical and empirical assertions**
- DNAI-061–075 and 077–093: formulas, probability/statistical interpretation, causal claims, benchmark results, ML metric definitions and performance evidence.
- Any specific numerical examples across the book that could be mistaken for observed real-world data.

**Priority 4 — stable foundational technical definitions**
- DNAI-001–023, 027–057, and remaining stable conceptual claims: check technical definitions, protocol/format specifics and examples; cite formal or implementation-specific details while keeping conceptual teaching accessible.

## 6. Primary-source families to consult

This list is a source strategy, not a claim that every document below was checked against every blueprint in this pass:

- **Networking, data formats and software protocols:** relevant IETF RFCs, W3C specifications, ISO/IEC standards where applicable, and official protocol documentation.
- **Database and data-system mechanisms:** vendor-neutral textbooks and official technical documentation for the particular implementation when a product behaviour is described.
- **Statistics and causal inference:** established statistical textbooks, recognised methodological references and peer-reviewed literature; source formal definitions and interpretation claims.
- **Machine learning:** established ML textbooks, original/peer-reviewed method papers and official documentation for specific APIs or model implementations.
- **Generative AI and agents:** original research papers for architecture/mechanism claims; official model/protocol specifications and service documentation for version-specific behaviour.
- **Security, privacy and AI risk:** applicable primary legislation and regulator publications; NIST/ISO standards or frameworks where relevant; primary security specifications and threat research for technical claims.
- **Fairness and explainability:** peer-reviewed methods and recognised technical references; document assumptions, population and metric limitations.
- **Regulation/compliance:** official legal texts and regulator guidance for the jurisdiction and date; secondary summaries may aid orientation but should not be the final authority for a legal claim.

## 7. Editorial disposition

- The current 9-Part / 132-concept architecture is retained.
- Existing cautious wording and limitations should be preserved.
- Source verification should target claims needing evidence, rather than turn each page into a citation-heavy academic article.
- Add source references to companion pages or a controlled evidence ledger where they improve traceability; keep visual notes uncluttered.
- Where a source conflicts with a simplification, revise the simplification or qualify it. Do not cherry-pick evidence to defend an already-approved phrase.
- If evidence reveals a material teaching change, record the proposed correction and request author approval before editing approved content.

## 8. Pass completion and limitations

- Covered the complete canonical concept range DNAI-001–132 at the source-readiness/risk-classification level, using live blueprint inventory, prior SME audits and direct representative blueprint review.
- Identified the need for claim-level source traceability and a prioritized verification queue.
- No claim is marked “independently externally verified” solely because it was present in a blueprint or prior audit.
- No approved teaching text, example, prerequisite, visual brief, artwork, approval state, selected asset or reader-page publication status changed.
- No image generated, edited or released.
- **Not completed in this pass:** exhaustive extraction of every factual sentence; claim-by-claim external source matching for all 132 concepts; full citation/bibliography completeness check of all companion reader pages; legal advice; independent scientific review; image pixel/print review; reader study.
- These limits are explicit; the report must not be interpreted as a blanket fact-check certificate.

**Next:** Pass 17 — Visual Brief and Teaching-Claim Fidelity Audit across all 132 concepts. Compare each approved brief's claims, labels, arrows, example values, qualifications and omissions against its teaching blueprint; flag visual risks without generating or editing artwork.

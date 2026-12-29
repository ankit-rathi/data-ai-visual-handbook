# Whole-Book Readiness Pass 18 — Visual Grammar, Label, Arrow and Diagram-Semantics Audit (DNAI-001–132)

**Date:** 29 December 2026  
**Project:** The Visual Handbook of Data & AI — Ankit Rathi / From Data To Decisions  
**Repository:** https://github.com/ankit-rathi/data-ai-visual-handbook  
**Branch:** main  
**Status:** Complete as a concept-wide visual grammar and production-QA audit  
**Coverage:** Canonical 9-Part / 132-concept inventory; Passes 14–17; governing Project Bible, Visual Production Plan, VISUAL-IDENTITY v1.1 and VISUAL-PROMPT v1.1.

## 1. Executive finding

The book does not need a single universal diagram style. It needs a **controlled visual grammar**: a small, explicit vocabulary of relationship types, each with a precise meaning and rules for when it may be used. Visual variety should follow the concept; semantic conventions should remain consistent.

This pass establishes a concept-family and high-risk concept checklist for sequence, flow, containment, comparison, causal influence, feedback, branching, hierarchy, request/response, role boundary, time, uncertainty, data split, evidence and schematic projection. It identifies the direction/polarity and label constraints that artwork must preserve.

The major outcome is a production QA requirement, not a claim that existing images passed: **a line, arrow, icon, color, axis, boundary or grouping must carry one stable meaning within each visual and must not imply a stronger relationship than the blueprint teaches.**

## 2. Scope and method

- Uses the canonical DNAI-001–132 inventory and the teaching/brief fidelity findings in Pass 17 as the coverage baseline.
- Carries forward dependency and boundary classifications from Pass 14, terminology/example continuity from Pass 15, evidence-risk queues from Pass 16 and teaching-to-brief fidelity watchpoints from Pass 17.
- Applies the Project Bible's principle of simplicity with sufficient depth: preserve the smallest visual model that remains technically correct and beginner-complete.
- Applies the Visual Production Plan's image checks: full-resolution semantic/label accuracy; normal page-size legibility and flow; thumbnail central-idea clarity; sequence-view coherence and non-repetitive composition.
- Defines expected grammar and image-QA checks for all 132 concepts by concept range, plus focused rules for known high-risk concept IDs.

**Scope boundary:** this is a grammar/semantic requirements audit, not a pixel-level review of the 31 PNGs. No actual image is certified by this report. No image generation, editing, selection or release was performed.

## 3. Controlled visual grammar

Use these relationship types only when the concept supports them. Arrowheads and line styles must be explained in a legend when their meaning is not immediately obvious; do not rely on color alone.

| Grammar | Visual convention | Meaning and safeguards |
|---|---|---|
| Sequence / ordered stages | Numbered steps or directional arrows | “Then / next.” Does not automatically mean causation, necessity, universal order or guaranteed completion. Show optional branches and iteration where real. |
| Data / material flow | Directional arrow between named source and destination | A specific payload or resource moves. Label what moves; distinguish event, record, request, response, model output and control signal. |
| Causal influence | Explicit cause/effect arrow, with conditions | A causal claim only when teaching supports it. Correlation, association, prediction, dependency and temporal order must not use an unlabeled causal arrow. |
| Feedback / control loop | Loop arrow returning from measured result to a named controller/action | Indicates feedback and the object being adjusted. Label measurement, decision and adjustment; do not imply stable convergence or guaranteed improvement. |
| Request / response | Paired arrows or clearly separated call and return | Request and response are distinct directions and payloads. A request is not execution; a response is not proof of correctness or authorisation. |
| Containment / membership | Nested shapes or brackets | “Part of / inside / belongs to.” Not sequence, dependency or causal influence. Nested categories must not imply exclusive membership if categories overlap. |
| Hierarchy / taxonomy | Tree or parent-child connectors | Classification or levels of abstraction. Label the hierarchy type; do not imply universal rank, strict exclusivity or a process timeline. |
| Comparison | Parallel columns, aligned axes or paired panels | Compare equivalent properties, scales, assumptions and units. Do not imply one side is better unless criteria and evidence are explicit. |
| Branching / decision | Decision node with named conditions and outcome branches | Branch conditions are explicit. Avoid “always” or exhaustive coverage unless the alternatives truly cover all cases. |
| Role / responsibility boundary | Swimlanes, owner labels, boundary box | Who owns, performs, approves, observes or receives. A role boundary is not a technical data-flow arrow. Show hand-offs and shared responsibility accurately. |
| Time / temporal boundary | Timeline, before/after or cut-off marker | Event order, observation time, prediction-time cutoff, retention window or version period. Label time basis and prevent future information leaking into earlier inputs. |
| Uncertainty / distribution | Range, band, distribution or probability marker | Variability or uncertainty, not decorative fuzziness. State what is uncertain, the conditioning assumptions and whether values are illustrative. |
| Evidence / diagnostic relation | Signal, evidence and interpretation shown as distinct nodes | An indicator is not the cause; an alert is not proof of failure; a metric is not the underlying outcome. Add outcome evidence or context where needed. |
| Data split / evaluation boundary | Explicit train/validation/test or input/target boundary | Data roles are distinct and non-interchangeable. Held-out evaluation must remain separate from training/tuning. Prevent target/future leakage. |
| Schematic projection / abstraction | Simplified drawing with “schematic,” “example” or “not to scale” cue | A model of the concept, not a literal implementation, exhaustive system or measured empirical result. |
| Analogy / metaphor | Familiar object mapped to named technical role | Map each relevant part and state where the analogy stops. Never let decorative metaphor introduce a false mechanism or claim. |

### Arrow rules

1. Every arrow must answer: **what relationship does this arrow assert?**
2. Arrow direction is meaningful. Source/target and input/output must be named when ambiguity is possible.
3. Use distinct conventions for data flow, causal influence, control/feedback, dependency and sequence; do not use the same unlabelled arrow for all five.
4. A dashed line, double arrow, dotted connector, color or icon must have a stable stated meaning; avoid unexplained ornament that looks like a relation.
5. No arrow may imply certainty, authority, completion, causality, permission, correctness or guaranteed success unless the teaching explicitly supports that claim.
6. Loops must show what returns and what changes. A loop is not automatically self-improving, autonomous or stable.
7. Bidirectional arrows mean genuine two-way exchange/relationship, not merely “these concepts are connected.”
8. Crossings without junction dots are not joins; junction dots are not decoration. Keep connectors away from labels and avoid ambiguous crossings.
9. If an arrow is only a reading path, mark it as such and do not reuse it for technical flow.
10. When direction or polarity is the central lesson, verify it against the exact blueprint and, where relevant, numeric example or formula.

## 4. Concept-family grammar checklist — DNAI-001–132

| Concepts | Expected visual grammar | Labels, arrows and semantic checks |
|---|---|---|
| **DNAI-001–007 — Reality, observation, entities, data, information, context, knowledge** | Layered distinctions, example transformation, relationship map or bounded analogy; avoid defaulting to a universal pipeline. | Event vs observation vs measurement; entity/attribute/relationship; raw representation vs interpreted information vs context-supported knowledge. Label observer, context and inference. No arrow may turn interpretation into proof or certainty. |
| **DNAI-008–013 — Types, representation, structuredness, metadata, schema, semantics, binary** | Table/card comparison, format example, nested encoding or carefully labelled zoom. | Values vs types vs units; format vs encoding; structured/semi/unstructured are useful categories not absolute quality ranks; metadata describes; schema constrains structure; semantics/vocabulary supplies meaning. Bit/byte scales and illustrative magnification must be correct. |
| **DNAI-014–020 — Hardware, memory/storage, OS/process, languages, algorithms, structures, software** | Component/role map, layered architecture, lifecycle or input–operation–output. | CPU, memory, storage and I/O cooperate; program vs running process; language vs compiler/interpreter/runtime; algorithm vs implementation; data structure vs operations; app/service deployment choices. Avoid universal hardware layout or “all apps are microservices.” |
| **DNAI-021–026 — Network, protocols, APIs, distributed failure, cloud, containers/serverless, identity/access** | Request/response, network topology, provider/customer boundary, failure-state diagram, authentication-to-authorisation sequence. | Protocol vs API contract vs network; partial failure and timeout vs total outage; cloud roles and shared responsibility; container packaging vs runtime; serverless still uses servers; authentication establishes identity, authorisation grants scoped action. |
| **DNAI-027–032 — Files/object storage, DBMS, models, relational/non-relational, SQL** | Path/key comparison, schema/model/table map, query input–result, family comparison. | File path vs object key; DB vs DBMS; conceptual/logical/physical model labels; relation/table/row/column/key/constraint; non-relational families not one identical structure; SQL query result does not guarantee data quality. |
| **DNAI-033–043 — Ingestion, transformation, ETL/ELT, batch, stream/CDC, orchestration, platforms, testing, operations** | Pipeline, timeline, event flow, scheduling/trigger, test-vs-production boundary, feedback/monitoring loop. | Source, landing, transform and destination roles; ETL/ELT order and execution context; batch windows vs continuous event processing; application events vs database-change events; CDC belongs on source DB change path; orchestration coordinates tasks, not necessarily data transformation; test success ≠ data truth; deployment ≠ operation. |
| **DNAI-044–057 — Architecture, domains, data products, Mesh/Fabric/platform, contracts, catalogue, lineage, quality, observability, master/reference, lifecycle, governance** | Layered system map, ownership swimlanes, product boundary, principles/capabilities panel, contract interface, lineage path, signal dashboard plus diagnostic context, lifecycle timeline. | Architecture is decisions and relationships, not boxes alone. Domain owner vs platform team; data product must show consumer/owner/quality/service expectation; Mesh principles distinct; Fabric capabilities not a universal product; contracts define expectations/change; catalogue/glossary vs lineage/provenance; quality checks vs operational signals; freshness/volume/schema/distribution signals separate from lineage/dependency context; master vs reference data; retention/archive/disposal; governance vs stewardship. |
| **DNAI-058–060 — Analytics types, metrics/KPIs, visualisation** | Question cards, measurement definition, chart/encoding comparison. | Descriptive/diagnostic/predictive/prescriptive are question lenses, not guaranteed sequential stages; metric definition includes unit/denominator/window; KPI is contextual importance, not an intrinsic data type; chart axes/scale, category and aggregation must preserve meaning. |
| **DNAI-061–075 — Math, functions, vectors/matrices, calculus, probability/statistics, inference, causality, experiments, bias/confounding, forecasting, decisions** | Equation-to-graph mapping, vector/matrix grid, slope/gradient arrow, distribution/range, sampling/assignment flow, causal diagram, time series with forecast band, decision trade-off table. | Exact variable, sign, dimension, axis, unit and plotted value consistency. Gradient vs negative-gradient; probability assumptions; sample vs population; confidence interval interpretation; p-value conditional on null model; correlation/regression/causation; random sampling vs random assignment; bias vs confounding; forecast uncertainty/time ordering; decision objective and trade-offs—not a single “data chooses.” |
| **DNAI-076–093 — AI/ML, framing, learning types, RL, splits, models/loss/training, generalisation, overfit, leakage, shift/drift, tasks, trees/ensembles, embeddings, evaluation/calibration, deployment** | Category nesting with overlap note; prediction pipeline; data split panels; training feedback loop; fit vs generalisation comparison; leakage boundary; shift/monitoring signal; model/task output comparison; embedding schematic; calibration plot; service/model monitoring layers. | AI/ML/DL relation not exclusive in every approach; labels/features and prediction-time cut-off; supervised/unsupervised/RL roles; reward proxy ≠ human goal; train/validation/test use; parameters vs predictions vs targets vs loss; gradient/update direction; overfit vs underfit; no target/future leakage; input shift vs performance evidence; classification vs regression; clustering vs dimensionality reduction; tree path not causal explanation; embedding axes schematic/task-dependent; metric score vs calibration; service health vs model behaviour. |
| **DNAI-094–112 — Neural/sequence models, tokens, LMs, attention, transformers, foundation models, training/adaptation, context, prompting, decoding, retrieval/vector/RAG, hallucinations, evaluation, inference/cost, deployment, human-centred applications** | Token sequence, causal attention mask, layered model stack, training-stage comparison, finite context window, prompt–model–output interaction, decoding distribution, retrieval-to-generation pipeline, claim/evidence panel, task evaluation matrix, inference serving path, human/system boundary. | Model-specific tokenization; next-token probabilities not guaranteed truth; future-token visibility forbidden in causal mask; transformer includes more than attention; categories overlap; pretraining objectives vary; fine-tuning/instruction tuning/alignment goals distinct; context window finite vs persistent app memory; prompt does not itself change weights; temperature changes decoding not truth/weights; retrieval may be lexical/metadata/hybrid/vector; RAG is not a correctness guarantee; fluency vs verification; evaluation task/context specific; inference vs training and serving cost; deployment health vs output quality; human review is useful but not a universal safety guarantee. |
| **DNAI-113–122 — Agents, loop, tools, planning, state/memory, workflows, multi-agent, MCP, permissions, evaluation/recovery** | Bounded observe–reason–act loop, plan vs actual execution, tool call/return, workflow orchestration, state layers, agent network, protocol connection, permission gate, evaluation/failure/recovery loop. | Model vs agent application; observation/goal/action; loop not unrestricted autonomy; proposed call vs tool execution/result; plan vs completion; context/state/persistent memory; workflow vs agent autonomy; multi-agent not inherently superior; MCP connection not permission or trust; sandbox/least privilege/approval before action; reliability includes failures and recovery. |
| **DNAI-123–132 — Security, privacy, governance, fairness, explainability, provenance, robustness/reliability/resilience, safety, risk, regulation** | Threat-model loop, purpose/data flow and minimisation, accountability swimlanes, fairness criteria comparison, explanation vs model/output panels, provenance chain, failure/recovery states, risk lifecycle and control mapping, jurisdiction/role/scope card. | Threat model iterative not exhaustive; consent/purpose/minimisation conditions; governance accountability vs implementation controls vs compliance; fairness criterion/context explicit; transparency/interpretability/explainability distinct; provenance vs auditability vs reproducibility; robustness vs reliability vs resilience; safety vs oversight; risk depends on use/context/lifecycle; law/framework varies by jurisdiction, role, sector, date and system. No universal “compliant/safe” badge. |

## 5. Named high-risk diagram and arrow checks

| ID | Required semantic check |
|---|---|
| **DNAI-003–007** | Distinction map must not imply entity→data→information→knowledge is a universal deterministic conversion; context and interpretation are explicit. |
| **DNAI-012** | Schema, semantics and vocabulary have distinct labelled roles; connectors indicate relation, not synonymy. |
| **DNAI-018–019** | Algorithm describes steps/logic; data structure organises data and supports operations. Shared visual must not merge these roles. |
| **DNAI-021–023** | Network path/protocol/API exchange and distributed failure are separate grammars; request/response direction clear; partial failure depicted locally, not automatically total outage. |
| **DNAI-026** | Identity/authentication precedes access decision conceptually; authorisation scope and action are explicit; identity ≠ permission. |
| **DNAI-035–037** | ETL vs ELT stage placement accurate; batch vs streaming timeline distinct; CDC shown on source database change path, separate from app-emitted events. |
| **DNAI-047–050** | Mesh principles, Fabric integration capabilities, platform responsibility and contract boundary must not be represented as interchangeable architecture boxes. |
| **DNAI-052–054** | Lineage/provenance path is historical/relationship context; observability metrics are operational signals. In DNAI-054, lineage is diagnostic context, not another same-type signal. |
| **DNAI-056–057** | Lifecycle retention/archival/disposal timeline and governance/stewardship responsibility are distinct; retention does not mean automatic deletion. |
| **DNAI-064 / DNAI-083** | Gradient points uphill locally; negative gradient is descent direction. Any parameter-update arrow must match the example and formula. Treat this as critical review item, not a cosmetic fix. |
| **DNAI-069–070** | Interval and p-value graphics must preserve their interpretation and conditioning assumptions; avoid “probability the fixed parameter/null is true” depictions. |
| **DNAI-071–073** | Association, causal mechanism, random sampling, random assignment, bias and confounding use distinct connectors/labels. Do not show randomisation as universally solving bias/confounding. |
| **DNAI-077 / 081 / 086** | Feature/label and train/validation/test boundaries use explicit time/data roles; no future target/outcome crosses into valid prediction inputs. |
| **DNAI-087 / 092 / 093** | Input distribution shift, observed outcome/performance drift, calibration and service health remain separate signals. A dashboard alarm is not causal diagnosis or proof of model failure. |
| **DNAI-097–098** | Attention connectors obey causal masking where relevant; future-token connections absent in causal LM illustration. Transformer block is not “attention alone.” |
| **DNAI-099 / 101** | Foundation/large/multimodal labels may overlap; fine-tuning, instruction tuning and alignment are not a universal exclusive linear sequence. |
| **DNAI-102 / 117** | Context window, conversation/app state and persistent memory shown as different stores/lifetimes; no infinite-memory implication. |
| **DNAI-104** | Temperature/decoding changes sampling distribution; no arrow to model-weight update or factual truth. |
| **DNAI-105–107** | Retrieval methods may vary; vector search is not required for all retrieval; RAG flow does not imply retrieved source is complete or generation is faithful. |
| **DNAI-108–109** | Hallucination/limitation and evaluation show verification/evidence boundaries; no fluency→truth arrow or single universal evaluation score. |
| **DNAI-113–116** | Agent loop, planning and task decomposition are bounded; plan nodes distinguish proposed action, authorised execution, result and completion check. |
| **DNAI-115 / 120 / 121** | Tool interface/call, MCP connection, permission/sandbox and human approval are separate components and distinct arrows. Protocol does not grant authority. |
| **DNAI-122** | Evaluation/recovery loop includes failure states, retries/escalation and human intervention; retry is not guaranteed recovery. |
| **DNAI-123–132** | Risk/threat/control/law maps are contextual and iterative; no linear “complete all boxes = zero risk/compliance” implication. Jurisdiction, role, date and scope labels visible where relevant. |

## 6. Label and notation policy

- **Concept title:** exact canonical ID and title; no new title, series badge or category invented by the illustrator.
- **Node labels:** use the blueprint’s chosen term; define unfamiliar acronyms on first use or avoid them on the visual if the companion page owns the definition.
- **Arrow labels:** use concise relationship verbs (“sends,” “contains,” “measures,” “updates,” “authorises,” “depends on”) instead of generic “connects.”
- **Units and axes:** include units, time window, denominator, scale and sign where they change interpretation; values must match the blueprint. Hypothetical/schematic values are explicitly marked.
- **Legend:** include if line, color, icon, shape, dash or arrow style has more than one plausible reading.
- **Negation and limits:** “not always,” “may,” “example,” “one approach,” “not to scale,” “depends on context” must remain visible when essential to the claim; never silently remove qualifiers to fit.
- **Color:** redundant encoding with shape, label or line style; color alone must not carry a critical distinction.
- **Text:** prioritize legibility at normal page size. If detail is too dense, simplify the composition or shift supporting explanation to the companion page—not shrink critical labels to unreadable size.
- **No pseudo-evidence:** charts, numbers, benchmarks, laws, standards and service/model details cannot look empirical/current if hypothetical, illustrative, dated or jurisdiction-bound.
- **No false completeness:** “all,” “only,” “always,” “guarantees,” “secure,” “fair,” “safe,” “compliant” or “fully automated” require explicit support; prefer scoped language.

## 7. Production image QA checklist

For every image candidate, the reviewer should mark each item **Pass / Fix / Not applicable** and cite the exact blueprint/brief instruction when marking Fix:

1. Exact concept ID/title and central teaching idea.
2. Diagram grammar matches the relationship taught (sequence, causality, containment, flow, feedback, comparison, etc.).
3. Every important arrow has correct direction, polarity, source, target and meaning.
4. No ambiguous crossing, implied join, unexplained connector or ornamental arrow.
5. Nodes/roles/data payloads and boundaries are accurately named.
6. Labels, acronyms, example values, units, axes, dates and dimensions match the approved brief.
7. Causal, temporal, probabilistic, authority and guarantee claims are not overstated.
8. Required caveat, uncertainty, assumption, schematic/hypothetical status and limitation survive.
9. Necessary distinction from adjacent concepts is visible; no false synonymy or premature teaching.
10. Visual omission does not break the central mental model or beginner understanding.
11. Readable at full resolution and normal book page size; central idea clear at thumbnail.
12. Identity and composition work in sequence with neighbours without forced repetition.
13. Companion page deepens and qualifies the image; it does not contradict or merely repeat it.
14. File/version/identity/prompt metadata and approval state are correct; candidate remains outside approved assets until author approval.
15. Any unresolved semantic issue blocks release and is routed as local, series or global correction under the Visual Production Plan.

A critical arrow/sign/label error is a factual defect, not a style preference. It blocks acceptance until corrected and re-reviewed.

## 8. Findings and change-control

- The book benefits from multiple concept-led diagram types; no universal layout or arrow style should be imposed across 132 topics.
- A small controlled visual grammar and a concept-specific expected-grammar record/checklist will reduce ambiguous arrows and accidental overclaim.
- The most sensitive semantic cases identified in Passes 14–17 should be first in image-level QA.
- Existing known issue statuses remain unchanged: DNAI-018/112 wrong-topic v01 artwork remains preserved and blocked; DNAI-054/064 semantic correction items remain open; DNAI-044 v02 remains optional.
- No approved teaching text, example, prerequisite, visual brief, artwork, selected asset, author-approval state or reader-page status changed.
- No image was generated, edited, selected or released.

## 9. Explicit limitations

- No full-resolution visual inspection, OCR, image pixel analysis or rendered-page proof of the 31 PNGs was performed in this pass.
- This report defines expected grammar and image QA requirements; it does not certify any existing candidate or published image against those requirements.
- No sentence-by-sentence external fact-check, full claim-source ledger, independent external SME review, print proof or beginner user study was performed.
- The checklist is a production control and must be applied to actual candidates with the exact approved brief in hand.

## 10. Outcome and next checkpoint

**Pass 18 complete.** The canonical nine-Part / 132-concept structure is retained. The project now has a controlled diagram grammar and concept-family/high-risk semantic checklist for image QA. No universal visual template or artwork release is authorised by this pass.

**Next:** Pass 19 — Existing Artwork and Asset Register Reconciliation / Visual QA Readiness Audit. Inventory each of the 31 PNGs and related asset-register/topic/page references; classify actual review readiness and known defects; perform image inspection only where binary access and scope permit. Do not overwrite approved assets or release candidates without author approval.

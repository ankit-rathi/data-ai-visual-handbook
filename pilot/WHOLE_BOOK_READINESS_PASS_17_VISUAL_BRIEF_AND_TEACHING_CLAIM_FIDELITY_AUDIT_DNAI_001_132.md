# Whole-Book Readiness Pass 17 — Visual Brief and Teaching-Claim Fidelity Audit (DNAI-001–132)

**Date:** 29 December 2026  
**Project:** The Visual Handbook of Data & AI — Ankit Rathi / From Data To Decisions  
**Repository:** https://github.com/ankit-rathi/data-ai-visual-handbook  
**Branch:** main  
**Status:** Complete as a repository-level brief-to-teaching fidelity audit  
**Scope:** All 132 canonical topic blueprint files; visual briefs, composition directions, examples, key labels, reading paths, takeaways, required elements, exclusions, limitations and relevant previous audit watchpoints.

## 1. Executive finding

The 132-concept learning architecture remains intact. The visual brief system is generally **meaning-preserving and appropriately cautious**: most briefs state one central mental model, use a concrete example or process, specify the reading path and labels, and explicitly prohibit common overclaims or misleading relationships. The briefs commonly protect the right distinctions between adjacent concepts rather than forcing one visual template across the book.

The principal finding is not a demonstrated widespread teaching-claim contradiction. It is a **production fidelity risk**: briefs must be translated into actual artwork with exact semantic direction, values, arrows, units, scope and caveats intact. Several topics contain high-impact visual invariants that are easy for an image to reverse, flatten or overstate. These require explicit image QA and, in selected cases, a tighter brief or candidate review.

This pass is an audit of repository teaching blueprints and visual briefs—not an audit of rendered images. No visual claim is marked as pixel-verified.

## 2. Coverage and method

- Fetched the live recursive GitHub tree and confirmed **132 topic blueprint files, DNAI-001 through DNAI-132**; the tree was not truncated.
- Directly reviewed the visual brief / composition guidance and compared it to the corresponding blueprint's teaching responsibility, core explanation, example, boundaries, limitation and neighbour distinctions across the full canonical range.
- Checked consistency against the governing Project Bible, released VISUAL-IDENTITY v1.1 and VISUAL-PROMPT v1.1, Visual Production Plan, Knowledge Architecture, Roadmap/Handoff and the completed Passes 10–16.
- Carried forward Pass 14 dependency/boundary classifications and Pass 15 terminology/example continuity watchpoints, including DNAI-117 “memory” and DNAI-127 “feature importance”.
- Applied a fidelity lens: (1) central claim matches; (2) example and labels preserve meaning; (3) arrows, sequence, polarity and causal relationships are accurate; (4) values, units, assumptions and time boundaries are correct; (5) limitations and uncertainty are retained; (6) omissions do not remove a necessary beginner distinction; (7) adjacent concepts remain separate; (8) the brief does not imply universality, guarantee or certainty absent from the teaching.

The visual-brief format is intentionally concept-led and varies across older composition briefs, structured Part 3/4/5/6/7 briefs, and the newer Part 8/9 briefs. The audit does not recommend imposing one rigid brief template or equal density.

## 3. Positive fidelity patterns

1. **Single central idea and visual reading path.** Briefs usually specify the main mental model and order in which a beginner should read it, avoiding decorative but unexplained diagrams.
2. **Examples grounded in the teaching.** Garden, library, retail, delivery, customer-data and bounded AI-application examples generally serve the concept rather than inventing evidence or extra topics.
3. **Limits are commonly visible.** The briefs explicitly caution against automatic correctness, certainty, causation, guaranteed scalability, safety, representativeness, universal methods or one-size-fits-all architecture.
4. **Boundaries are protected.** Many briefs deliberately omit internals, vendor catalogues, formulas, advanced taxonomies or the central lesson of a neighbouring concept, while assigning necessary depth to the companion page.
5. **Complex relationships receive useful visual grammar.** Distinct request/response, input/output, producer/consumer, model/target, source/result, operator/owner and signal/diagnostic-context relationships are usually called out.
6. **Part 8/9 briefs maintain conceptual limits.** Agent, workflow, tool, MCP, state/memory, permission, evaluation, security, privacy, governance, fairness, explainability, provenance, resilience, safety, risk and regulation are not treated as synonyms or as a guaranteed sequential checklist.

## 4. High-priority fidelity invariants and QA watchpoints

These are **must-preserve instructions**, not claims that existing images currently violate them.

| Concept(s) | Teaching-claim invariant to protect in artwork | Risk if visual execution drifts |
|---|---|---|
| DNAI-001–007 | Reality/event/observation; observation/measurement; entity/attribute/relationship; data/information/context/knowledge remain distinct. Observer perspective does not create a different underlying reality; interpretation is not automatically evidence or certainty. | Visual arrows or panels turn conceptual relationships into a literal production pipeline, conflate the terms, or add unsupported inferences. |
| DNAI-008–013 | Type/value/unit, representation/format/encoding, structuredness, metadata/schema/semantics/vocabulary and bit/byte/binary are accurately labelled; illustrative magnification is not literal data scale. | Wrong labels, example values, encoding claims, or a zoom metaphor mistaken for the actual representation. |
| DNAI-014–020 | Hardware roles cooperate rather than form a rigid line; memory/storage; program/process; language/compiler/runtime; algorithm/code; structure/operation; application/service boundaries remain accurate. | A visual makes a metaphor literal, implies one implementation, confuses data structure with algorithm, or depicts every service as remote/microservice. |
| DNAI-021–026 | Network/internet/web/protocol; API contract vs protocol; partial failure; physical cloud infrastructure and customer/provider roles; container/serverless coexistence; authentication vs authorisation and least privilege. | Web/internet synonymy, one fixed route, API guarantees, “serverless means no servers,” authentication implies access, or a partial failure is shown as total failure. |
| DNAI-027–043 | File path vs object key; database vs DBMS; model levels; keys/constraints; relational vs varied non-relational families; ingestion/transformation/ETL-ELT; batch/stream/CDC; pipelines/orchestration; platform/storage/compute; testing vs successful run; deployment vs operation. | Simplified arrows erase roles or ordering, visual “green checks” imply data truth, CDC becomes synonymous with streaming, or scaling is shown as cost-free/linear. |
| DNAI-044–057 | Architecture as system-wide decisions not product boxes; domain ownership vs platform operation; data product as accountable offering; Mesh’s four connected principles; Fabric’s logical connection across distributed data; contracts span meaning/expectations/change; catalogue vs glossary; lineage vs provenance; quality checks vs observability; operational signals vs lineage context; master vs reference data; retention/archive/disposal; governance vs stewardship. | Concepts collapse into one enterprise diagram or a generic governance matrix; lineages are treated as signals; a passing validation implies correctness; archive implies deletion; responsibility roles become interchangeable. |
| DNAI-058–060 | Descriptive/diagnostic/predictive/prescriptive questions are not guaranteed stages; metric definition/denominator/time window precede KPI interpretation; visual encodings preserve data meaning and scale. | Diagnostic analysis is presented as causal proof, KPI as a special mathematical category, or chart choice/scales exaggerate or distort a conclusion. |
| DNAI-061–075 | Example variables and units stay consistent; function/table/graph values align; vector/matrix order and dimensions are correct; gradient points uphill while negative gradient is the local descent direction; probability examples state assumptions; observed histogram vs theoretical distribution; fixed parameter vs varying estimates; p-value is conditional on null; correlation/regression/causation differ; sampling vs random assignment; confounding distinct from bias; forecasts show time order and uncertainty; decision values are illustrative and objectives/trade-offs matter. | Math arrows or sign reversal, inconsistent plotted values, false probability interpretation, causal implication from a fitted line, sample-size/selection confusion, overcertain forecast, or “data chooses the correct decision.” |
| DNAI-076–093 | AI/ML/DL nesting and hybrid approaches; features/labels and prediction-time cut-off; supervised vs unsupervised; RL reward is a proxy; train/validation/test roles; model/parameters/prediction/target/loss; training loop and gradient/update direction; generalisation vs memorisation; leakage; input shift vs actual performance drift; classification vs regression output types; clustering vs dimensionality reduction; tree path vs causal explanation; embedding similarity is task-specific and 2D is schematic; evaluation vs calibration; service health vs model behaviour and controlled update. | Overclaims of understanding, labels-as-truth, reward-as-human-values, test leakage, shift automatically means harm, clustering as ground truth, embeddings as human-interpretable axes, accuracy/calibration conflation, or monitoring triggers automatic retraining. |
| DNAI-094–112 | Neural network vs sequence model; tokenization model-specific; next-token prediction is probabilistic and iterative; attention access/casual mask constraints; transformer includes more than attention; model category labels overlap; pretraining not universally next-token; fine-tuning vs instruction tuning vs broad alignment goal; finite context vs persistent memory; prompting is use-time input not weight change; decoding/temperature vs learned model; retrieval not necessarily vector-only; RAG retrieval-before-generation and citation limits; fluency not verification; task-specific evaluation; inference vs training and serving cost; service health vs output quality; human-centred application leaves informed review/control without implying review guarantees safety. | Misleading arrows or diagrams imply all-token access, a strict taxonomy, one adaptation method, automatic persistent memory, a magic prompt, temperature changes model weights/truth, RAG guarantees sourced correctness, universal evaluation score, or human approval fixes hidden failures. |
| DNAI-113–122 | Agent system is distinct from base model/chatbot; observe–reason–act loop is bounded; tool request vs actual execution; plan vs guaranteed completion; context/state/persistent memory distinct; workflow vs agent autonomy; multi-agent coordination is not inherently better; MCP connects tools/resources but does not itself confer authority; permissions/sandbox/approval precede or constrain actions; evaluation includes failure and recovery. | “Agent” is drawn as unrestricted autonomy; intent is confused with executed/authorised action; memory is depicted as infinite; workflow and agent loop merge; protocol implies permission or reliability. |
| DNAI-123–132 | Security threat modelling is iterative, not exhaustive; privacy minimisation/consent is purpose-bound; governance/accountability distinct from controls and compliance; fairness requires criteria/context; explainability/interpretability/transparency are not one guarantee; provenance/auditability/reproducibility have separate jobs; robustness/reliability/resilience differ; safety and oversight are not one checkbox; risk assessment/control is context and lifecycle-based; law varies by jurisdiction, role, sector, use and date. | Universal law, one framework as universal solution, zero-risk/guaranteed safety, single fairness score, explanation as proof, audit record as reproducibility guarantee, resilience as uptime guarantee, or compliance checklist as legal assurance. |

## 5. Specific visual-fidelity issues to keep on the correction/review queue

### Priority A — semantic direction, causality and quantitative fidelity
- **DNAI-064 and DNAI-083:** gradient vs negative-gradient / parameter-update direction. Pass 14 and earlier visual RCA establish this as a known critical semantic risk. Preserve v01 artwork; required v02 corrections remain a separate production item.
- **DNAI-069 and DNAI-070:** confidence-interval and p-value interpretation must remain explicitly conditional; avoid diagrams that visually assign probability to a fixed parameter or null truth.
- **DNAI-071, DNAI-072 and DNAI-073:** correlation, random sampling, random assignment, bias and confounding must not collapse into a single “randomisation fixes it” visual.
- **DNAI-077, DNAI-081 and DNAI-086:** prediction-time and held-out data boundaries must be visually exact; future/outcome information cannot cross backward into legitimate inputs.
- **DNAI-083, DNAI-085 and DNAI-087:** training feedback, fit/generalisation, input shift and outcome evidence must be separate; a rising/changed signal is not itself proof of performance failure.
- **DNAI-097:** if a causal/left-to-right language-model example is used, future-token connections must not appear.
- **DNAI-104:** temperature changes the decoding distribution, not model parameters or truth.
- **DNAI-107–109:** retrieval order, context grounding, citation limitations and task-specific evaluation must not be visually converted into guarantees.

### Priority B — boundaries and role distinctions
- **DNAI-003–007, 012, 028–031:** keep the visual language for object/attribute/relationship, data/information/knowledge, schema/semantics/vocabulary, database/DBMS and model/table/key concepts distinct.
- **DNAI-037:** preserve the two separate event origins (application event vs source-database change event) and show CDC specifically on the database-change path.
- **DNAI-047–050:** Data Mesh principles, Fabric capabilities, platform responsibility and data contracts are connected but not interchangeable.
- **DNAI-054:** preserve the existing correction requirement: freshness/volume/schema/distribution are operational signals; lineage/dependencies are diagnostic context. Do not let lineage appear as another same-type live signal.
- **DNAI-091, 105–107:** embeddings/vector search are useful methods, not universal prerequisites or the whole of semantic retrieval/RAG.
- **DNAI-099 and 101:** model category labels can overlap; alignment is a broader goal, not one final training switch.
- **DNAI-102 and 117:** finite model context, application state and persistent memory require clear distinction.
- **DNAI-115, 120 and 121:** tool call, connection protocol, permission boundary and human approval are separate system roles.
- **DNAI-125, 131 and 132:** governance, risk controls and regulatory compliance must remain separate concepts with jurisdiction/date qualifications.

### Priority C — examples, labels and identity
- Exact values, units, axes, table dimensions, example dates, field names and illustrative/probability markers must match blueprint text. Where a brief uses a schematic or hypothetical example, the artwork must label it as such rather than visually presenting it as measured evidence.
- Keep concept identity and title exact; do not infer or add an unconfirmed Part 9 series label. Existing artwork is historical and must not be retroactively changed by this audit.
- Labels must be readable and meaning-bearing. A label set must not crowd out the main mental model or make an omitted advanced concept appear essential to the page.

## 6. Brief-level status and change-control

- The repository contains author-approved briefs, evaluation-pilot briefs and drafts. This pass does **not** convert any draft into approved status and does not treat “fidelity audit passed” as author approval of the underlying teaching or brief.
- Older composition briefs and newer structured briefs differ in layout and wording. Their purpose and content can be reviewed under the same fidelity criteria; no universal template migration is justified.
- No teaching text, example, prerequisite field, visual brief, image binary, selected asset, author-approval state or reader-page publication status was changed.
- No image was generated, edited, released or selected.
- DNAI-018/112 wrong-topic v01 assets remain preserved and blocked; DNAI-054/064 semantic correction requirements remain open; DNAI-044 v02 remains optional.

## 7. Recommended next action

**Pass 18 — Visual Grammar, Label, Arrow and Diagram-Semantics Audit across all 132 concepts.** Build a concept-by-concept checklist of expected visual relationship types (sequence, comparison, containment, causal arrow, feedback, request/response, branching, uncertainty, hierarchy, role boundary, timeline, schematic projection) and the exact polarity/meaning each must preserve. Prioritise the known high-risk cases above and distinguish brief-level requirements from image-level QA. No image generation or editing unless separately authorised.

## 8. Explicit limitations

- No full-resolution inspection, OCR, rendered-page proof or pixel-level comparison of the 31 PNGs was performed in this pass.
- No image candidate was compared against its brief; therefore no claim is made that any existing visual has passed this fidelity audit.
- No sentence-by-sentence external fact-check, claim-to-source ledger completion, independent SME sign-off, print proof or beginner user study was performed.
- The audit does not approve new production batches or release any candidate.
- Findings are repository-backed brief and teaching alignment checks; production execution must be verified against the actual images and approved briefs.

## 9. Outcome

**Pass 17 complete.** The canonical 9-Part / 132-concept structure is retained. Visual briefs are generally aligned with their teaching responsibilities and include valuable explicit limitations, but actual artwork remains unverified against those briefs. The next quality gate should formalise diagram grammar and image-level semantic QA before broader production.


# Readiness Programme — Pass 3: Visual Independence and Storytelling Audit

**Project:** The Visual Handbook of Data & AI  
**Date:** 28 December 2026  
**Branch:** `main`  
**Status:** Complete — first-pass concept-by-concept audit of all 112 existing blueprints; no new author approvals or image-production release

## 1. Purpose and governing test

Pass 3 tests whether each proposed visual sketch note can teach its concept independently and whether its companion reader page adds genuine depth. It follows the teaching-design/dependency audit in Readiness Pass 2.

**Standalone test:** If a beginner sees only the sketch note, can they explain the concept's central meaning, essential parts or relationships, and a useful example or qualification without being misled?

**Complementarity test:** Does the companion page explain why and how in greater depth, add meaningful context, nuance, secondary examples, limitations and applications, and connect the idea to the learning journey—without supplying an essential missing explanation or simply repeating the image?

The image is not expected to contain every detail in the blueprint. It must contain the minimum complete explanation that makes its central mental model understandable and accurate. The companion text is not a dumping ground for essential image content.

## 2. Scope, evidence and limitations

Reviewed all 112 existing files FND-01–112 on the live `main` branch. The audit considered each topic's central idea/teaching responsibility, beginner explanation, core teaching, example, boundaries, visual brief/composition, takeaway and stated companion-page responsibility where present. Cross-concept boundaries and the known visual-note RCA findings were carried forward.

This is a **blueprint-level visual independence and storytelling audit**. It is not:
- A final visual inspection of 112 rendered images. Most images do not yet exist, and existing approved images were not re-opened or re-evaluated in this pass.
- A line-by-line review of every published companion page or a claim that all 112 reader pages exist.
- A final technical fact-check, external-source audit or copy-edit.
- A new author approval of any draft teaching text, visual brief, image or publication page.

Existing approval states and artwork remain unchanged. The 20 planned concepts FND-113–132 are not yet authored and will receive this audit as part of their blueprint review.

## 3. Overall result

**Pass 3 is complete at blueprint level.** The existing 112 concepts have identifiable visual teaching responsibilities and can be translated into standalone sketch-note stories without changing the nine-Part, 132-concept architecture.

The strongest blueprints explicitly define the central mental model, a primary example, essential labels/relationships, misleading implications to avoid, and what the companion page adds. This is especially consistent in Parts 4–8. Earlier blueprints often express the same responsibilities through simpler sections such as Core teaching, Suggested page structure, Suggested wording, What the reader should remember and Review gates. Their different format is not itself a defect.

No evidence justifies mass-converting all topic files, adding fixed panel/word/annotation quotas, forcing one recurring story, changing concept order, or adding concepts. The existing Project Bible already states the correct image/companion relationship and the prompt already tells image creators not to omit essential qualifications. No redundant global checklist or new template was added.

## 4. Per-concept visual-storytelling register

The first column states the **minimum standalone teaching job** for the image. The second states what the companion page should add rather than repeat. These are concept-specific editorial responsibilities, not rigid layouts or exhaustive content lists. The approved topic blueprint remains authoritative for exact definitions, examples and exclusions.

### Part 1 — Foundations (FND-01–12)

| ID | Sketch note must teach independently | Companion page should deepen |
|---|---|---|
| FND-01 | Reality exists independently; events happen in it; observers notice selected aspects. Use the garden/rain scene and distinguish the three clearly. | Perspective, limits of observation and the bridge to measurement; do not introduce data prematurely. |
| FND-02 | Distinguish noticing from measuring an attribute; show a qualitative observation and a value with unit (e.g. height, 24 cm). | Method, scale, comparability and why a number without a defined attribute/unit misleads. |
| FND-03 | Identify entity, attribute and relationship in one coherent library example; attach attributes to the right entity and label connections. | Why these distinctions support consistent description and later modelling; avoid database notation. |
| FND-04 | Define data as recorded representations of selected aspects of the world; show a legible record and that data need not be raw or meaningless. | Why recording matters and why representations are not the world itself; develop the transaction example without inventing facts. |
| FND-05 | Show the same data interpreted in context to answer a specific question; distinguish record from supported interpretation. | How question, field meaning, time and evidence shape interpretation; do not claim more than the record supports. |
| FND-06 | Show the same expression (e.g. BANK) taking different meanings in different contexts. | Context categories, ambiguity and evidence needed to choose an interpretation; optional secondary example only if useful. |
| FND-07 | Show information connected with evidence/experience to form an understanding that can guide action; keep knowledge distinct from a fact list. | How knowledge is tested, refined and applied; preserve uncertainty and avoid turning one observation into a universal rule. |
| FND-08 | Distinguish type, value and unit; show numeric vs text values and equivalent/non-equivalent measurements; not every value has a unit. | Why types constrain interpretation/operations and why units matter; examples beyond the plant label as needed. |
| FND-09 | Distinguish representation from format and show the same meaning expressed using different conventions (e.g. dates). | Why shared conventions matter in exchange; keep encoding mechanics for FND-13. |
| FND-10 | Compare structured, semi-structured and unstructured organisation using the same subject represented in three forms. | Practical implications and limits; avoid implying unstructured data cannot be analysed or turning it into a format/JSON tutorial. |
| FND-11 | Show metadata as descriptive information about a resource (e.g. plant photo and dataset), with a few meaningful examples. | Different metadata purposes, human/system origin, incompleteness and discovery/use implications. |
| FND-12 | Show that reliable exchange requires agreement on expected structure and on meaning; make the two-team mismatch visible. | Schema rules, semantic equivalence and vocabulary alignment; avoid formal ontology/schema-language detail. |

### Part 2 — Understanding computers and software (FND-13–26)

| ID | Sketch note must teach independently | Companion page should deepen |
|---|---|---|
| FND-13 | Define bit, binary and byte; show eight bits per byte and one correct place-value example; explain that interpretation rules give patterns meaning. | How bit patterns represent different media under encoding conventions; preserve the caveat that a bit string has no universal character meaning. |
| FND-14 | Show the roles of input, processing, working memory/storage and output in one familiar computer task; CPU is important but not the whole computer. | How components cooperate and where specialised processors fit, without a hardware catalogue. |
| FND-15 | Distinguish working memory (e.g. RAM) from persistent storage in an actual computer, supported by a metaphor that is not mistaken for literal architecture. | Capacity/performance trade-offs and the existence of caches, virtual memory and other layers. |
| FND-16 | Show OS managing shared resources and applications/programs running as processes; distinguish program from running process. | Resource management, isolation, devices, files and permissions; avoid implying every OS has an identical internal design. |
| FND-17 | Show intention becoming source code and then executable behaviour through language tools/runtime; clearly label pseudocode. | Syntax/semantics, abstraction and language-tool differences; no language tutorial. |
| FND-18 | Show an algorithm as a finite, ordered procedure with inputs, decisions/repetition where relevant, and a defined result/termination. | Correctness, efficiency and how the same algorithm can be expressed in different languages; preserve the approved label correction as a separate artwork issue. |
| FND-19 | Show that the same data can be organised differently and that each structure supports different operations (sequence, key lookup, membership, hierarchy as applicable). | Trade-offs in access, update, clarity and resource use; not a catalogue to memorise. |
| FND-20 | Distinguish software, applications and services through a user task and a software capability used by the application. | How applications/services overlap and cooperate; avoid implying mutually exclusive categories. |
| FND-21 | Show connected devices exchanging data through networks and shared protocol rules; distinguish network path from communication rules. | Roles of addressing/routing and familiar protocols (IP/TCP/HTTP) with careful scope; no protocol-stack encyclopaedia. |
| FND-22 | Show a caller using an API across a defined interface/contract to request a capability and receive a response; keep internals behind the boundary. | API vs user interface, compatibility and implementation detail; no protocol tutorial. |
| FND-23 | Show components on separate computers, communication/dependency and the possibility of partial failure or delay. | Timeouts, retries, redundancy, graceful degradation and their limits; do not suggest a timeout proves remote work did not happen. |
| FND-24 | Compare owning/managing local infrastructure with provisioning shared cloud capabilities over a network; convey on-demand access and provider/customer responsibilities. | Service models, elasticity, cost/security/reliability trade-offs and shared responsibility. |
| FND-25 | Distinguish container packaging of application dependencies from serverless abstraction of server management/execution. | Trade-offs in control, portability, scaling and runtime model; avoid presenting them as direct substitutes. |
| FND-26 | Show identity claim → authentication → authorisation decision for a requested action; make “who are you?” distinct from “what may you do?”. | Credentials/factors, service identities and least privilege; a successful login does not make every later action safe. |

### Part 3 — Working with data (FND-27–43)

| ID | Sketch note must teach independently | Companion page should deepen |
|---|---|---|
| FND-27 | Distinguish a named file/path in a file system from an object addressed by identifier/key with associated metadata. | Namespace, operations, permissions and durability; object storage is not merely a remote folder and does not remove backup/retention needs. |
| FND-28 | Show database as organised data and DBMS as software that manages requests, rules and access. | Transactions, concurrency, integrity, recovery and variation among DBMSs; keep the distinction visible. |
| FND-29 | Show a domain simplified into concepts/entities, properties, relationships and rules; model is purpose-specific, not a copy of reality. | Conceptual/logical/physical levels and design choices; do not collapse modelling into table implementation. |
| FND-30 | Show relational tables with rows/columns, primary/foreign keys and constraints; relationships are expressed through keys, not guaranteed display order. | Referential integrity, allowed states and examples; avoid teaching SQL syntax here. |
| FND-31 | Compare major non-relational families by data shape/access pattern and show that each has a distinct model; flexibility is not absence of structure. | Selection trade-offs and coexistence with relational systems; avoid a vendor/product taxonomy. |
| FND-32 | Show SQL as declarative requests (SELECT/FROM/WHERE/JOIN/GROUP BY/ORDER BY at idea level) and a DBMS returning a result. | Joins, aggregation and query planning at an intuitive level; distinguish desired result from execution mechanics. |
| FND-33 | Show data moving from source(s) through receipt/basic checks into a target; ingestion moves/receives, transformation changes. | Pull/push/file/event patterns and control/context; do not teach batch/streaming in depth. |
| FND-34 | Show input data changed by explicit transformation rules into a fit-for-purpose output. | Cleaning, standardising, filtering, joining, derivation, reshaping and aggregation; meaning preservation and documentation. |
| FND-35 | Compare ETL (transform before load) and ELT (load before transform) by where transformation occurs and what is loaded. | Patterns, trade-offs and hybrid practice; avoid treating them as products or mutually exclusive architectures. |
| FND-36 | Show a bounded group of inputs processed together, with trigger/schedule, processing and completion. | Throughput, latency, reruns, windows and failure handling; batch need not mean daily or slow. |
| FND-37 | Show events arriving over time and distinguish business events emitted by applications from database changes captured by CDC. | Producers/consumers, inserts/updates/deletes and implementation variation; distinguish CDC from event meaning. |
| FND-38 | Show pipeline steps and orchestration control separately: pipeline moves/transforms; orchestration coordinates dependencies, triggers, retries and status. | Operational patterns, failure handling and batch/event-driven variants; avoid depicting orchestration as the transformation itself. |
| FND-39 | Compare warehouse, lake and lakehouse by purpose and characteristic trade-offs, not as mutually exclusive products. | Governance, curation, flexibility, performance and overlap in modern platforms. |
| FND-40 | Distinguish data format, partitioning and compression; show how each changes representation, organisation or storage/transfer cost. | Row/column layout, partition pruning, compression trade-offs and schema evolution; no exhaustive format list. |
| FND-41 | Show work divided across machines, parallel tasks, data movement/coordination and combined results; distinguish query language from query engine. | Parallelism benefits and costs (skew, network, coordination, recovery) and query planning. |
| FND-42 | Show tests checking explicit expectations at data, transformation and pipeline levels; a successful run is not proof of correct data. | Contract/schema/value/relationship/reconciliation/end-to-end tests and representative cases. |
| FND-43 | Show tested release → running service → operational signals/incident response/recovery/controlled change. Distinguish system health from data outcomes. | Ownership, deployment/versioning, maintenance, backups and improvement; do not imply monitoring alone guarantees quality. |

### Part 4 — Organising data (FND-44–57)

| ID | Sketch note must teach independently | Companion page should deepen |
|---|---|---|
| FND-44 | Show an organisation-wide arrangement connecting needs, sources/domains, data/flows, platforms, consumers and cross-cutting controls; not a product stack. | Viewpoints, trade-offs, iterative decisions and retailer journey; architecture is more than a diagram. |
| FND-45 | Show a business domain as coherent meaning/work and ownership as explicit accountability; technical platform operation may sit elsewhere. | Decision rights, shared responsibilities and cross-domain coordination. |
| FND-46 | Start from a consumer outcome and show a supported data offering with purpose, owner, meaning, access, quality expectations, documentation and support. | Consumer journey, product lifecycle and feedback; a dataset or pipeline alone is not a data product. |
| FND-47 | Show the four connected Data Mesh ideas: domain ownership, data as a product, self-service platform and federated computational governance. | Why central bottlenecks arise, how the ideas work together and organisational prerequisites; not a product/technology. |
| FND-48 | Show metadata, integration and automation connecting distributed data without requiring all data to move into one place. | Architectural variation, capabilities and limits; no magical universal fabric layer. |
| FND-49 | Show platform team providing reusable governed capabilities that domain/delivery teams use independently. | Platform-as-product, supported interfaces, controls and the balance between autonomy and standardisation. |
| FND-50 | Show producer-consumer contract expectations and meaningful interoperability; connectivity alone is insufficient. | Structure, semantics, quality, freshness, compatibility, access and change expectations. |
| FND-51 | Distinguish catalogue (find/assess assets) from glossary (shared business definitions); show how they can link. | Discovery workflow, asset metadata and term governance; do not merge their responsibilities. |
| FND-52 | Trace a data item through source and transformations (lineage) while separately showing origin/history evidence (provenance). | Granularity, impact analysis, auditability and practical overlap in terminology. |
| FND-53 | Show fitness-for-use and explicit validation checks against expectations; passing a check is not proof of total quality. | Quality dimensions, context, rules and consequences for consumers/decisions. |
| FND-54 | Show operational signals (freshness, volume, schema, distribution) as detection inputs and lineage/dependencies as diagnostic context; anomaly ≠ defect, alert ≠ root cause. | Monitoring vs observability, investigation and response/ownership. Carry forward required v02 semantic correction. |
| FND-55 | Distinguish master data (shared core entities) from reference data (controlled values/classifications) with a connected example. | Maintenance, identifiers, standards and how the two interact. |
| FND-56 | Show lifecycle from creation/acquisition through use, retention, archive and approved disposal; make retention distinct from archive. | Holds/obligations, copies/derived data, retrieval and balancing utility, risk and cost. |
| FND-57 | Distinguish governance (policies, decision rights, oversight) from stewardship (practical care and coordination). | Roles across teams, accountability and everyday examples; exact operating models vary. |

### Part 5 — Learning from data (FND-58–75)

| ID | Sketch note must teach independently | Companion page should deepen |
|---|---|---|
| FND-58 | Show four question types—describe, investigate, predict, prescribe—as complementary questions, not a mandatory pipeline. | How question framing selects methods/evidence and why description alone does not establish cause or action. |
| FND-59 | Distinguish measurement, metric and KPI; show a metric tied to a clearly defined objective and scope. | Numerator/denominator, population, period, exclusions, source and incentive risks. |
| FND-60 | Show data mapped to visual properties and a chart choice suited to a question; labels, units and scale preserve meaning. | Chart selection, perception and misleading design choices; do not make the image a chart catalogue. |
| FND-61 | Show variables, expressions and equations as notation for quantities/relationships; equals means same value. | A few worked rearrangements and units; keep algebra useful rather than formal. |
| FND-62 | Show input → function → output and a graph with domain/range and change/slope. | Tables/formulas/graphs as representations and average vs instantaneous change bridge to FND-64. |
| FND-63 | Show ordered vector values and matrix rows/columns with dimensions; order and compatible dimensions matter. | Geometric/data interpretations and simple operations; distinguish mathematical vectors from learned embeddings in FND-91. |
| FND-64 | Show derivative as local slope, gradient as multi-input rate information, objective and local optimisation direction. Gradient points toward increase; descent for minimisation is opposite. | Local/global limits, constraints, objective choice and practical discrete decisions. Required v02 artwork correction remains open. |
| FND-65 | Show probability between 0 and 1 for an event under assumptions/model; distinguish outcome/event and conditional context. | Frequency/model interpretations, complement, mutual exclusivity, dependence and conditional probability. |
| FND-66 | Show a distribution as allocation of probability/frequency across possible values; convey shape, centre and spread. | Discrete vs continuous, density, tails and why a sample histogram is not the model itself. |
| FND-67 | Show population vs sample and how selection method shapes representativeness; large sample alone does not remove bias. | Sampling frame, random/stratified/cluster methods, selection bias and sample-to-sample variation. |
| FND-68 | Show descriptive summaries of observed data (centre/spread/shape) and their limits; mean/median can tell different stories. | Robustness, distribution, outliers and why summaries do not automatically explain causes or populations. |
| FND-69 | Show sample statistic/estimate as evidence about an unknown population parameter, with uncertainty interval. | Sampling variability, standard error and correct interpretation of confidence intervals/assumptions. |
| FND-70 | Show null model, observed evidence/test statistic and p-value as compatibility under assumptions—not probability null is true. | Significance, effect size, uncertainty, design and practical importance. |
| FND-71 | Distinguish correlation, regression and causation; use a confounded association example to show association is not cause. | Regression purposes/assumptions and causal reasoning; do not let a fitted line imply causality. |
| FND-72 | Show controlled assignment to conditions and comparison of a predefined outcome; distinguish random assignment from random sampling. | A/B design, implementation, uncertainty, ethics and analysis choices. |
| FND-73 | Show systematic bias in data/measurement/selection/analysis and confounding as a specific third-factor problem. | Sources of bias, causal implications and design/mitigation; avoid reducing bias to personal opinion. |
| FND-74 | Show ordered observations with trend/seasonality/irregular variation and a forecast horizon/range. | Evaluation using only information available at forecast time, uncertainty and updating. |
| FND-75 | Show alternatives, objectives, uncertain consequences and trade-offs; evidence informs but does not choose values/preferences. | Decision tables/trees, expected value, multiple objectives, constraints and accountability; distinguish from numerical optimisation. |

### Part 6 — Machine learning (FND-76–93)

| ID | Sketch note must teach independently | Companion page should deepen |
|---|---|---|
| FND-76 | Show AI as broad field, ML as a subset and deep learning as a subset of ML; rule-based AI remains AI. | Examples and distinctions among task, approach and model family; do not imply all AI learns from data. |
| FND-77 | Show real-world goal → learnable task/example → features and (where supervised) label, with prediction-time boundary. | Problem framing, target availability and leakage risks; features must exist when prediction is made. |
| FND-78 | Show examples with features + known labels used to learn a mapping for new examples. | Training/prediction process, classification/regression examples and limits of memorisation. |
| FND-79 | Show patterns/structure discovered without supplied target labels; clusters are method-dependent patterns, not automatically true categories. | Clustering, anomaly/representation use cases and human interpretation. |
| FND-80 | Show agent–environment interaction: state/observation, action, reward, repeated feedback and learned policy. | Cumulative reward, reward design and limits; do not conflate RL agent with tool-using agentic apps in Part 8. |
| FND-81 | Show training fits parameters, validation guides development choices, and test estimates final performance after choices settle. | Leakage/representativeness/uncertainty; test is not a magic guarantee. |
| FND-82 | Show model as parameterised input-output function, loss as penalty and objective as what training seeks to optimise. | How loss/objective choices shape behaviour and may include regularisation/constraints. |
| FND-83 | Show iterative loop: predict → calculate loss → gradient → parameter update (opposite gradient for minimisation) → repeat/stop. | Batches, epochs, step size, optimiser variants and stopping; keep FND-64's underlying calculus distinct. |
| FND-84 | Show training examples vs unseen intended-use examples and the generalisation gap; performance is environment-relative. | Evidence from validation/test and how shift changes transfer; avoid promising universal performance. |
| FND-85 | Compare underfit, useful fit and overfit; show regularisation discouraging unnecessary complexity and excessive regularisation can underfit. | Complexity, training/validation patterns and regularisation methods; avoid equating complexity only with parameter count. |
| FND-86 | Show the time/availability boundary for legitimate features and evaluation; leaked future/target/test information creates misleading scores. | Target, temporal, preprocessing and evaluation leakage examples and prevention. |
| FND-87 | Distinguish changed input/outcome/relationship distributions from changed model behaviour/performance over time. | Detection, delayed labels and response; state what changed rather than relying only on terminology. |
| FND-88 | Show classification predicts categories and regression predicts numerical values; task is determined by target/use, not algorithm name. | Thresholds, uncertainty, task-aligned loss/evaluation and examples. |
| FND-89 | Distinguish clustering (group by chosen similarity) from dimensionality reduction (fewer dimensions preserving useful structure); latter is not always unsupervised. | Method choices, interpretability and when tasks are combined. |
| FND-90 | Show a tree's feature-based branching to prediction and an ensemble combining multiple models; distinguish bagging/boosting at high level if visual space permits. | Stability, overfit, combination trade-offs and why ensembles increase complexity. |
| FND-91 | Show item → embedding vector and how learned geometry can encode task-relevant relationships; dimensions are not usually human-readable properties. | Similarity, learned representation and task dependence; explicitly distinguish from general mathematical vectors in FND-63. |
| FND-92 | Show evaluation comparing predictions with outcomes using task-suitable metrics and calibration comparing predicted probabilities with observed frequencies. | Validation vs final test roles, metric trade-offs, threshold/decision costs and calibration interpretation. |
| FND-93 | Show deployment into a real workflow and separate service monitoring from model/input/performance monitoring. | Batch/online serving, versioning, feedback, rollback/recalibration/retraining under controlled release. |

### Part 7 — Generative AI (FND-94–111)

| ID | Sketch note must teach independently | Companion page should deepen |
|---|---|---|
| FND-94 | Show neural network layers as parameterised computations and sequence models as handling ordered inputs; avoid literal-brain analogy. | Non-linearity, training and sequence examples; distinguish broad network foundations from transformer detail. |
| FND-95 | Show text → tokenizer → token pieces/IDs → model input; token is not necessarily word or character. | Model-specific vocabularies, multilingual/rare-token effects and context/cost implications. |
| FND-96 | Show autoregressive model estimating next-token possibilities from prior tokens and repeating after appending a selected token. | Probability distribution and context dependence; distinguish model prediction from decoding choice. |
| FND-97 | Show attention scores/weights combining information across positions; self-attention relates positions in the same sequence. Respect causal masking for left-to-right prediction. | Query/key/value intuition and permitted information flow; do not imply future-token access. |
| FND-98 | Show transformer blocks combining attention, feed-forward transformations and supporting mechanisms; order information is required. | Residuals, normalisation, positional methods and architecture variants; not every transformer is identical. |
| FND-99 | Distinguish overlapping categories: foundation model (role/training pattern), LLM (language focus), multimodal (multiple modalities). | Adaptation and category overlap; no universal size threshold or conflation with architecture. |
| FND-100 | Show broad pre-training with a chosen objective producing reusable parameters/representations before adaptation. | Self-supervision, objective variants, data/compute and different modalities. |
| FND-101 | Distinguish fine-tuning as continued targeted training, instruction tuning as a form of fine-tuning, and alignment as broader behaviour-shaping goal. | Methods, objectives and limits; do not imply one universal alignment recipe. |
| FND-102 | Show finite context window and positional information as separate needs: what fits vs where/order it occurs. | Context-budget contents, truncation/retrieval and varying positional methods. |
| FND-103 | Show prompt as task instruction plus relevant context/constraints/output expectation; prompting shapes request, not model parameters. | Prompt examples, task fit, noise, iteration and evaluation; prompting is not fine-tuning. |
| FND-104 | Show model scores/distribution distinct from decoding selection; compare greedy and sampling and show temperature changes distribution shape. | Top-k/top-p and trade-offs; no fixed setting guarantees factuality or quality. |
| FND-105 | Show retrieval from collection: query → candidate retrieval/ranking → useful results; lexical and semantic approaches differ and can combine. | Indexing, relevance, query interpretation and retrieval without implying semantic search always requires vectors. |
| FND-106 | Show query vector compared with stored compatible vectors using a similarity/distance measure to retrieve nearby items. | Exact vs approximate search, indexes, recall/latency trade-offs; connect to embeddings without conflating retrieval broadly with vector search. |
| FND-107 | Show retrieval → selected external context → generative model → response; distinguish preparation/indexing from query-time retrieval/generation. | Chunking, ranking, grounding, source inspection and failure modes; RAG can use lexical, vector or hybrid retrieval. |
| FND-108 | Show fluent output can be false/unsupported and hallucination is one limitation among others; evidence/verification matters. | Causes/conditions, uncertainty, ambiguity, context limits and appropriate verification; do not imply every error is a hallucination. |
| FND-109 | Show task-specific criteria/evidence → evaluation → quality judgement; a fluent demo is not sufficient. | Test sets, human/automated evaluation, task coverage, failure analysis and limits of metrics. |
| FND-110 | Show trained model used for input → inference output, with latency/throughput/resource-cost trade-offs. | Context/input/output length, hardware, batching, concurrency and serving economics; distinguish inference from training and full operations. |
| FND-111 | Show controlled release → serve requests → observe system and output quality → respond → improve safely as a continuous lifecycle. | Deployment patterns, versioning, incidents, costs, model/application evaluation and operational controls. |
| FND-112 | Show human task → AI assistance → understandable output/evidence → review/correction → meaningful human choice/control. | Accessibility, calibrated trust, uncertainty communication, privacy and task-specific control; not a general UI textbook or agent architecture. |

## 5. Cross-book storytelling findings

### S-01 — Strong central mental models, but image independence must be tested in the rendered artefact

Most topics contain a usable central idea and example. That does not prove the final image will teach it. The visual brief must preserve the minimum explanation and key relationship, not merely name the parts or illustrate a metaphor. This is particularly important for process, system, mathematical and comparative concepts.

### S-02 — Examples are a teaching spine, not decoration

A single example is often enough when it carries the concept (garden, transaction, library, retailer, delivery, support assistant). Keep the same example through the visual where it improves comprehension. Add a second example only to clarify a genuinely different case. Do not force a recurring story across every concept.

### S-03 — Essential qualifications must survive visual compression

Examples include: observation is not all reality; a number needs type/unit; passing validation does not prove quality; anomaly is not automatically a defect; gradient and descent point in opposite directions for minimisation; association is not causation; sample size alone does not remove bias; test data must remain separate; clusters are not automatically real categories; vector dimensions are not human-readable features; a model's fluent answer is not evidence. If omitting a qualification makes the visual misleading, it belongs on the image in concise form.

### S-04 — Visual relationships are the story

Arrows, sequence, containment, grouping, direction, axes, polarity, feedback and boundaries carry meaning. The prior FND-54 and FND-64 RCA findings remain active examples. A diagram that includes the correct nouns but connects them incorrectly fails the standalone test.

### S-05 — Companion text should add a second layer of understanding

Use the companion page to explain reasoning, details, exceptions, additional examples, context, applications, limitations, trade-offs, references and cross-links. It should not reproduce the same visual in prose line by line. Where a topic has no companion page yet, its blueprint's companion responsibility is a design contract, not evidence of a published page.

### S-06 — Avoid a universal layout

Foundational, comparative, mathematical, process, system and human-interaction concepts need different visual stories. Keep shared identity, title hierarchy, reading path and legibility; let composition respond to the concept. No fixed panel, word, annotation or illustration quota.

## 6. Priority follow-through before image generation

These are targeted controls, not a new governance layer:

1. **FND-54 v02 and FND-64 v02 remain required** under the existing RCA register. Preserve v01 artwork.
2. **FND-18 series-label correction** remains a known local artwork defect; preserve v01 and correct only in a future revision.
3. **FND-01–08** have approved artwork; this audit does not reopen them. If any future revision is requested, use the per-concept responsibilities above and inspect it beside adjacent notes.
4. **Part 9 (FND-113–132):** apply the same standalone-image/companion-text contract when those blueprints are authored. Do not invent the unconfirmed Part 9 series label.
5. For any candidate, check the central idea, key relationships, primary example, essential qualification, exact labels, visual semantics, legibility at full/normal/thumbnail size and complementarity with the companion page.

No image was generated, approved, replaced or moved. This pass does not release production or alter any topic's author-approval status.

## 7. Recurring repository usability and structure audit

- **Findability/source of truth:** Pass record is in the existing `pilot/` evidence archive; topic files remain canonical for topic-specific teaching and visual briefs; Project Bible remains canonical for global standards; Roadmap remains the sole live status source.
- **Structure:** No new folders, dashboard, template family or duplicate index added.
- **Inventory:** Confirmed 112 topic files FND-01–112 exist. FND-113–132 remain to be authored. This is not a claim that all images or reader pages exist.
- **Status integrity:** Existing approvals and image statuses left unchanged. Pass completion is not topic approval.
- **Navigation:** Record is linked from Roadmap and handover; existing topic/page navigation was not changed.
- **Traceability:** Findings are tied to topic IDs and existing RCA actions.
- **Maintainability:** No mass-format conversion; older and newer blueprint formats are retained where they communicate the required content.
- **Reader usability:** The concept register makes the independent image teaching job and companion depth explicit for all existing topics.
- **Branch/commit:** Work is committed directly to `main`; final commit and links are verified after writes.

## 8. Completion decision and next pass

**Pass 3 complete** for the 112 existing blueprints, with the scope limits above. No architecture change, blanket approval, image generation or book-wide production release.

**Next: Readiness Programme Pass 4 — Visual Identity and Production Pilot.** It should use six representative concept types (simple foundation, comparison, mathematics, system architecture, process and generative AI), inspect actual candidates at full resolution, normal page size, thumbnail and in sequence, and test whether the visual identity is coherent without forcing identical compositions. Freeze or version the global identity only after evidence and explicit author acceptance. Continue to carry the FND-54/FND-64 revisions and FND-18 label defect as local artwork tasks.

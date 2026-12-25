# Knowledge Architecture — The Visual Handbook of Data & AI

**Version:** 1.0 working baseline  
**Purpose:** Define what the handbook covers, how concepts connect, and how readers move between learning and reference.  
**Companion:** `PROJECT_BIBLE.md` defines the book and editorial rules; `PILOT_PLAN.md` defines the first test of this architecture.

## Simple reading guide — the architecture behind the book

This file answers two questions: **what concepts must the book teach, and what must a reader understand first?**

- The nine domains are the book's broad subject areas.
- Each concept has one stable ID and one canonical teaching home.
- The table of contents follows prerequisite order within and across domains. A concept appears once; extra pages are labelled Part I / Part II under that same concept.
- The prerequisite graph is the completeness check. Every essential prerequisite must have its own earlier page or be explicitly taught before it is used. Helpful prerequisites may be briefly recalled.
- Related concepts are cross-referenced, not re-explained. This prevents repetition.
- The conceptual backbone is a navigation aid, not a rigid chapter sequence.

Before a concept is approved for the contents, check: (1) its meaning and scope are distinct; (2) its essential prerequisites are identified; (3) each prerequisite has a teaching home; (4) no existing concept already covers it; (5) its place in the learning sequence is clear.

The detailed domain maps, concept inventory and relationship rules below remain the source of truth. The architecture has not been fully audited for every possible coverage gap yet; do not describe it as complete until that audit is done.

---

## 1. The architecture in brief

Build one connected map of Data and AI. Give every important idea a clear home, explain it from first principles, connect it to related ideas, and make it findable by either its concept or its industry name.

The architecture must be **comprehensive in coverage, selective in depth, and simple to maintain**. It is an editorial tool, not an attempt to model all of computer science as a formal ontology.

### The governing rules

1. **Concept before label.** Explain the problem and underlying idea before the jargon, acronym, product or buzzword.
2. **Prerequisites before complexity.** Advanced concepts must connect to the knowledge they depend on.
3. **One idea, one canonical home.** Give a concept one primary entry and use aliases and cross-references rather than duplicate definitions.
4. **Distinguish concepts that are often bundled.** A shared page or spread does not make two ideas the same concept.
5. **Principles before products.** Explain durable mechanisms before tools and implementations.
6. **Depth follows value.** A term may receive a short decode, a concept spread or a deeper treatment; coverage does not mean equal page space.
7. **Show meaningful connections.** Links should explain a prerequisite, composition, application, contrast or implementation—not merely say “related”.
8. **Make uncertainty visible.** Separate established knowledge from evolving practice, disputed terminology and marketing claims.
9. **Keep the model lightweight.** Maintain a small set of fields and relationship types. Add complexity only when it solves a recurring editorial problem.

## 2. The conceptual backbone

Use this chain as the book's organising lens:

**Reality → Representation → Evidence → Intelligence → Decision → Action → Outcome → Learning**

| Stage | What it asks | Typical concepts |
|---|---|---|
| Reality | What exists or happens? | Events, entities, people, processes, observations |
| Representation | How do we describe it in a form we can store or process? | Data, information, metadata, schemas, models, vectors |
| Evidence | How do we know the representation is useful and trustworthy? | Measurement, quality, provenance, statistics, uncertainty |
| Intelligence | What can we infer, predict, classify, generate or understand? | Analytics, machine learning, language models, retrieval |
| Decision | What should be done, given objectives and constraints? | Metrics, policies, optimisation, judgement, risk |
| Action | How is a decision carried out? | Applications, APIs, workflows, automation, agents |
| Outcome | What changed and how do we assess the result? | Performance, impact, cost, risk, user outcome |
| Learning | What should be corrected or improved next? | Feedback, evaluation, monitoring, adaptation, governance |

This is a map, not a mandatory linear chapter order. Many topics span multiple stages. Use it to reveal connections and help readers understand why a technology or practice exists.

## 3. Knowledge domains and coverage map

The nine domains are **navigation homes**, not isolated silos. Assign each concept one primary domain, then cross-link it to the others it meaningfully supports. The coverage below is intentionally broad; it is a scope guide, not a quota or a final table of contents.

### 1. Foundations of Data and Information

**Central question:** How do we describe the world so that people and systems can reason about it?

- Reality, events, observation and measurement.
- Entities, attributes, relationships, identifiers and reference values.
- Data, information, knowledge and context.
- Data types, values, units, formats, encoding and representation.
- Metadata, schemas, semantics, definitions, taxonomies and ontologies.
- Time, timestamps, granularity, missing values and uncertainty.
- Structured, semi-structured and unstructured data.

### 2. Computing and Software Foundations

**Central question:** What does a computer do with information, and how do software systems work together?

- Digital systems, bits, bytes, binary and number representation.
- Hardware, memory, storage, operating systems and processes.
- Programming languages, algorithms, data structures and complexity.
- Software, applications, services, components and interfaces.
- Networks, the internet, protocols, requests and responses.
- APIs, messaging, integration and event-driven communication.
- Distributed systems, concurrency, availability and failure.
- Cloud computing, containers, virtualisation and serverless patterns.
- Foundational security concepts: identity, authentication, authorisation and encryption.

### 3. Data Engineering and Platforms

**Central question:** How is data collected, stored, transformed, moved and made usable at scale?

- Files, object storage, databases and database management systems.
- Relational and non-relational data stores; operational and analytical workloads.
- Data modelling, tables, keys, constraints, indexes and transactions.
- Query languages and SQL.
- Ingestion, extraction, transformation, loading and ELT patterns.
- Batch, streaming, events and change data capture.
- Pipelines, orchestration, scheduling, dependencies and retries.
- Warehouses, lakes, lakehouses and analytical platforms.
- Data formats, partitioning, compression and table formats.
- Distributed processing, query engines and scalable computation.
- Messaging and streaming platforms; caching and performance basics.
- Reliability, testing, deployment and operational monitoring of data systems.

### 4. Data Architecture, Governance and Management

**Central question:** How should data capabilities be organised, owned, described, shared and controlled?

- Data architecture, system boundaries and architecture patterns.
- Domains, domain ownership and accountability.
- Data products, product interfaces and consumer expectations.
- Data Mesh principles and implementation realities.
- Data Fabric and related integration/metadata approaches.
- Self-service platforms and federated computational governance.
- Data contracts, interoperability and shared standards.
- Data catalogues, business glossaries, lineage and provenance.
- Data quality, validation, profiling, observability and issue management.
- Master data, reference data, lifecycle, retention and archival.
- Access control, stewardship, privacy and policy enforcement.

### 5. Analytics, Statistics and Decision Science

**Central question:** How do we turn observations into evidence, insight and better decisions?

- Descriptive, diagnostic, predictive and prescriptive analytics.
- Measurement, metrics, indicators and data visualisation.
- Probability, distributions, sampling and descriptive statistics.
- Statistical inference, estimation, confidence intervals and hypothesis tests.
- Correlation, regression, causation and causal inference.
- Experiments, A/B tests, observational studies and bias.
- Forecasting, time series and uncertainty.
- Segmentation, optimisation and decision analysis.
- Communication of evidence, uncertainty and analytical results.

### 6. Machine Learning

**Central question:** How can systems learn patterns from data and use them to make predictions or decisions?

- AI, machine learning, deep learning and learning paradigms.
- Problem framing, labels, features and training examples.
- Supervised, unsupervised, semi-supervised and reinforcement learning.
- Training, validation, test data and cross-validation.
- Models, parameters, objectives, loss functions and optimisation.
- Generalisation, overfitting, underfitting and regularisation.
- Bias–variance, leakage, distribution shift and model drift.
- Classification, regression, clustering and dimensionality reduction.
- Trees, ensembles, neural networks and representation learning.
- Embeddings and vector representations (with links to Generative AI).
- Evaluation metrics, calibration, monitoring and deployment basics.

### 7. Generative AI and Foundation Models

**Central question:** How do models learn broad patterns and generate or transform content?

- Artificial neural networks and sequence modelling foundations.
- Tokens, tokenisation, language modelling and next-token prediction.
- Attention, self-attention and Transformer architecture.
- Pre-training, fine-tuning, instruction tuning and alignment approaches.
- Large language models, foundation models and multimodal models.
- Context windows, positional information, prompting and decoding.
- Sampling, temperature and generation controls.
- Embeddings, semantic search, information retrieval and vector search.
- Retrieval-Augmented Generation (RAG) and grounding approaches.
- Model limitations, hallucinations, evaluation and factuality.
- Applications, model adaptation, inference cost and system design.

### 8. Agentic Systems and AI Applications

**Central question:** How can AI systems use tools, state and feedback to carry out multi-step tasks?

- Agents, agentic systems and degrees of autonomy.
- Tool use, function/tool calling and execution environments.
- Planning, task decomposition and action selection.
- State, context, memory and persistence.
- Observe–reason–act loops, feedback and stopping conditions.
- Workflows, orchestration and the distinction between automation and agency.
- Single-agent and multi-agent patterns; coordination and delegation.
- Interfaces and protocols for connecting models, tools and context (including MCP as an evolving protocol topic).
- Permissions, sandboxing, human approval and operational controls.
- Tracing, evaluation, reliability, failure recovery and cost management.

### 9. Trust, Risk and Responsible Use

**Central question:** How do we make data and AI systems safe, fair, secure, accountable and worth relying on?

- Data and model security, threat modelling and access control.
- Privacy, consent, minimisation and sensitive-data handling.
- Data governance, model governance and accountability.
- Fairness, bias, inclusion and disparate impact.
- Transparency, interpretability and explainability.
- Provenance, traceability, reproducibility and auditability.
- Quality, robustness, reliability and resilience.
- AI safety, misuse, human oversight and escalation.
- Risk assessment, controls, standards and regulation.
- Emerging practices and claims that require date-specific review.

## 4. How concepts are represented

A concept is the smallest unit with a stable explanation and one canonical place in the knowledge map. In this book, each canonical concept receives one complete visual page by default. A genuinely complex concept may use Part I / Part II pages, but it retains one concept ID and appears only once in the contents.

### Concept types

Use a simple type label when it helps clarify what a reader is looking at:

- **Foundation:** an idea needed to understand many others (e.g. data, probability, algorithms).
- **Principle:** a durable rule or organising idea (e.g. data minimisation).
- **Mechanism:** how something works (e.g. attention, gradient descent).
- **Method:** a repeatable way to solve a problem (e.g. clustering, A/B testing).
- **Architecture or pattern:** an arrangement of components or responsibilities (e.g. Data Mesh, lakehouse).
- **Technology or platform:** an implementation or technology family (e.g. a distributed processing engine).
- **Practice or control:** an operational activity or safeguard (e.g. data profiling, human approval).
- **Metric or evaluation method:** a way to assess something (e.g. precision, recall).
- **Term or claim:** a widely used label whose meaning needs explanation or qualification.
- **Product or vendor example:** normally an example inside an entry, not a canonical concept of its own.

A single topic can have more than one useful aspect, but give it one primary type for navigation. Do not force every entry into a rigid taxonomy.

### When does a term deserve its own concept?

Create a distinct concept node when it has a meaning, mechanism, problem or mental model that the reader should understand separately. Prefer an alias or cross-reference when the difference is only naming. Do not combine two distinct concepts into one teaching page. Give each concept its own page and connect them with cross-references.

Examples:

- SQL is a query language, not a database.
- ETL and ELT are distinct process patterns and deserve separate identities, even when compared on one spread.
- Attention is a mechanism; a Transformer is an architecture that uses attention mechanisms.
- A vector is a mathematical object; an embedding is a representation produced or learned for an item.
- RAG is a system pattern combining retrieval with generation; it is not synonymous with vector search.
- MCP is a protocol/interface topic; it is not another name for an agent or tool use.
- “AI-powered” is usually a claim or marketing label, not a precise technical concept without further context.

## 5. Lightweight concept record

Keep the graph maintainable. A concept does not need a long form. The following fields are sufficient for the working architecture:

| Field | Required content |
|---|---|
| ID | Stable short identifier (e.g. `DE-05`) |
| Canonical name | The name used as the main entry |
| Type | One primary concept type from Section 4 |
| Primary domain | One of the nine domains |
| Plain-English core | One or two sentences explaining the idea |
| Problem or purpose | Why it exists / what it helps solve |
| Aliases | Acronyms, alternate names and common search terms |
| Prerequisites | Essential and helpful concepts, distinguished |
| Key relationships | A small number of meaningful typed links |
| Applications | Where it is used or what it enables |
| Entry depth | Quick Decode / Concept Spread / Deep Dive / Concept Cluster |
| Stability | Evergreen / evolving / emerging |
| Evidence status | Established / mixed / disputed / market-defined |
| Sources and review | Source register, last checked and review trigger |

For early inventory work, the first eight fields are enough. Complete the remaining fields during research and writing. Do not delay adding a useful concept because every field is not yet known.

## 6. Relationship rules

Use a small vocabulary and define direction consistently. Write relationships so a future editor can read them without guessing.

| Relationship | Direction and meaning | Example |
|---|---|---|
| `prerequisite_for` | A must be understood before B; mark as **essential** or **helpful** | Generalisation → Overfitting |
| `builds_on` | B extends or combines A | RAG builds on retrieval and generation |
| `part_of` | A is a component of B | A quality dimension is part of data quality |
| `enables` | A makes B possible or more practical | Reliable ingestion enables analytics |
| `applied_in` | A is used in B | Statistical inference is applied in experimentation |
| `implemented_by` | A concept is implemented by B | A processing pattern may be implemented by different platforms |
| `alternative_to` | A and B are different ways to address a similar need | Batch processing and stream processing for different latency needs |
| `contrasts_with` | A and B are often confused or usefully compared | Correlation contrasts with causation |
| `evaluated_by` | A is assessed using B | A classifier is evaluated by suitable metrics |
| `alias_of` | A is another name for the same canonical concept | Acronym → canonical name |

### Graph discipline

- Use `prerequisite_for` only when there is a genuine teaching dependency. Mark essential versus helpful.
- Treat the prerequisite subgraph as a directed acyclic graph (DAG). If a cycle appears, review the edge or split a concept; do not hide the cycle.
- Other relationship types may be bidirectional or cyclic where the relationship genuinely is.
- Do not infer that A causes B merely because A is a prerequisite or correlated with it.
- Avoid the generic “related to” edge unless no more precise relationship is defensible. If it is used temporarily, add a note and resolve it during review.
- Keep the graph as an editorial map. A spreadsheet or small table is sufficient initially; a graph database or custom application is not required.

## 7. Reader navigation

The book must support two ways into the same knowledge system.

### Learning path

A reader follows prerequisites from simple ideas to more demanding ones. The graph can support several optional routes rather than one compulsory sequence:

1. **Data foundations:** reality → observation → data and information → representation → metadata and schema.
2. **Data practitioner:** computing basics → databases and SQL → transformation → pipelines → platforms → architecture, quality and governance.
3. **Analyst:** data foundations → measurement → probability and statistics → visualisation → inference and experiments → forecasting and decisions.
4. **Machine learning:** statistics → problem framing → features and models → training and evaluation → generalisation → model families.
5. **Generative AI:** neural networks → language modelling → tokens → attention and Transformers → foundation models → prompting, retrieval and RAG.
6. **Agentic systems:** models and inference → tools → state and feedback → planning → orchestration and agent patterns → evaluation and oversight.
7. **Trust and governance:** data quality and provenance → security and privacy → model evaluation → fairness, explainability, risk and controls.

These are routes, not fixed chapter orders. Readers can move between routes through cross-references.

### Reference path

A reader enters through a term heard in a meeting, course, job description or article. The index should take them through:

**Term or acronym → canonical concept → plain-English meaning → underlying mechanism → related concepts → deeper entry or learning path.**

Include alphabetical, thematic and acronym/alias navigation. Keep vendor and product names searchable where useful, but route them to the underlying concept rather than multiplying duplicate entries.

## 8. Timelessness, maturity and evidence

Keep two judgements separate:

**Stability** describes how likely the underlying idea is to remain useful:

- **Evergreen:** durable foundations and principles.
- **Evolving:** established ideas whose implementations or common practices change.
- **Emerging:** new or unsettled approaches that may change substantially.

**Evidence status** describes how confidently the explanation can be stated:

- **Established:** strong agreement or authoritative specification.
- **Mixed:** legitimate variation, active research or context-dependent practice.
- **Disputed / market-defined:** competing meanings, weak consensus or claims driven mainly by marketing.

Do not confuse popularity with maturity, or maturity with correctness. Date-check changing technical details, standards, vendor claims and regulation. Explain the enduring idea separately from current examples.

## 9. Buzzword and technology policy

For every candidate term, ask:

1. Is it a new concept, an established concept with a new name, a framework, a product category or marketing language?
2. Is there a recognised definition? Whose definition is it?
3. Does the term have multiple meanings across organisations or vendors?
4. What should the reader understand before encountering it?
5. What is established, what is an implementation choice, and what is aspirational?
6. Is it important and durable enough to include?

Editorial examples:

- **Data Mesh:** explain its sociotechnical principles, organisational implications and implementation trade-offs; do not describe it as a database or single product.
- **Data Fabric:** show common architecture interpretations and overlap with other integration and metadata approaches; avoid implying one universal definition.
- **Agentic AI:** distinguish an agentic system's actual goal-directed loop, tool access, state and oversight from simple prompting or marketing claims.
- **RAG:** explain the retrieval and generation pipeline and why retrieval does not guarantee correct answers.
- **Autonomous enterprise:** label as an aspiration or strategic vision unless a specific, testable capability is being discussed.
- **Self-healing:** explain the detection, diagnosis and remediation mechanism, including boundaries and failure modes.
- **AI-powered:** identify which component uses AI and what work it actually performs; otherwise treat the phrase as an unsubstantiated claim.

## 10. Research and source register

Research the concept, not just the phrase. For each entry, record enough evidence to support its central definition, mechanism, example and limitations.

### Source priority

1. Original research and foundational textbooks.
2. Standards bodies, formal specifications and consensus documentation.
3. Official technical or framework documentation (especially for implementation details).
4. Reputable educational and reference material.
5. Industry writing and community discussion for emerging terminology, independently checked against stronger sources.

### Minimum source record

- Concept ID and claim supported.
- Source title, author/organisation and URL or bibliographic details.
- Source type and authority.
- Publication or version date, where available.
- Date checked.
- What the source supports—and what it does not establish.
- Evidence status and any unresolved disagreement.
- Next review trigger (e.g. new standard, major version, fast-moving practice).

Use primary sources when possible. A vendor document may establish what that vendor's product does; it does not automatically establish a universal definition. Avoid citing a source merely because it repeats a popular claim.

## 11. Pilot concept sequence

The pilot is a small test of the book's one-concept-per-page method. It is not a collection of multi-concept spreads.

| Order | Canonical concept | Concept ID | Pilot page |
|---:|---|---|---|
| 1 | Data | `FND-04` | `FND-SP-01-P01` |
| 2 | Information | `FND-05` | `FND-SP-01-P02` |

Each page teaches its own concept completely. Data is a foundation for Information; Context and Meaning (`FND-09`) is also an essential foundation for Information and must be established before it is relied upon. Metadata (`FND-06`) is a later concept and is only a brief forward reference in this pilot.

The wider concept inventory may contain other pilot candidates, but no comparison topic (for example ETL vs ELT or Correlation vs Causation) is automatically a combined teaching page. Each canonical concept receives its own page and canonical home.

### Supporting foundation nodes

These nodes support the pilot but do not all need their own pilot spreads. Four additions close gaps found during dependency review; they are supporting concepts, not a change to the pilot scope.

| ID | Supporting concept | Primary home | Why it is needed in the pilot |
|---|---|---|---|
| `FND-01` | Reality and Events | Foundations | Gives observations something to represent |
| `FND-02` | Observation and Measurement | Foundations | Explains one important source of data; not the only source |
| `FND-03` | Entity | Foundations | Helps explain what records and attributes describe |
| `FND-07` | Representation and Encoding | Foundations | Explains how values are represented and stored |
| `FND-08` | Schema | Foundations | Describes structure, fields and constraints |
| `FND-09` | Context and Meaning | Foundations | Makes interpretation, relevance and intended use explicit |
| `CMP-01` | Algorithm | Computing | Supports model-training and computational explanations |
| `CMP-02` | Query | Computing | Helps distinguish a query from the language used to express it |
| `DE-01` | Database and Database Management System (DBMS) | Data Engineering | Provides the system context for SQL; keep database and DBMS distinct in the entry |
| `DE-02` | Data Transformation | Data Engineering | Shared transformation idea behind ETL and ELT |
| `DE-03` | Data Store and Analytical Warehouse | Data Engineering | Gives SQL and data movement practical destinations |
| `DE-04` | Data Pipeline | Data Engineering | Explains movement and sequencing in ETL/ELT |
| `DE-08` | Relational Model and Tables | Data Engineering | Essential structure for the pilot's SQL explanation |
| `DA-01` | Data Domain | Architecture and Management | One of the organising ideas in Data Mesh |
| `DA-02` | Domain Ownership | Architecture and Management | Explains distributed accountability |
| `DA-03` | Data Product | Architecture and Management | Explains data as a product for consumers |
| `DA-04` | Self-Service Data Platform | Architecture and Management | Explains shared platform capabilities |
| `DA-05` | Federated Computational Governance | Architecture and Management | Explains common rules with distributed execution |
| `DQ-02` | Data Quality Dimensions | Architecture and Management | Names the attributes through which quality is assessed |
| `DQ-03` | Data Validation | Architecture and Management | Shows one practice used to test quality requirements |
| `STAT-01` | Statistical Relationship and Association | Analytics and Statistics | Foundation for correlation and its comparison with causation |
| `STAT-04` | Causal Inference and Study Design | Analytics and Statistics | Explains how causal claims are investigated and what assumptions matter |
| `ML-01` | Model | Machine Learning | What is fitted or learned |
| `ML-02` | Model Training | Machine Learning | How a model is fitted to data |
| `ML-03` | Generalisation | Machine Learning | How performance on unseen cases matters |
| `ML-05` | Vector | Machine Learning | Mathematical foundation for embeddings and attention representations |
| `GEN-01` | Neural Network | Generative AI foundations | Background for neural attention and Transformer architecture |
| `GEN-04` | Language Model | Generative AI | Model family commonly used in RAG and modern AI agents |
| `GEN-05` | Information Retrieval | Generative AI / retrieval | Core retrieval component in RAG |
| `GEN-06` | Similarity Search | Generative AI / retrieval | One possible retrieval technique; not required by every RAG design |
| `AG-02` | Tool Use | Agentic AI | A common agent capability, not a universal requirement |
| `AG-03` | Planning | Agentic AI | A possible capability for multi-step tasks, not universal |
| `AG-04` | Feedback Loop | Agentic AI | Helps distinguish iterative agent behaviour from one-shot response |
| `AG-05` | Agent Environment, Goals and State | Agentic AI | Provides the operating context for an agent's goal-directed behaviour |

### Validated prerequisite map

The arrow direction is **prerequisite → concept being learned**. `E` means essential for the explanation at the intended pilot depth; `H` means helpful background that may be introduced briefly in the entry. These are teaching dependencies, not claims that the concept cannot exist without the other concept.

| Target concept | Essential prerequisites (E) | Helpful prerequisites (H) |
|---|---|---|
| `FND-02` Observation and Measurement | — | `FND-01` |
| `FND-04` Data | — | `FND-02`, `FND-03`, `FND-07` |
| `FND-05` Information | `FND-04`, `FND-09` | — |
| `FND-06` Metadata | `FND-04` | `FND-08`, `FND-09` |
| `DE-08` Relational Model and Tables | — | `DE-01`, `FND-08` |
| `DE-05` SQL | `DE-08` | `CMP-02`, `DE-01` |
| `DE-06` ETL | `DE-02` | `DE-04` |
| `DE-07` ELT | `DE-02` | `DE-04` |
| `DA-06` Data Mesh | — | `FND-04`, `DA-01`, `DA-02`, `DA-03`, `DA-04`, `DA-05` |
| `DQ-01` Data Quality | `FND-04`, `FND-09` | — |
| `STAT-02` Correlation | `STAT-01` | — |
| `STAT-03` Causation | — | `STAT-01` |
| `STAT-04` Causal Inference and Study Design | — | `STAT-01` |
| `ML-02` Model Training | `ML-01` | — |
| `ML-03` Generalisation | `ML-02` | — |
| `ML-04` Overfitting | `ML-03` | `ML-01`, `ML-02` |
| `ML-06` Embedding | `ML-05` | `FND-07` |
| `GEN-02` Attention | — | `GEN-01`, `ML-05` |
| `GEN-03` Transformer | `GEN-02` | `GEN-01` |
| `GEN-05` Information Retrieval | — | `FND-05` |
| `GEN-07` Retrieval-Augmented Generation | `GEN-04`, `GEN-05` | `GEN-06`, `ML-06` |
| `AG-01` AI Agent | `AG-05` | `AG-02`, `AG-03`, `AG-04`, `GEN-04` |

**Validation result:** 50 directed prerequisite links were checked: 17 essential and 33 helpful. A topological sort of the prerequisite subgraph completed successfully; no prerequisite cycle was found. The review covered 50 concept nodes in total: 16 pilot concepts and 34 supporting concepts. Four support concepts are connected through semantic relationships rather than prerequisite edges, because they are components, practices or application contexts—not knowledge that must be mastered first.

### Important non-prerequisite relationships

Do not force every useful connection into the prerequisite graph. Record these as typed relationships:

| From | Relationship | To | Meaning |
|---|---|---|---|
| `DQ-02` Data Quality Dimensions | `part_of` | `DQ-01` Data Quality | Dimensions describe aspects of quality; they are not separate prerequisites |
| `DQ-03` Data Validation | `applied_in` | `DQ-01` Data Quality | Validation tests selected requirements; it is not the whole of quality management |
| `CMP-01` Algorithm | `applied_in` | `ML-02` Model Training | Training uses algorithms to fit model parameters |
| `DE-05` SQL | `applied_in` | `DE-03` Data Store and Analytical Warehouse | SQL is commonly used with relational data stores and analytical systems |
| `DE-06` ETL | `contrasts_with` | `DE-07` ELT | They differ in the relative placement and timing of transformation |
| `STAT-02` Correlation | `contrasts_with` | `STAT-03` Causation | Association does not by itself establish a causal effect |
| `GEN-02` Attention | `part_of` | `GEN-03` Transformer | Attention is a mechanism used by Transformer architectures, not a synonym for one |
| `GEN-06` Similarity Search | `applied_in` | `GEN-05` Information Retrieval | Similarity search is one retrieval approach among several |
| `ML-06` Embedding | `enables` | `GEN-07` Retrieval-Augmented Generation | Embeddings can support semantic retrieval in RAG; they are not mandatory in every design |
| `AG-02` Tool Use | `enables` | `AG-01` AI Agent | Tools extend what an agent can do, but tool use alone does not make a system an agent |

### What the dependency review changed

1. Added `FND-09 Context and Meaning`. The earlier graph relied on “context” without giving it a stable place. It is essential to the working data-management explanation of information and to fitness-for-use quality.
2. Added `DE-08 Relational Model and Tables`. “Database” alone was too broad to support a precise beginner explanation of SQL.
3. Added `STAT-04 Causal Inference and Study Design`. The Correlation vs Causation spread needs to show how causal conclusions are supported by design and assumptions, not just state that correlation is not causation.
4. Added `AG-05 Agent Environment, Goals and State`. The AI Agent spread needs a clear account of what an agent acts on and what it is trying to achieve. Tool use, planning and feedback are common capabilities, not universal defining requirements.
5. Reclassified data quality dimensions and validation as components/practices rather than prerequisites. They belong in the entry's explanation, but a reader need not master them before learning what data quality means.
6. Kept similarity search and embeddings as helpful RAG foundations only. RAG can use sparse, dense or hybrid retrieval; vector search is not a definitional requirement.

The pilot is not a representative test of every domain. It directly samples Foundations, Data Engineering, Architecture and Management, Analytics, Machine Learning, Generative AI and Agentic AI. Computing is represented mainly through supporting concepts, while Trust and Risk is touched through Data Quality rather than a dedicated spread. Both domains need deliberate coverage in the later full knowledge inventory; this is a scope note, not a reason to expand the current pilot.

## 12. Common distinctions that the architecture must protect

These distinctions are editorial guardrails. They are not all separate spreads, but the entries must not blur them.

- **Data / information:** data can be meaningful in context; information is not simply “data with meaning” in every discipline. Explain the chosen working distinction and its limits.
- **Metadata / schema:** a schema describes structure and constraints; metadata is broader and may include ownership, definitions, lineage, sensitivity and freshness.
- **SQL / database:** SQL is a language; a database is an organised collection or system for managing data.
- **ETL / ELT:** distinguish where and when transformation occurs; real architectures can mix both patterns.
- **Data Mesh / Data Fabric:** explain their different emphases and the variation in how organisations use the terms.
- **Data quality / validation:** quality is fitness for use across dimensions; validation is one way to test specified rules.
- **Correlation / causation:** association alone does not establish a causal effect; causal conclusions depend on design and assumptions.
- **Overfitting / data leakage / distribution shift:** related risks, but different failure mechanisms.
- **Vector / embedding:** a vector is a mathematical representation; an embedding is a learned or constructed representation of an item in a vector space.
- **Attention / Transformer:** attention is a mechanism; Transformer is an architecture that uses attention as a central component.
- **RAG / vector search:** RAG combines retrieval and generation; vector search is one possible retrieval technique.
- **Workflow / agent:** workflows can be predefined; agentic systems select or adapt actions based on model output, state and feedback within configured boundaries.
- **Prediction / decision / action / outcome:** a prediction estimates; a decision selects; an action executes; an outcome is what happens.

## 13. Selection, depth and page treatment

Select concepts using these questions:

- Does it unlock understanding of other concepts?
- Is it common in real Data and AI work or conversation?
- Does it resolve a meaningful beginner misconception?
- Is it technically distinct from concepts already covered?
- Does it have a useful mechanism or mental model to teach?
- Is it durable, or can it be clearly labelled as evolving?
- Can a visual make it substantially easier to understand?

Choose the entry format according to learning need:

| Format | Typical use |
|---|---|
| Quick Decode | A concise term or idea that can be explained accurately in one page |
| Concept Spread | A core concept with intuition, mechanism, example and connections |
| Deep Dive | A difficult mechanism, architecture, mathematical idea or important set of trade-offs |
| Concept Cluster | Several tightly connected concepts that are clearer when taught together |

A term may be indexed without receiving its own full entry. A vendor product normally appears as an implementation example unless understanding it independently has clear reader value.

## 14. Architecture quality checks

### For every concept

- Is the canonical name unambiguous and discoverable through aliases?
- Is it a real distinct concept, or should it be an alias or cross-reference?
- Is its type and primary domain clear?
- Can it be explained without unexplained jargon?
- Are the problem, mechanism and scope stated accurately?
- Are essential and helpful prerequisites distinguished?
- Are relationships typed and correctly directed?
- Are common confusions and limits recorded?
- Is its stability and evidence status honest?
- Are sources appropriate to the claims?
- Is the entry depth proportionate to its value?

### For the graph

- No duplicate canonical concepts without a documented reason.
- Every alias resolves to one canonical concept or is explicitly ambiguous.
- Every pilot node has a primary domain and stable ID.
- The prerequisite subgraph has no cycles.
- Every advanced pilot concept connects to its foundations.
- Cross-domain links are meaningful rather than decorative.
- Combined spreads preserve distinct concept identities.
- A beginner can follow at least one coherent route through the pilot.
- A reference reader can find a concept from common terminology.

### For the knowledge universe

- All nine domains have a clear purpose and no major unowned topic.
- Avoid double-counting shared concepts; choose a primary home and cross-link.
- Add a new domain only if a sustained body of knowledge cannot be placed sensibly in the existing map.
- Do not add entries merely to reach a page or word-count target.

## 15. What is complete—and what remains open

**Completed for the pilot baseline:** the nine-domain coverage map, conceptual backbone, concept and relationship rules, dual navigation paths, maturity and buzzword policy, source expectations, 12-spread/16-concept mapping, supporting-node inventory, essential/helpful prerequisite labels and a successful acyclic check of the 50 prerequisite links.

**Still open:** later pilot entries may reveal additional support concepts or require edge changes. The current graph is structurally acyclic, but its conceptual completeness must continue to be tested as manuscripts are researched. Full coverage of all nine domains will be assessed during the full knowledge inventory, not inferred from this pilot.

**Current architecture status:** pilot dependency validation complete; use this map as the working baseline. Amend it when evidence from a concept dossier reveals a real missing dependency, duplicate or incorrect relationship. Record the reason for every structural change.

## 16. Visual concept-board publishing format

The concept graph determines **what** is taught and how ideas connect; the visual board determines **how one concept is made understandable at a glance**. Do not confuse the graph with the page layout.

- Give each substantial canonical concept one primary visual anchor: a one-page landscape board where feasible.
- Keep concept identities separate even when two concepts share one comparison board (for example, Data and Information; ETL and ELT; Correlation and Causation; Attention and Transformer).
- Choose the visual form from the concept: map, labelled illustration, comparison, sequence, layered architecture, table, chart or worked example. Do not force every topic into a radial mind map.
- Build a visible reading path: start point → main idea → components/relationships → example → caveat or memory cue. Avoid crossing arrows and unlabelled branches.
- Use concise labels and explain non-obvious relationships. Colour groups information but never carries meaning alone.
- Keep exact technical labels, formulas, table values and arrows editable; generated images may provide illustration but are not authoritative diagrams.
- For a two-page spread, use two coordinated landscape pages. No essential label, equation or comparison may disappear into the binding gutter.

The physical book is expected to use a landscape format, with A-series landscape (~1.414:1) as an initial print-layout hypothesis. Separately, the current digital sketch-note pilot uses one 16:9 PNG per page because that is the agreed image-generation canvas. Do not conflate the digital artwork ratio with the eventual physical page trim; adapt artwork after the print test. Final trim, binding and print method remain open.


## 17. From concept graph to page blueprint

The knowledge graph and the page blueprint solve different problems:

- The **knowledge graph** defines what concepts exist, what they mean, what they depend on and how they relate.
- The **research dossier/manuscript** establishes the technically supported explanation.
- The **textual page blueprint** specifies exactly what a particular page must teach and show.
- The **visual artwork** renders that approved page specification; it does not define or validate the concept.

A single spread may teach more than one canonical concept, and one canonical concept may require multiple pages. Never merge concept IDs merely because two terms share a comparison board.

### Page-to-concept mapping rules

1. Every page must reference one or more canonical concept IDs.
2. Each page has one primary learning objective and one core message.
3. Comparison pages must preserve the distinct definitions and boundaries of each concept.
4. Supporting concepts may appear as context, but should not be taught in depth unless their own entry is in scope.
5. Cross-references must point to existing concept IDs or be marked as proposed nodes; never invent an ID.
6. The page blueprint must not imply a stronger relationship than the graph supports. In particular, prerequisite, building-block, contrast, implementation and application relationships must remain distinct.
7. The page order is an editorial learning sequence, not necessarily a claim that every concept is a strict prerequisite of the next.

### Visual production status is not concept status

Track separately whether a concept is researched, manuscript-drafted, blueprint-approved, artwork-generated, visual-QA-approved and reader-tested. A concept is not “complete” merely because an image exists. The README roadmap tracks the production stage; this architecture tracks conceptual identity and relationships.

### Current pilot canvas decision

For the first digital sketch-note pilot, each page is a separate 16:9 landscape PNG. This reflects the agreed image-generation workflow and should not be confused with the physical book trim. The physical landscape page proportion, resolution, gutter, binding and printer route remain open until a printed dummy is evaluated.

## 18. Operational dependency management and concept progression

The concept graph is the book's learning architecture and the control mechanism for production order. A topic may be visually independent, but it must never be intellectually disconnected from its prerequisites.

### 18.1 Canonical concept identity

Every concept receives one stable ID and one canonical name. IDs are never recycled when concepts are renamed, moved between domains or combined into a spread. A spread may teach multiple concepts; the concept nodes remain distinct. Alternate labels belong in aliases, not duplicate nodes.

A topic file must list:
- Concepts taught directly (primary and secondary).
- Essential prerequisites: understanding is required before this concept can be taught responsibly.
- Helpful prerequisites: useful context, but the topic can introduce a short recap.
- Downstream concepts enabled by this topic.
- Important contrasts, alternatives and non-prerequisite relationships.

### 18.2 Dependency semantics and readiness

Use only the relationship vocabulary in Section 6. For production sequencing, interpret prerequisite edges as follows:

- **Essential:** a learner needs the prerequisite concept first. If it is not yet taught, either move the topic later or add a clearly scoped foundation explanation and link it to the canonical concept.
- **Helpful:** the topic may proceed with a concise recap, glossary cue or cross-reference.
- **Builds on:** the new concept extends or combines earlier concepts; document the specific idea it reuses.
- **Contrasts with:** teach the distinction explicitly where confusion is likely; this is not a prerequisite edge.

A concept is **ready for authoring** when its essential prerequisites are taught or explicitly covered as foundations in the same learning unit, its scope is stable enough to research, and its intended reader outcome is clear. A concept is **ready for blueprinting** only after research and the first-principles explanation have passed review. A concept is **ready for image production** only after its current blueprint version is explicitly human-approved.

### 18.3 Dependency review before drafting

For every new topic, ask:

1. What must the reader already understand?
2. Which prerequisite is essential versus merely helpful, and why?
3. Does the current book sequence respect those dependencies?
4. Is a prerequisite missing from the knowledge inventory?
5. Can the topic teach a minimal foundation without duplicating another entry?
6. Which later concepts will reuse this idea?
7. Would changing this edge create a cycle or make an existing learning path incoherent?

When a dependency changes, update the canonical graph and affected topic records. Review downstream topics whose readiness or explanation may have changed. Do not silently change graph edges inside an individual topic file only.

### 18.4 Graph validation rules

The prerequisite subgraph must remain a directed acyclic graph. Before accepting a graph change:
- Verify that both endpoint concept IDs exist.
- Verify the edge direction and essential/helpful classification.
- Check for cycles.
- Check that every pilot spread's taught concepts map to canonical nodes.
- Check that the proposed production order respects essential prerequisites.
- Record the reason for adding, removing or reclassifying an edge.

A small script or spreadsheet check is sufficient. The graph database is not a prerequisite for good dependency management.

### 18.5 First-principles and evidence linkage

A concept record should connect the knowledge graph to its teaching argument:
- The real-world problem or question.
- The core mental model and mechanism.
- Assumptions, boundary conditions and failure modes.
- The most useful example and common misconception.
- The claims requiring evidence and their source references.
- Prerequisite and downstream concept links.

This prevents a glossary from becoming a list of definitions and helps each visual page explain why an idea exists, not merely what it is called.

### 18.6 Production sequence versus reader navigation

Keep three orders distinct:
- **Concept dependency order:** the logical prerequisites in the graph.
- **Production order:** the order in which the author and AI create entries, chosen to validate the system and maximise reuse.
- **Reader navigation order:** the flexible learning paths and reference routes through the finished handbook.

They may differ. A pilot may produce a high-value concept early, but its topic must still acknowledge and teach any essential foundation needed by the reader.

### 18.7 Lightweight graph operations

For each proposed concept or edge change, produce a small change note:
- IDs and names affected.
- Old and proposed relationships.
- Reason and evidence.
- Downstream topics potentially affected.
- Cycle-check result.
- Human decision: accept, reject or defer.

Do not regenerate the whole architecture for a local change. Make the smallest correct edit and preserve the graph's history in the repository commit.


---

## 19. Editorial page allocation and table-of-contents rules

This adds a page/navigation layer above the canonical concept graph. It does not change the nine domains, concept IDs, prerequisite edges, aliases or semantic relationships.

### 19.1 Keep three layers distinct
- Domain: a navigation home within the nine-domain structure.
- Canonical concept: a stable knowledge identity represented by one concept node and one primary home.
- Page / concept part: the editorial treatment. One concept has one page by default; complex concepts may have Part I, Part II or more.

A concept can span several pages without becoming several concepts. Two concepts remain distinct even when an earlier draft bundled them into one spread.

### 19.2 Contents model
Use Domain → canonical concept → page/part. Keep the nine-domain structure unchanged. List each canonical concept once under its primary domain. Where needed, show Part I / Part II beneath that concept. Use cross-references rather than duplicate entries. The contents is a reader-navigation view, not a new graph.

### 19.3 Page allocation
- Every page has one primary canonical concept ID.
- Prerequisites and related concepts may appear as supporting context.
- All parts of a multi-page concept retain the same canonical ID; page IDs are unique.
- Changing page count, sequence or visual treatment does not itself justify changing the prerequisite graph.
- Change graph nodes or edges only when research reveals a genuine conceptual distinction or dependency; validate separately.

### 19.4 Pilot interpretation
The Data vs Information pilot contains two canonical concepts, FND-04 Data and FND-05 Information. It will test one page for each. The concepts remain connected: Data is a foundation for Information, and FND-09 Context and Meaning remains an essential foundation for Information. No new concept node or prerequisite edge is introduced by this redesign.


## Simple completeness and no-gap audit

Before the full contents is frozen, review every concept in prerequisite order and record:

| Check | Required answer |
|---|---|
| Canonical home | Where is this concept taught? |
| Essential prerequisites | What must the reader already understand? |
| Prerequisite homes | Where is each prerequisite taught earlier? |
| Local foundation | If a prerequisite is not a separate earlier concept, where is it clearly explained before use? |
| Duplication | Is the same concept already taught elsewhere? |
| Next connections | Which later concepts build on this one? |

A concept is **not ready for the final table of contents** while an essential prerequisite has no teaching home. If a dependency is missing, add or reposition the prerequisite concept, or revise the dependency with an explicit reason. Do not hide gaps by adding unexplained jargon to a page.

The table of contents is derived from the validated learning sequence: **Domain → Concept → optional Part I / Part II**. Keep the concept listed once even when it has multiple pages.


### 19.5 Visual contents and image links

The reader-facing contents follows the validated concept order. Each concept entry links directly to its accepted page image in the repository. Keep the image path beside the concept entry so the contents itself opens the visual note.

**Asset location:** `assets/pages/`

**Filename rule:** `{CONCEPT-ID}-{concept-slug}-v{NN}.png`  
Example: `assets/pages/FND-04-data-v01.png`

For a concept that genuinely needs multiple pages, retain the same concept ID and use a part suffix, for example `FND-XX-concept-part-01-v01.png`. Use a new version number for a materially revised candidate; never overwrite an accepted image. The topic file records which version is accepted.

**Contents entry format:** link the concept title directly to the image using a repository-relative link, for example `[Data](../assets/pages/FND-04-data-v01.png)`. The image should open directly, not through a separate asset catalogue.

When a candidate is not yet accepted, label it as a candidate in the topic file and do not present it as a finished book page in the reader-facing contents. Add the direct image link when the image file has actually been committed.

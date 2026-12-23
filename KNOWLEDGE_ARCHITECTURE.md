# Knowledge Architecture
## The Visual Handbook of Data & AI

**Version:** 0.2  
**Status:** Pilot knowledge graph — initial architecture  
**Project:** The Visual Handbook of Data & AI  
**Brand:** From Data To Decisions  
**Author:** Ankit Rathi

---

# 1. Purpose

This document defines the knowledge architecture of *The Visual Handbook of Data & AI*.

It establishes:

- The conceptual domains covered by the handbook.
- The foundational concepts that support advanced topics.
- The relationships and dependencies between concepts.
- The terminology, acronyms and buzzwords associated with concepts.
- The learning pathways through the knowledge universe.
- The structure for researching and writing individual concepts.

The objective is to build a connected knowledge system rather than a collection of isolated definitions.

A reader should be able to open any page and understand a concept, but should also be able to follow a coherent learning journey from foundational ideas to advanced applications.

## The central principle

**Teach the concept. Explain the mechanism. Connect the terminology. Demonstrate the application.**

The book should remain useful even when today's technologies, products and buzzwords become outdated.

---

# 2. Governing Principles

Every concept and entry must follow these principles.

## 2.1 Conceptual progression

Concepts must build upon one another.

An advanced concept should connect to the foundational ideas that make it understandable.

For example:

Reality → Observation → Data → Information → Representation → Embedding → Similarity Search → RAG

The reader should understand why each idea exists before encountering the next one.

## 2.2 Concept-first teaching

Explain the underlying problem and idea before introducing its technical terminology.

For example, before explaining embeddings:

1. Computers need numerical representations to work with different kinds of information.
2. A vector is an ordered collection of numbers.
3. A model can learn to represent items as vectors.
4. These learned representations are called embeddings.
5. Embeddings can support similarity search, recommendations and retrieval-augmented generation.

The terminology should become meaningful because the reader understands the concept.

## 2.3 Timeless knowledge

Prioritise enduring principles over transient tools and products.

Distinguish between:

- Foundational concepts.
- Established technical mechanisms.
- Evolving technologies and architectures.
- Emerging terminology.
- Marketing language and industry buzzwords.

A technology may become obsolete while the underlying concept remains relevant.

## 2.4 Modern industry relevance

The book must help readers understand the language used in contemporary Data and AI discussions.

Connect foundational concepts to:

- Industry terminology.
- Technical acronyms.
- Popular frameworks.
- Architecture patterns.
- Emerging technologies.
- Commonly used buzzwords.

## 2.5 Connected understanding

Every concept should identify its:

- Prerequisites.
- Related concepts.
- Building blocks.
- Applications.
- Contrasting concepts.
- Associated terminology.

## 2.6 Progressive depth

Explanations should be accessible to beginners while providing enough technical depth for practitioners.

## 2.7 Visual explanation

Visuals must explain mechanisms, relationships, processes or comparisons. They should not merely decorate the page.

## 2.8 Intellectual honesty

Explain assumptions, limitations, trade-offs and uncertainty.

A popular term is not necessarily a precise scientific concept. A technology is not automatically a solution simply because it is widely adopted.

---

# 3. The Handbook's Knowledge Universe

The handbook is organised into nine thematic domains.

These domains provide navigational structure, not isolated silos. Concepts can connect across multiple domains.

| ID | Domain | Indicative entries | Primary focus |
|---|---|---:|---|
| D01 | Foundations of Data | 35 | Reality, data, information, metadata, entities and representation |
| D02 | Computing and Technology | 35 | Computing, algorithms, programming, systems, APIs and networks |
| D03 | Data Engineering | 55 | Databases, SQL, pipelines, processing, storage and cloud |
| D04 | Data Architecture and Management | 45 | Architecture, governance, Data Mesh, quality, lineage and contracts |
| D05 | Analytics and Statistics | 45 | Probability, inference, experimentation, visualisation and forecasting |
| D06 | Machine Learning | 50 | Models, learning, features, neural networks and optimisation |
| D07 | Generative AI | 50 | Language models, Transformers, embeddings, RAG and generation |
| D08 | Agentic AI | 35 | Agents, tools, planning, memory, orchestration and multi-agent systems |
| D09 | Trust and the Future | 30 | Explainability, privacy, fairness, evaluation and governance |
| | **Total** | **380** | Indicative, not a fixed quota |

The final number of entries should emerge from the knowledge inventory and editorial review.

## 3.1 Three knowledge categories

Every concept should also be classified by its expected longevity.

**Evergreen foundations**

Examples: data, information, algorithms, probability, vectors, databases.

These should receive durable explanations and rarely need substantive revision.

**Evolving technologies**

Examples: Spark, Kafka, Data Mesh, Transformers, vector databases, RAG.

Explain the underlying principles separately from current implementations.

**Emerging terminology**

Examples: Agentic AI, autonomous enterprise, AI-powered workflows.

Explain what the term means, whether it has an accepted definition, how it is used and what limitations or ambiguities exist.

---

# 4. Concept Knowledge Graph

## 4.1 What is the graph?

The Concept Knowledge Graph represents the relationships between ideas in Data and AI.

It is the intellectual backbone of the handbook.

It should support two complementary reader journeys.

### Learning Path

A progressive journey from foundational ideas to advanced concepts.

For example:

Data → Information → Representation → Vectors → Embeddings → Similarity Search → RAG

### Reference Path

A reader can search for an unfamiliar term and find its underlying concept.

For example:

RAG → Retrieval-Augmented Generation → Retrieval + Language Models + Context → Embeddings and Similarity Search

The graph must support both directions.

## 4.2 What counts as a concept?

A concept is an independently meaningful idea, mechanism, principle, architecture or technical abstraction that deserves an explanation.

Not every acronym or popular term deserves its own concept node.

For example:

- ETL and ELT represent distinct pipeline patterns and deserve explanations.
- SQL is a language and deserves its own entry.
- A vector and an embedding are related but distinct concepts.
- Attention is a mechanism.
- Transformer is an architecture.
- Agentic AI is an evolving umbrella term; AI agents are the more concrete systems to explain.

## 4.3 Relationship types

Use the following relationship types.

| Relationship | Meaning | Example |
|---|---|---|
| Prerequisite | One concept helps establish another | Vector → Embedding |
| Builds upon | A concept extends a foundational idea | Embedding → Similarity Search |
| Part of | One concept is a component of another | Attention → Transformer |
| Contrasts with | Concepts must be distinguished | ETL ↔ ELT |
| Implements | A technology implements a concept | SQL engine → Query processing |
| Applies to | A concept is used in an application | Embedding → Recommendations |
| Enables | One concept makes another possible or practical | Retrieval → RAG |
| Related to | Meaningful association without strict dependency | Data Quality ↔ Data Governance |

**Important:** Prerequisite relationships must be distinguished from general associations. A concept may be related to another without requiring it as prior knowledge.

---

# 5. Concept Knowledge Graph — Pilot v0.1

The initial graph covers the 12 proposed pilot entries and the supporting concepts required to explain them.

Node identifiers are stable working identifiers. They should be retained when updating concept names or descriptions.

## 5.1 Foundational concepts

| ID | Concept | Primary domain | Description |
|---|---|---|---|
| FND-01 | Reality and Events | Foundations | Events, entities and states in the world that can be observed. |
| FND-02 | Observation and Measurement | Foundations | Noticing, recording or assigning values to aspects of reality. |
| FND-03 | Entity | Foundations | A distinguishable thing about which information can be represented. |
| FND-04 | Data | Foundations | Recorded representations of observations, entities or events. |
| FND-05 | Information | Foundations | Data interpreted in context to convey meaning relevant to a purpose. |
| FND-06 | Metadata | Foundations | Data describing other data, including its structure, meaning, origin and ownership. |
| FND-07 | Representation and Encoding | Computing | Ways information is expressed for storage, transmission and processing. |
| FND-08 | Schema | Foundations | A declared structure and set of rules for organising and interpreting data. |
| CMP-01 | Algorithm | Computing | A defined procedure for solving a problem or performing a computation. |
| CMP-02 | Query | Computing | A request to retrieve, filter, combine or otherwise ask questions of data. |
| DE-01 | Database | Data Engineering | An organised system for storing and managing data. |
| DE-02 | Data Transformation | Data Engineering | Changing data structure, format, granularity or values for a purpose. |
| DE-03 | Data Store and Analytical Warehouse | Data Engineering | Environments in which data is retained and made available for use. |
| DE-04 | Data Pipeline | Data Engineering | A repeatable flow that moves and/or transforms data between systems. |
| DA-01 | Data Domain | Architecture | An area of business or operational responsibility grouping related concepts and data. |
| DA-02 | Domain Ownership | Architecture | Responsibility for the meaning, quality, lifecycle and use of domain data. |
| DA-03 | Data Product | Architecture | A managed data asset with defined consumers, interfaces, quality expectations and ownership. |
| DA-04 | Self-Service Data Platform | Architecture | Shared capabilities enabling teams to build and use data products. |
| DA-05 | Federated Computational Governance | Architecture | Shared policies and standards combined with distributed responsibility and automation. |
| DQ-02 | Data Quality Dimensions | Architecture | Lenses for assessing quality, such as accuracy, completeness, validity, consistency, uniqueness and timeliness. |
| DQ-03 | Data Validation | Data Engineering | Checks comparing data against defined rules or expectations. |
| STAT-01 | Statistical Relationship | Analytics | A pattern of association or dependence observed between variables. |
| ML-01 | Model | Machine Learning | A simplified representation or learned function used to describe, explain, predict or generate outcomes. |
| ML-02 | Model Training | Machine Learning | Adjusting model parameters using data or experience according to an objective. |
| ML-03 | Generalisation | Machine Learning | A model's ability to perform usefully on relevant data beyond its training examples. |
| ML-05 | Vector | Machine Learning | An ordered collection of numbers representing a point or direction in a mathematical space. |
| GEN-01 | Neural Network | Machine Learning | A model architecture made of connected computational units with learned parameters. |
| GEN-04 | Language Model | Generative AI | A model that learns patterns in language and assigns probabilities to or generates sequences of tokens. |
| GEN-05 | Information Retrieval | Generative AI | Finding and ranking information relevant to an information need. |
| GEN-06 | Similarity Search | Generative AI | Finding items whose representations are close under a chosen similarity or distance measure. |
| AG-02 | Tool Use | Agentic AI | Invoking external functions, services or interfaces to perform actions or obtain information. |
| AG-03 | Planning | Agentic AI | Selecting and ordering actions to move from a current state towards a goal. |
| AG-04 | Feedback Loop | Agentic AI | Using observed outcomes to influence subsequent actions or adjustments. |

## 5.2 Pilot concept nodes

| ID | Concept | Primary domain | Description |
|---|---|---|---|
| FND-06 | Metadata | Foundations | Data that describes other data. |
| DE-05 | SQL | Data Engineering | A declarative language used to define, query and manipulate data in relational systems. |
| DE-06 | ETL | Data Engineering | Extract, Transform, Load: transform data before loading it into the target store. |
| DE-07 | ELT | Data Engineering | Extract, Load, Transform: load data into the target environment before transforming it there. |
| DA-06 | Data Mesh | Architecture | A sociotechnical approach based on domain ownership, data as a product, self-service platform and federated computational governance. |
| DQ-01 | Data Quality | Architecture | The fitness of data for a defined use, assessed against explicit expectations. |
| STAT-02 | Correlation | Analytics | A statistical measure of the direction and strength of association under a specified definition. |
| STAT-03 | Causation | Analytics | A cause-and-effect relationship in which changes to one factor produce changes in another under stated conditions. |
| ML-04 | Overfitting | Machine Learning | When a model fits idiosyncrasies or noise in training data and performs less well on new data. |
| ML-06 | Embedding | Machine Learning | A learned numerical representation mapping an item into a vector space. |
| GEN-02 | Attention | Generative AI | A mechanism computing context-dependent weights so a model can prioritise parts of an input. |
| GEN-03 | Transformer | Generative AI | A neural-network architecture built around attention and related components. |
| GEN-07 | Retrieval-Augmented Generation (RAG) | Generative AI | A system pattern retrieving relevant external information and supplying it to a generative model. |
| AG-01 | AI Agent | Agentic AI | A system using a model or policy to pursue a goal by selecting actions, often using tools and environmental feedback. |

**Note:** Data vs Information is one pilot entry covering two foundational concepts. Transformer and Attention is another combined entry covering two distinct nodes.

---

# 6. Pilot Entry Mapping

| Pilot entry | Canonical concept nodes | Teaching spine |
|---|---|---|
| Data vs Information | FND-04, FND-05 | Observation → Data → Interpretation in context |
| Metadata | FND-06 | Data → Description of data → Metadata |
| SQL | DE-05 | Query → Database → Schema → SQL |
| ETL vs ELT | DE-06, DE-07 | Transformation → Pipeline → Placement of transformation |
| Data Mesh | DA-06 | Domain → Ownership → Data Product → Platform → Governance |
| Data Quality | DQ-01 | Fitness for use → Dimensions → Validation |
| Correlation vs Causation | STAT-02, STAT-03 | Statistical association → Causal reasoning |
| Overfitting | ML-04 | Model → Training → Generalisation → Overfitting |
| Embeddings | ML-06 | Representation → Vector → Learned embedding |
| Transformer and Attention | GEN-02, GEN-03 | Neural Networks → Attention → Transformer |
| RAG | GEN-07 | Language Model + Retrieval + Context → RAG |
| AI Agent | AG-01 | Model + Tools + Planning + Feedback → Agent |

---

# 7. Prerequisite Relationships

An arrow A → B means that A is useful or necessary foundational knowledge before B.

It does not imply that B is impossible to understand without every prerequisite in every context.

| Prerequisite | Concept |
|---|---|
| FND-01 | FND-02 |
| FND-01 | FND-03 |
| FND-02 | FND-04 |
| FND-03 | FND-04 |
| FND-07 | FND-04 |
| FND-04 | FND-05 |
| FND-04 | FND-06 |
| FND-07 | FND-08 |
| FND-04 | FND-08 |
| FND-04 | DE-01 |
| FND-08 | DE-01 |
| CMP-02 | DE-05 |
| DE-01 | DE-05 |
| FND-08 | DE-05 |
| FND-04 | DE-02 |
| CMP-01 | DE-02 |
| DE-02 | DE-04 |
| DE-03 | DE-04 |
| DE-02 | DE-06 |
| DE-04 | DE-06 |
| DE-02 | DE-07 |
| DE-04 | DE-07 |
| DA-01 | DA-02 |
| DA-01 | DA-03 |
| DA-02 | DA-03 |
| FND-04 | DA-03 |
| FND-06 | DA-03 |
| DQ-01 | DA-03 |
| DE-03 | DA-04 |
| DE-04 | DA-04 |
| DA-01 | DA-05 |
| DA-02 | DA-05 |
| DA-01 | DA-06 |
| DA-02 | DA-06 |
| DA-03 | DA-06 |
| DA-04 | DA-06 |
| DA-05 | DA-06 |
| FND-04 | DQ-01 |
| DQ-01 | DQ-02 |
| DQ-01 | DQ-03 |
| DQ-02 | DQ-03 |
| FND-08 | DQ-03 |
| FND-02 | STAT-01 |
| FND-04 | STAT-01 |
| STAT-01 | STAT-02 |
| STAT-01 | STAT-03 |
| FND-04 | ML-01 |
| CMP-01 | ML-01 |
| ML-01 | ML-02 |
| FND-04 | ML-02 |
| ML-02 | ML-03 |
| ML-01 | ML-03 |
| ML-02 | ML-04 |
| ML-03 | ML-04 |
| FND-07 | ML-05 |
| ML-05 | ML-06 |
| ML-01 | ML-06 |
| ML-01 | GEN-01 |
| CMP-01 | GEN-01 |
| GEN-01 | GEN-02 |
| GEN-01 | GEN-03 |
| GEN-02 | GEN-03 |
| ML-01 | GEN-04 |
| FND-04 | GEN-04 |
| FND-04 | GEN-05 |
| CMP-02 | GEN-05 |
| ML-05 | GEN-06 |
| GEN-04 | GEN-07 |
| GEN-05 | GEN-07 |
| ML-06 | GEN-07 |
| GEN-06 | GEN-07 |
| CMP-01 | AG-02 |
| CMP-01 | AG-03 |
| ML-01 | AG-03 |
| FND-02 | AG-04 |
| ML-01 | AG-01 |
| AG-02 | AG-01 |
| AG-03 | AG-01 |
| AG-04 | AG-01 |

The graph should be refined as the manuscript reveals missing or unnecessary dependencies.

---

# 8. Important Semantic Relationships

These relationships enrich understanding but do not necessarily define learning prerequisites.

| Relationship | From | To | Explanation |
|---|---|---|---|
| Contrasts with | ETL | ELT | The sequence and location of transformation differ. |
| Contrasts with | Correlation | Causation | Association and causal effect are different claims. |
| Part of | Attention | Transformer | Attention is central to Transformer architectures, but a Transformer contains more than attention. |
| Commonly implemented by | Transformer | Language Model | Many modern language models use Transformer architectures; the terms are not synonymous. |
| Applied in | Embedding | Similarity Search | Embeddings can provide vectors for similarity calculations. |
| Enables | Embedding | RAG | Embeddings often support semantic retrieval in RAG systems. |
| Uses | RAG | Language Model | Retrieved information is supplied as context to a generative model. |
| Uses | AI Agent | Tool Use | Tool invocation is common but not mandatory for every definition of an agent. |
| Uses | AI Agent | Planning | Planning may be explicit or implicit. |
| Uses | AI Agent | Feedback Loop | Observations can inform subsequent actions. |

---

# 9. Terminology and Alias Map

Terminology should lead readers to canonical concepts rather than remain isolated in a glossary.

| Term | Canonical destination | Editorial note |
|---|---|---|
| ETL | DE-06 | Extract, Transform, Load |
| ELT | DE-07 | Extract, Load, Transform |
| SQL | DE-05 | SQL is a language, not a database. |
| Data Mesh | DA-06 | Sociotechnical architecture, not a product or storage technology. |
| Data Product | DA-03 | Core Data Mesh concept, but relevant beyond Data Mesh. |
| Data Quality Dimensions | DQ-02 | Examples include accuracy, completeness and timeliness. |
| Correlation Coefficient | STAT-02 | A measure of a specified form of association. |
| Overtraining | ML-04 | Avoid using as a loose synonym for overfitting. |
| Vector Embedding | ML-06 | Explain vector and learned representation first. |
| Attention Mechanism | GEN-02 | Mechanism, not a synonym for Transformer. |
| Transformer Model | GEN-03 | Architecture, not synonymous with LLM. |
| LLM | GEN-04 | Large Language Model; explain size and usage ambiguities. |
| Retrieval-Augmented Generation | GEN-07 | Expand acronym at first use. |
| Agentic AI | AG-01 and related agent concepts | Evolving umbrella phrase; distinguish actual agent capabilities from marketing claims. |
| MCP | Future protocol/interface node | A protocol topic; do not equate MCP with an AI agent or tool use itself. |
| Function Calling | AG-02 | A model/system interface pattern for invoking tools; distinguish model output from actual tool execution. |

---

# 10. Suggested Learning Path

The following is a reader-friendly progression through the pilot graph.

1. Reality, events and observation.
2. Entities and measurement.
3. Data and information.
4. Representation and encoding.
5. Metadata and schemas.
6. Databases and queries.
7. SQL.
8. Data transformation and pipelines.
9. ETL and ELT.
10. Data quality and its dimensions.
11. Domains and ownership.
12. Data products and platforms.
13. Federated governance and Data Mesh.
14. Statistical relationships.
15. Correlation and causation.
16. Models and training.
17. Generalisation and overfitting.
18. Vectors and embeddings.
19. Neural networks.
20. Attention and Transformers.
21. Language models and information retrieval.
22. Similarity search and RAG.
23. Algorithms, tools and planning.
24. Feedback loops and AI agents.

This sequence may differ from the final printed order.

The final handbook should preserve non-linear navigation while offering recommended learning pathways.

---

# 11. Concept Entry Blueprint

Every concept should follow a consistent intellectual structure, but the layout and depth should vary with complexity.

## Standard entry components

1. **Concept name** — name and acronym expansion.
2. **One-line meaning** — concise definition.
3. **Why does it exist?** — the problem it solves.
4. **Conceptual foundation** — prerequisites and intuition.
5. **Visual explanation** — diagram, comparison or illustration.
6. **How it works** — underlying mechanism.
7. **Real-world example** — practical application.
8. **Associated terminology** — acronyms, jargon and industry language.
9. **Related concepts** — cross-references and connections.
10. **Don't confuse it with** — commonly misunderstood concepts.
11. **Limitations and trade-offs** — assumptions and boundaries.
12. **Remember it this way** — concise mental model.

Not every entry needs every component.

## Entry depth

| Entry type | Typical length | Purpose |
|---|---:|---|
| Quick Decode | 1 page | Explain a simple term or idea quickly. |
| Concept Spread | 2 pages | Explain a standard concept with a visual and example. |
| Deep Dive | 4 pages | Explain complex mechanisms, architecture or mathematics. |
| Concept Cluster | 4–8 pages | Explain a group of tightly connected concepts. |

The complexity of the idea, not its popularity, determines its depth.

---

# 12. Buzzword and Terminology Policy

Every emerging or popular term must be examined using five questions.

1. Is this a genuinely new technical concept?
2. Is it an existing concept with a new name?
3. Is it marketing language or a precise technical term?
4. Does it have multiple interpretations?
5. Is it sufficiently established to deserve inclusion?

Examples:

**Data Mesh**

Explain the principles, organisational implications, implementation realities and limitations.

**Data Fabric**

Explain the architectural idea and its overlap with Data Mesh. Avoid treating them as interchangeable.

**Agentic AI**

Distinguish actual capabilities involving goals, tools, planning and feedback from ordinary prompt-response systems.

**AI-powered**

Challenge vague claims. Explain what the AI component actually does.

**Self-healing systems**

Explain automated detection and remediation, including boundaries and failure cases.

**Autonomous enterprise**

Treat as an aspiration or vision, not an established universal technical capability.

Never present a popular term as a scientific definition when no accepted definition exists.

---

# 13. Research and Source Register

Every concept must be supported by reliable research before manuscript approval.

For each concept, record:

| Field | Purpose |
|---|---|
| Concept ID | Stable reference |
| Concept name | Canonical name |
| Definition source | Source supporting the definition |
| Foundational source | Original paper, textbook or standard |
| Current source | Current technical documentation where relevant |
| Publication date | Source publication date |
| Last checked | Research review date |
| Confidence | Established, evolving or disputed |
| Review requirement | Periodic review or no regular review |

## Source hierarchy

1. Original research papers and foundational textbooks.
2. Standards and official specifications.
3. Official vendor and framework documentation.
4. Reputable educational publications.
5. Industry articles and community discussions for emerging terminology, independently verified.

For evolving technologies, distinguish the enduring concept from current implementation.

---

# 14. Graph Validation Rules

A graph is not validated simply because it contains many connected nodes.

It must pass four tests.

## 14.1 Structural validation

- No missing prerequisite references.
- No duplicate canonical concept IDs.
- No circular prerequisite dependencies.
- Clear separation between prerequisites and semantic relationships.
- Every pilot entry maps to canonical concepts.

## 14.2 Conceptual validation

- Every advanced concept has sufficient foundations.
- Each concept has a distinct meaning.
- Similar concepts are clearly distinguished.
- No unnecessary duplication.

## 14.3 Terminology validation

- Important acronyms resolve to canonical concepts.
- Buzzwords are contextualised.
- Aliases do not create false conceptual distinctions.
- Ambiguous terms are explicitly qualified.

## 14.4 Pedagogical validation

- A beginner can follow the learning path.
- A practitioner can enter through the reference path.
- Every concept can be understood independently with appropriate context.
- Cross-references provide meaningful next steps.

---

# 15. Initial Validation Findings

The pilot graph covers all 12 proposed pilot topics.

The following editorial distinctions must be protected during research and writing.

1. **Data vs Information:** Data is not necessarily meaningless; information depends on context and interpretation.
2. **Metadata vs Schema:** Schema is one structural description of data. Metadata also includes ownership, lineage, definitions, sensitivity and freshness.
3. **SQL:** SQL is a language, not a database. Relational theory, database engines and SQL syntax are distinct.
4. **ETL vs ELT:** Real systems can mix both patterns. Neither is universally superior.
5. **Data Mesh:** Explain its commonly stated four principles and organisational implications. It is not simply a tool or database.
6. **Data Quality:** Quality is fitness for a defined use, not an absolute score.
7. **Correlation vs Causation:** Correlation can provide evidence, but causal inference requires assumptions and appropriate research design.
8. **Overfitting:** Distinguish it from underfitting, data leakage and distribution shift.
9. **Embeddings:** Geometric closeness does not automatically imply human-understood semantic equivalence.
10. **Attention and Transformer:** Attention is a mechanism; Transformer is an architecture.
11. **RAG:** Retrieval does not guarantee factual correctness or completeness.
12. **AI Agents:** Agent capabilities vary. Autonomy is a spectrum constrained by system design, permissions and oversight.

These are editorial guardrails, not substitutes for source verification.

---

# 16. Open Architecture Decisions

The following issues should be resolved while researching the pilot.

## Data Engineering

- Should database, data warehouse, data lake and lakehouse become separate nodes?
- Should data orchestration be a separate concept from data pipelines?
- Which foundational concepts are needed to explain data contracts, lineage and observability?

## Data Architecture

- Should interoperability, domain boundaries and data product interfaces become separate concepts?
- How should Data Mesh and Data Fabric be compared without oversimplifying either?

## Analytics and Statistics

- Should observation and measurement be separate concepts?
- Which concepts are required to explain confounding, experimental design and causal inference?

## Machine Learning

Add supporting concepts where needed:

- Training, validation and test sets.
- Loss functions and optimisation.
- Regularisation.
- Bias-variance trade-off.
- Data leakage.
- Distribution shift.

## Generative AI

Add supporting concepts where needed:

- Tokens.
- Probability.
- Sequence modelling.
- Next-token prediction.
- Context windows.
- Positional information.

## Agentic AI

Add supporting concepts where needed:

- Tool execution.
- State and memory.
- Orchestration.
- Permissions.
- Evaluation.
- Human oversight.
- Protocols and interoperability, including MCP.

These concepts should be added when they have a clear teaching purpose, not merely to increase the graph size.

---

# 17. Next Phase: Research and Write the Pilot Concepts

The knowledge graph now provides the initial architecture for the pilot.

The next phase should produce 12 researched concept entries.

For each entry:

1. Confirm the concept definition.
2. Identify the real-world problem it addresses.
3. Explain its foundational ideas.
4. Describe its mechanism accurately.
5. Connect it to related concepts.
6. Identify associated jargon and acronyms.
7. Provide a relatable example.
8. Explain limitations and trade-offs.
9. Plan the visual explanation.
10. Review the entry against the editorial QA scorecard.

## Recommended writing sequence

Write concepts in dependency order rather than simply following the final book order.

**Phase A — Foundations**

1. Data vs Information
2. Metadata

**Phase B — Data Engineering**

3. SQL
4. ETL vs ELT

**Phase C — Architecture and Quality**

5. Data Quality
6. Data Mesh

**Phase D — Analytics and Machine Learning**

7. Correlation vs Causation
8. Overfitting
9. Embeddings

**Phase E — Generative and Agentic AI**

10. Transformer and Attention
11. RAG
12. AI Agent

This order gives the writing process a logical progression while allowing the final handbook to retain non-linear navigation.

---

# 18. Definition of Done

The Concept Knowledge Graph is ready to support pilot writing when:

- Every pilot topic maps to a canonical concept.
- Prerequisite relationships are reviewed.
- Important supporting concepts are identified.
- Terminology maps to the correct concepts.
- Major conceptual overlaps are resolved.
- Open questions are recorded rather than silently assumed.
- The graph supports both learning and reference journeys.

The graph is a living document. Changes should be made when research reveals better conceptual boundaries, missing foundations or more accurate relationships.

**The goal is not to create the largest glossary of Data and AI. It is to create the clearest connected explanation of the ideas that make Data and AI understandable.**

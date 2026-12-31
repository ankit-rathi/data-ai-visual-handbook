# The Book Map

**The Visual Handbook of Data & AI**  
*From Data To Decisions*

## The idea

Teach Data and AI from first principles, in a natural learning order.

**One worthwhile concept = one complete hand-drawn sketch note = one page.**

A page explains the idea, why it matters, how it works, one useful example, and its important limits or connections. Do not repeat a lesson elsewhere. Mention earlier ideas when needed; do not teach them again.

## Permanent concept identifiers

Every concept has one permanent, book-wide identifier: `DNAI-NNN`, a three-digit administrative key assigned once (for example, `DNAI-001`, `DNAI-009`, `DNAI-112`). The identifier does not encode reading order, Part membership, publication position or page number. It remains attached to the same concept if the concept moves, the learning sequence changes or the book is divided into volumes. New concepts receive an unused identifier; existing identifiers are never renumbered to match a revised sequence. The canonical learning order is maintained separately in this document. Part membership and reading position are repository metadata, not components of the concept ID. `FND` is not a book-wide prefix.

## The learning journey

The book has nine parts. Read them in order. The four mathematical-foundation concepts sit inside Part 5 as a deliberate bridge from analytics to probability and machine learning. Each Part also has an opening overview and a closing recap; these are learning pages, not additional concepts. Their status is tracked in [the Part-page index](parts/README.md).

### Part 1 — Understanding the world and data
[Part 1 overview](parts/part-01-overview.md) · [Part 1 recap](parts/part-01-recap.md) *(author-approved)*

1. [Reality, events and observations](pages/001_reality-events-and-observations.md)
2. [Observation and measurement](pages/002_observation-and-measurement.md)
3. [Entities, attributes and relationships](pages/003_entities-attributes-and-relationships.md)
4. [Data](pages/004_data.md)
5. [Information](pages/005_information.md)
6. [Context and meaning](pages/006_context-and-meaning.md)
7. [Knowledge](pages/007_knowledge.md)
8. [Data types, values and units](pages/008_data-types-values-and-units.md)
9. [Representation, formats and encoding](pages/009_representation-formats-and-encoding.md)
10. [Structured, semi-structured and unstructured data](pages/010_structured-semi-structured-and-unstructured-data.md)
11. [Metadata](pages/011_metadata.md)
12. [Schemas, semantics and vocabularies](pages/012_schemas-semantics-and-vocabularies.md)

### Part 1 — Sequence logic and transition contract

Part 1 is locked as a four-movement learning journey. The sequence below is the teaching order for the Part 1 Early Reader Edition; it does not change permanent DNAI identifiers or the wider nine-Part architecture.

| Movement | Concepts | Reader's developing mental model |
|---|---|---|
| 1. Understand the world | DNAI-001–003 | The world contains events and things; we observe and measure selected attributes and relationships. |
| 2. Understand records and meaning | DNAI-004–007 | Selected observations can be recorded as data, interpreted as information in context, and connected with evidence and experience into knowledge. |
| 3. Understand values and expression | DNAI-008–009 | Values need types and units; representations, formats and encoding conventions express those values in forms that people and systems can interpret. |
| 4. Understand organisation and shared interpretation | DNAI-010–012 | Data can be organised in different ways, described with metadata, and interpreted more consistently through schemas, semantics and shared vocabularies. |

#### Concept-to-concept transitions

Each transition should be expressed briefly in the preceding concept's closing connection or the following concept's opening. It is a bridge, not a second explanation of either topic.

| From → to | Learning bridge | Boundary to protect |
|---|---|---|
| DNAI-001 Reality, Events and Observations → DNAI-002 Observation and Measurement | Noticing an event gives an observation; measurement applies a method to determine or estimate a value for an attribute. | Do not equate every observation with a measurement or imply that measurement captures all of reality. |
| DNAI-002 Observation and Measurement → DNAI-003 Entities, Attributes and Relationships | Measurements and observations describe attributes of things; to organise those descriptions, identify the things and how they relate. | Measurement methods and units belong to DNAI-002; the model of things, properties and connections belongs to DNAI-003. |
| DNAI-003 Entities, Attributes and Relationships → DNAI-004 Data | Descriptions of entities, attributes and relationships can be recorded so they can be stored, communicated and used. | A conceptual description of the world is not itself a particular data record or technical schema. |
| DNAI-004 Data → DNAI-005 Information | A record contains represented values; interpreting those values to address a question gives them informational significance. | Data is not automatically meaningful, informative, accurate or useful merely because it is recorded. |
| DNAI-005 Information → DNAI-006 Context and Meaning | The same recorded value or message can support different interpretations when the surrounding circumstances or purpose change. | DNAI-005 introduces interpretation for a question; DNAI-006 examines how circumstances shape meaning. Avoid repeating the same definition of information. |
| DNAI-006 Context and Meaning → DNAI-007 Knowledge | Context helps interpretation; knowledge develops when information is connected with evidence, experience and existing understanding. | Do not present knowledge as certainty, or experience and context as substitutes for evidence. |
| DNAI-007 Knowledge → DNAI-008 Data Types, Values and Units | To interpret claims and observations responsibly, readers need to understand what kind of value is represented and, for measurements, which unit applies. | DNAI-008 formalises type/value/unit distinctions; it must not redefine knowledge or imply all data values are measurements. |
| DNAI-008 Data Types, Values and Units → DNAI-009 Representation, Formats and Encoding | A value and its type are not the same as the written or encoded form used to express it. | Keep the value distinct from its representation; do not collapse data types, file formats and character encoding into one idea. |
| DNAI-009 Representation, Formats and Encoding → DNAI-010 Structured, Semi-Structured and Unstructured Data | After considering how content is expressed, consider how that content is organised. | Representation/format/encoding concern expression; structuredness concerns the organisation of content. A format may support particular structures but is not the same concept. |
| DNAI-010 Structured, Semi-Structured and Unstructured Data → DNAI-011 Metadata | Organisation tells us how content is arranged; metadata tells us about a resource or data, such as its origin, description or context. | Metadata is not simply another name for structured fields and is not necessarily stored separately from the data. |
| DNAI-011 Metadata → DNAI-012 Schemas, Semantics and Vocabularies | Descriptions help identify and understand data; schemas set expectations about structure, while semantics and shared vocabularies help establish what terms mean. | Metadata, schema and semantics have related but distinct jobs. Similar field names or valid structure do not prove that two datasets mean the same thing. |

#### Prerequisite policy for Part 1

The numbered order is deliberate, but it is not a claim that every concept has a strict, formal prerequisite on every earlier concept. Use the following distinction when editing explanations:

- **Essential grounding:** a reader must understand the named idea to follow the central explanation. If it has not yet been taught, explain it briefly in place before relying on it.
- **Helpful connection:** an earlier concept can deepen understanding, but the current page must remain understandable without recalling its full lesson. Use a short reminder or cross-reference rather than reteaching it.
- **Later signpost:** a later topic may be named to orient the reader, but its mechanism or specialist vocabulary must not be taught ahead of its place.

| Concept | Essential grounding | Helpful connection / editing instruction |
|---|---|---|
| DNAI-001 | None; this is the entry point. | Use everyday examples; establish that observations are partial views, not reality itself. |
| DNAI-002 | DNAI-001's distinction between reality, events and observations. | Briefly explain attribute if needed; do not assume measurement is always numerical or exact. |
| DNAI-003 | The idea that observations/measurements describe aspects of things (DNAI-001–002). | Reintroduce attribute in plain language; do not require database or object-modelling knowledge. |
| DNAI-004 | The idea that observations/descriptions can be recorded (DNAI-001–003). | Define record/representation locally; do not assume a computer, database or file. |
| DNAI-005 | Data as recorded representation (DNAI-004). | Use a simple question to show why interpretation matters; avoid implying that data alone contains a complete answer. |
| DNAI-006 | Information can be interpreted for a question (DNAI-005). | Use familiar ambiguity and circumstance examples; do not assume specialist linguistics or philosophy. |
| DNAI-007 | Information and context (DNAI-005–006). | Explain evidence and experience in ordinary language; preserve uncertainty and revisability. |
| DNAI-008 | The idea of recorded values and measured attributes (DNAI-002–004). | The reader need not master all prior information/knowledge material to understand type, value and unit. |
| DNAI-009 | Values and units, plus the idea that data is represented (DNAI-004, DNAI-008). | Explain representation, format and encoding with a concrete example; no binary or character-set implementation prerequisite. |
| DNAI-010 | Content can have different representations/forms (DNAI-009). | Give a plain-language account of organisation; do not assume JSON, XML, databases or programming. |
| DNAI-011 | Data/resources and the idea of describing something (DNAI-003–004). | Connect to organisation when useful (DNAI-010); do not require catalogues, lineage tools or governance systems. |
| DNAI-012 | Data can have structure and descriptions (DNAI-010–011). | Reintroduce entity/attribute ideas from DNAI-003 only as needed; explain semantics and vocabulary in ordinary language, without requiring formal data modelling. |

#### Part 1 → Part 2 hand-off

Part 1 ends with a reader who understands that data is a representation of selected aspects of reality; values are expressed in forms; content may be organised; and metadata, schemas and shared meanings help people interpret it. The next natural question is: **how do computers represent, store and process those forms?**

Part 2 answers that question by introducing bits and bytes, hardware, memory, software and the mechanisms that make digital data usable. Do not pull binary, hardware, storage architecture, programming or computer implementation back into Part 1. A short forward reference is sufficient.

**Sequence decision:** retain DNAI-001–012 in the order listed above. No addition, removal, split, merge, renumbering or reordering is justified by the Part 1 audit and transition review. Reopen this lock only when concrete reader evidence or a demonstrated prerequisite gap warrants it, and record an author-approved change.

### Part 2 — Understanding computers and software
[Part 2 overview](parts/part-02-overview.md) · [Part 2 recap](parts/part-02-recap.md) *(author-approved)*

13. [Bits, bytes and binary](pages/013_bits-bytes-and-binary.md)
14. [Computer hardware](pages/014_computer-hardware.md)
15. [Memory and storage](pages/015_memory-and-storage.md)
16. Operating systems and processes
17. Programming languages
18. Algorithms
19. Data structures
20. Software, applications and services
21. Networks, the internet and protocols
22. APIs and interfaces
23. Distributed systems and failure
24. Cloud computing
25. [Containers and serverless computing](pages/025_containers-and-serverless-computing.md)
26. Identity, authentication and authorisation

### Part 3 — Working with data
[Part 3 overview](parts/part-03-overview.md) · [Part 3 recap](parts/part-03-recap.md) *(author-approved)*

27. Files and object storage
28. [Databases and database management systems](pages/028_databases-and-database-management-systems.md)
29. Data modelling
30. Relational data, tables, keys and constraints
31. Non-relational databases
32. SQL and queries
33. Data ingestion
34. Data transformation
35. ETL and ELT
36. Batch processing
37. [Streaming, events and change data capture](pages/037_streaming-events-and-change-data-capture.md)
38. Data pipelines and orchestration
39. Warehouses, data lakes and lakehouses
40. Data formats, partitioning and compression
41. Distributed processing and query engines
42. Testing data systems
43. Deploying and operating data systems

### Part 4 — Organising data
44. [Data architecture](pages/044_data-architecture.md)
45. Data domains and ownership
46. Data products
47. Data Mesh
48. Data Fabric
49. Self-service data platforms
50. Data contracts and interoperability
51. Data catalogues and business glossaries
52. Data lineage and provenance
53. Data quality and validation
54. Data observability
55. Master data and reference data
56. Data lifecycle, retention and archival
57. Data stewardship and governance

### Part 5 — Learning from data
58. Descriptive, diagnostic, predictive and prescriptive analytics
59. Measurement, metrics and KPIs
60. Data visualisation
61. Mathematical thinking, algebra and notation
62. Functions, graphs and change
63. Vectors and matrices
64. Calculus, gradients and optimisation
65. Probability
66. Distributions
67. Sampling
68. Descriptive statistics
69. Estimation and uncertainty
70. Hypothesis testing
71. Correlation, regression and causation
72. Experiments and A/B testing
73. Bias and confounding
74. Forecasting and time series
75. Decision analysis


### Part 6 — Machine learning
76. Artificial intelligence, machine learning and deep learning
77. ML problem framing, labels and features
78. Supervised learning
79. Unsupervised learning
80. Reinforcement learning
81. Training, validation and test data
82. Models, parameters, loss and objectives
83. Model training and optimisation
84. Generalisation
85. Overfitting, underfitting and regularisation
86. Data leakage
87. Distribution shift and model drift
88. Classification and regression
89. Clustering and dimensionality reduction
90. Decision trees and ensemble methods
91. Vectors and embeddings
92. Model evaluation and calibration
93. Model deployment and monitoring

### Part 7 — Generative AI
94. Neural networks and sequence models
95. Tokens and tokenisation
96. Language models and next-token prediction
97. Attention and self-attention
98. Transformers
99. Foundation models, large language models and multimodal models
100. Pre-training
101. Fine-tuning, instruction tuning and alignment
102. Context windows and positional information
103. Prompting
104. Sampling, temperature and decoding
105. Information retrieval and semantic search
106. Vector search
107. Retrieval-Augmented Generation (RAG)
108. Hallucinations and model limitations
109. Generative AI evaluation
110. Inference and cost
111. Deploying and operating generative AI systems

### Part 8 — Agents and AI applications
112. Human-centred AI applications and interaction
113. AI agents and agentic systems
114. The observe–reason–act feedback loop
115. Tool use and function calling
116. Planning and task decomposition
117. State, context and memory
118. Workflows, orchestration and automation
119. Multi-agent systems
120. Model Context Protocol (MCP) and tool connections
121. Permissions, sandboxes and human approval
122. Agent evaluation, reliability and failure recovery

### Part 9 — Trustworthy data and AI
123. Security and threat modelling
124. Privacy, consent and data minimisation
125. AI governance
126. Fairness and bias
127. Transparency, interpretability and explainability
128. Provenance, auditability and reproducibility
129. Robustness, reliability and resilience
130. AI safety, misuse and human oversight
131. AI risk assessment and controls
132. AI regulation and compliance

## Mathematical foundations and cross-page boundaries

The initial architecture relied on readers picking up mathematics implicitly. That is not sufficient for a book intended for complete beginners. Part 5 now includes four explicit foundations before probability and the later machine-learning mathematics:

- **Mathematical thinking, algebra and notation:** symbols, variables, expressions, equations, rearranging simple equations and reading mathematical notation.
- **Functions, graphs and change:** inputs and outputs, functions, coordinates, graphs, rates of change at an intuitive level and interpreting relationships.
- **Vectors and matrices:** numbers arranged as vectors and matrices, dimensions, simple operations and transformations at a conceptual level.
- **Calculus, gradients and optimisation:** change, slope, derivatives as rates of change, gradients as directions of change, and the idea of improving an objective. Keep the treatment intuitive before formal derivations.

The later topics should apply these foundations rather than reteach them. **Vectors and matrices** teaches the mathematical objects; **Vectors and embeddings** (position 91) teaches how learned representations use vectors. The latter must not repeat matrix arithmetic or linear algebra foundations.

### Important topic boundaries

| Related topics | Distinct teaching responsibility |
|---|---|
| Observation and measurement / Data types, values and units | First introduces a measured attribute; later formalises type, value and unit. |
| Data / Representation, formats and encoding | Data is a recorded representation; the later page explains alternative forms and the conventions used to express them. |
| Information / Context and meaning | Information is interpretation for a question; context and meaning deepen why an expression signifies what it does. |
| Structured data / Metadata / Schemas and semantics | Organisation of content / description of a resource / expected structure and shared meaning. |
| Probability and statistics / Bias and confounding | Quantifies uncertainty and variation / explains systematic distortion and alternative explanations. |
| Mathematical optimisation / Decision analysis | Mathematical methods for improving an objective / choosing among actions with consequences, constraints and preferences. |
| Decision trees and ensemble methods / Neural networks and sequence models | Introduces tree-based and ensemble model families / explains neural-network structure and sequence-oriented architectures. |
| Vectors and matrices / Vectors and embeddings | Mathematical foundations / learned representations and their use in similarity and retrieval. |
| Data quality / Data leakage, distribution shift and model drift | General fitness of data for use / specific ML risks across training and deployment. |
| Bias and confounding / Fairness and bias | Statistical bias and causal confounding / societal and model fairness concerns. |
| Data stewardship and governance / AI governance | Ownership, stewardship, policies and decision rights for data / governance across AI systems and their lifecycle. |
| Model evaluation / Generative AI evaluation / Agent evaluation | Predictive model performance and calibration / generative output quality / end-to-end agent behaviour and recovery. |
| AI agents (#113) / Observe–reason–act feedback loop (#114) | The complete agentic system / the recurring control-loop mental model within it. |
| Data lineage and provenance (#52) / Provenance, auditability and reproducibility (#128) | The path and origin of data as it moves through data systems / the evidence needed to trace and reproduce a data or AI result, including relevant data, model, prompt, code, configuration and decision context. Keep operational data-flow lineage distinct from broader evidential traceability across AI and organisational decisions. |
| Deploying and operating data systems (#43) / Deploying and operating generative AI systems (#111) | General production release, service operation, data-system health and recovery / AI-specific model and application serving, prompt/configuration versioning, output-quality signals, feedback and controlled AI-system change. DNAI-111 must not repeat general deployment and operations; explain the additional AI-specific lifecycle responsibilities. |
| Model deployment and monitoring (#93) / Deploying and operating generative AI systems (#111) | Production use and monitoring of predictive ML models / the operational lifecycle of generative AI systems, including generation-specific quality, prompt/configuration changes and inference behaviour. Connect the topics without teaching the same generic deployment lifecycle twice. |
| Human-centred AI applications (#112) / AI agents and agentic systems (#113) | The person's goals, interaction, agency, accessibility, correction and calibrated trust / the system's ability to pursue tasks through reasoning, state and action. DNAI-112 is not an agent architecture lesson; DNAI-113 is not a generic user-experience lesson. |
| Identity, authentication and authorisation (#26) / Permissions, sandboxes and human approval (#121) | General identity claims, verification and access decisions / agent-specific limits on tools, execution environments, capabilities and consequential actions requiring human approval. Do not repeat identity fundamentals in the agent-permission topic; make the move from identity to constrained action explicit. |
| APIs and interfaces (#22) / Data contracts and interoperability (#50) | How software capabilities are exposed and invoked / the expectations and compatibility agreements governing data exchanged between producers and consumers. An API may carry data, but an API interface is not itself a data contract. |
| Data architecture (#44) / Data Mesh (#47) and Data Fabric (#48) | The broad structure and design of data capabilities and flows / particular organisational and technical approaches to connecting, governing and delivering data. Do not present Mesh or Fabric as synonyms for all data architecture or as mutually exclusive universal replacements. |
| Tool use and function calling (#115) / MCP and tool connections (#120) | How an AI application invokes an external capability / how a defined protocol can standardise connections between AI clients and tool providers. Explain MCP as one protocol example and preserve the broader tool-integration concepts; avoid making the whole tool-use lesson protocol-specific. |
| Planning and task decomposition (#116) / Workflows, orchestration and automation (#118) | Deciding how to break a goal into steps / coordinating defined steps, dependencies, triggers and execution. Agent planning may be adaptive; workflow orchestration may be predefined or deterministic. They can work together but are not synonyms. |
| State, context and memory (#117) / Context windows and positional information (#102) | Application/agent state and information retained or retrieved across interactions / the model's bounded input context and how sequence position is represented. Do not equate persistent memory with a model context window. |
| Data pipelines and orchestration (#38) / Agent workflows, orchestration and automation (#118) | Coordinating data-processing tasks and dependencies / coordinating application or agent tasks, tools and decisions. Reuse orchestration as a general idea, but keep data pipeline execution distinct from agent/application workflow behaviour. |

These are scope contracts, not reasons to remove connected topics. Each page should point to related pages without teaching their central lesson again.

### Scope decisions from the architecture audit

- **Cloud computing** introduces the cloud delivery model. **Containers and serverless computing** compare two application deployment and execution abstractions.
- **Identity, authentication and authorisation** explains who or what is accessing a system and what it may do. Encryption is introduced under **Security and threat modelling** in Part 9, not as a second access-management concept.
- **Testing data systems** is distinct from **Deploying and operating data systems**. The latter covers production release, monitoring and operational maintenance.
- **Data quality and validation** concerns fitness for use and checking data against expectations. **Data observability** concerns understanding data-system behaviour through operational signals.
- **Estimation and uncertainty** explains how sample evidence supports estimates and how uncertain those estimates are. **Hypothesis testing** explains how evidence is assessed against a stated claim.
- **Data leakage** concerns invalid information entering model training or evaluation. **Distribution shift and model drift** concern changing data conditions and model behaviour over time.
- **Decision trees and ensemble methods** covers tree-based model families. Neural networks are introduced in Part 7, avoiding a shallow duplicate treatment in Part 6.
- **Model evaluation and calibration** concerns predictive performance and the reliability of model scores. **Model deployment and monitoring** concerns production use and ongoing behaviour.
- **Generative AI evaluation** concerns output and task quality. **Inference and cost** concerns runtime generation, latency and resource trade-offs.
- **AI risk assessment and controls** concerns identifying, evaluating and reducing risk. **AI regulation and compliance** concerns the role of external requirements and organisational compliance.

### Pass 4 — Coverage and completeness audit

The coverage audit tested whether the learning journey gives a beginner a coherent route from representing reality and building data systems through analytics, machine learning, generative AI, applications, agents and trustworthy use. It focused especially on four previously identified checks and on data ethics/responsible use.

| Coverage area | Audit finding | Where it belongs |
|---|---|---|
| Data ethics and responsible use | Important, but not a missing standalone concept. Its practical responsibilities span collection, purpose, quality, ownership, privacy, fairness, accountability and governance. A separate ethics page would risk becoming a disconnected principles list. | Integrate responsible collection, appropriate use, stewardship and downstream consequences into **Data stewardship and governance**; connect them to **Privacy, consent and data minimisation**, **Fairness and bias**, **AI governance** and **AI risk assessment and controls**. |
| Human-computer interaction and usability for AI applications | A genuine gap. APIs, workflows, agents, permissions and oversight explain system mechanisms, but do not adequately teach how people understand, use, correct and rely on AI applications. | Add **Human-centred AI applications and interaction** in Part 8. Cover user goals, interaction patterns, feedback, accessibility, user control, uncertainty communication and appropriate trust. |
| Consumer evaluation of data products | Not a separate gap. The consumer's problem, usefulness, discoverability, usability, trust, quality expectations and adoption are central to what makes a data product valuable. | Make the consumer perspective explicit in **Data products**. Connect product usefulness and fitness for purpose to **Data quality and validation**, **Data contracts and interoperability**, and **Data observability**. |
| Deployment and monitoring lifecycle for ML and generative systems | ML deployment and monitoring are explicitly covered. Generative AI inference and cost are covered, but the production lifecycle of a generative AI system—release, versioning, operational signals, feedback and safe change—is not sufficiently explicit. | Add **Deploying and operating generative AI systems** after **Inference and cost** in Part 7. Keep model/application release and runtime operations distinct from the core mechanics and economics of inference. |

#### Resulting scope changes

Two concepts are added because each has a distinct teaching responsibility that would overload or blur the existing topics:

- **Deploying and operating generative AI systems** — production release and serving; model, prompt and configuration versioning; operational monitoring; latency, availability and cost signals; feedback and incident response; controlled updates and rollback. It should connect to, but not repeat, ML deployment, data-system operations, inference mechanics or agent evaluation.
- **Human-centred AI applications and interaction** — designing the interaction between people and AI applications: user goals, clear system capabilities and limits, useful feedback, correction and recovery, accessibility, user control, uncertainty communication and calibrated trust. It should not become a generic UI-design catalogue or repeat AI safety and governance.

The audit does **not** recommend standalone pages for data ethics or data-product consumer evaluation. Their teaching responsibilities belong inside existing concepts and should be made explicit in those blueprints.

### Pass 5 — Blueprint integration requirements

At the time of the original Pass 5 coverage audit, detailed topic blueprints were available only through DNAI-017. The requirements below were recorded for later blueprint drafting; they are retained as historical integration guidance. The current blueprint inventory and approval status are maintained in the [Book Development Roadmap](BOOK_DEVELOPMENT_ROADMAP.md) and the relevant topic files.

| Future blueprint | Required integration from Pass 4 | Boundary to preserve |
|---|---|---|
| **Data Products** (#46) | Start from the consumer's problem and intended outcome. Address usefulness, fitness for purpose, discoverability, usability, trust, adoption and feedback alongside publisher responsibilities. | Do not turn the topic into generic product management or repeat data quality, contracts and observability in depth. |
| **Data Quality and Validation** (#53) | Explain quality relative to consumer needs and intended use; show how expectations are specified and checked. | Keep operational signals and investigation of changing pipeline behaviour for Data Observability. |
| **Data Observability** (#54) | Show how consumers and operators use freshness, volume, schema and quality signals to detect and investigate issues that affect trust in a data product. | Do not redefine data quality or become a general monitoring-platform catalogue. |
| **Data Stewardship and Governance** (#57) | Integrate responsible collection and use, purpose, ownership, accountability, appropriate access and downstream consequences into everyday data stewardship. | Keep privacy's individual rights and safeguards, and AI governance's AI lifecycle responsibilities, in their own topics. |
| **Privacy, Consent and Data Minimisation** (#124) | Make responsible use operational through purpose limitation, appropriate collection, consent where applicable, minimisation, retention and careful handling. | Do not present privacy as the entirety of data ethics or repeat the full security lesson. |
| **AI Governance** (#125) | Explain organisational accountability across an AI system's lifecycle, including roles, policies, oversight and monitoring of obligations. | Keep concrete risk identification/control design in AI Risk Assessment and Controls; external obligations in AI Regulation and Compliance. |
| **Fairness and Bias** (#126) | Address who may be affected, how harms or unequal outcomes can arise, and why context and evaluation matter. | Distinguish societal/model fairness from statistical bias and confounding in Part 5. |
| **AI Risk Assessment and Controls** (#131) | Include proportionate controls, ownership, residual risk, monitoring and reassessment as systems and context change. | Do not duplicate the full governance framework or regulatory survey. |

The two additional concepts are **DNAI-111 — Deploying and Operating Generative AI Systems** and **DNAI-112 — Human-Centred AI Applications and Interaction**. Their teaching texts and visual briefs have since been author-approved through Pass 6. Part membership for both concepts is recorded in the architecture; Part/series labels are not part of the artwork identity. DNAI-112's named v01 asset is a known wrong-topic image and is not selected; its reader page remains publication-blocked until correct artwork is approved. DNAI-111 has approved teaching text and a visual brief; its existing evaluation candidate is not approved artwork and no published reader page is claimed here.

The resulting architecture contains **132 candidate concepts**. This is a targeted completeness improvement, not a page-count target. It is a planning inventory, not a claim that all 132 blueprints or pages are complete.
## Learning depth and sequence

A concept is complete when the reader can:

1. **Understand** it in their own words.
2. **Connect** it to the world, related concepts or a wider system.
3. **See it work** through a meaningful example, process or relationship.
4. **Recognise why it matters** and what problem it helps address.
5. **Know its limits** and avoid the most important misunderstanding.

These are teaching responsibilities, not a mandatory page layout or a demand for equal space. A foundational concept may need a clear explanation and one example; a comparative concept may need distinctions and relationships; a process or system concept may need components, interactions, behaviour and failure modes. Choose the teaching shape that suits the idea. Do not force every topic into the same depth, word count, diagram count or visual density.

The order is intentional: each part should build on earlier understanding, while each topic should be checked against its prerequisites and neighbouring concepts. Use earlier topics as foundations without reteaching them; prepare the reader for later topics without teaching those lessons prematurely. Part introductions and transitions should explain why the next stage follows, not add new concept pages.

### Hand-offs between parts

| Transition | What the reader carries forward |
|---|---|
| Part 1 → Part 2 | Data represents aspects of reality; computers encode, store and process representations. |
| Part 2 → Part 3 | Computers and software provide mechanisms; data engineering organises them into usable data systems. |
| Part 3 → Part 4 | Building data systems is not enough; organisations need ownership, shared meaning, quality and accountability. |
| Part 4 → Part 5 | Well-managed data enables analysis, but evidence still needs interpretation and sound decisions. |
| Part 5 → Part 6 | Machine learning learns patterns from data and builds on problem framing, statistics and optimisation. |
| Part 6 → Part 7 | Generative AI builds on machine learning and deep learning to generate new content. |
| Part 7 → Part 8 | A model generating an answer differs from an application that uses tools, maintains state and pursues a task. |
| Part 8 → Part 9 | Greater capability and autonomy increase the importance of security, oversight, accountability and risk management. |

These hand-offs belong in concise part introductions or transitions, not in additional concept pages. Trustworthiness is not something added only after a system is built: security, privacy and human oversight should appear as design considerations throughout the book, while Part 9 studies their wider disciplines together.

**Pacing is not topic-count equality.** Parts 3, 5, 6 and 7 are likely to carry the greatest teaching workload. Give engineering, mathematical, statistical and AI concepts the space they need. Parts 8 and 9 should remain focused rather than being expanded merely to match other parts' counts.

## How many pages?

This map contains **132 candidate concepts**. The number is a planning inventory, not a quota or a final printed-page commitment. Topics may merge when they teach one coherent idea, or split when a single page cannot teach the concept accurately and clearly. Decide from the actual blueprints, not to balance topic counts.

The final concept-page count will be known only after the blueprints and coverage review are complete. Front matter, contents and index add to the printed length; estimate total book length after the content scope is stable.

## Keep the book complete, not bloated

- Include concepts that help a reader understand the subject, not every product, acronym or passing trend.
- Explain durable ideas before tools and brands.
- Give a concept its own page when it has a distinct meaning and mental model.
- Keep tightly connected details together when separating them would add no learning value.
- Add or remove topics when research and writing show a real reason.
- Do not create pages just to hit a number.

## Original pilot

The original Data/Information pilot established the visual-note and companion-page approach. It is historical work, not the current production plan. Its assets and decisions remain preserved; book-wide production readiness is governed by [VISUAL_PRODUCTION_PLAN.md](VISUAL_PRODUCTION_PLAN.md).

## Status

This is the **canonical contents list and learning map**. The nine-Part, 132-concept architecture has passed a structural review in the Readiness Programme Pass 1 audit. Individual teaching blueprints, visual notes and reader pages remain subject to their own detailed quality reviews. Continue in this order, one concept at a time; revisit the sequence only when prerequisite, depth or coverage evidence justifies a change. Keep this file as the single contents list.

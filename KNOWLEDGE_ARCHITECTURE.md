# The Book Map

**The Visual Handbook of Data & AI**  
*From Data To Decisions*

## The idea

Teach Data and AI from first principles, in a natural learning order.

**One worthwhile concept = one complete hand-drawn sketch note = one page.**

A page explains the idea, why it matters, how it works, one useful example, and its important limits or connections. Do not repeat a lesson elsewhere. Mention earlier ideas when needed; do not teach them again.

## The learning journey

The book has nine parts. Read them in order. The four mathematical-foundation concepts sit inside Part 5 as a deliberate bridge from analytics to probability and machine learning.

### Part 1 — Understanding the world and data
1. Reality, events and observations
2. Observation and measurement
3. Entities, attributes and relationships
4. Data
5. Information
6. Context and meaning
7. Knowledge
8. Data types, values and units
9. Representation, formats and encoding
10. Structured, semi-structured and unstructured data
11. Metadata
12. Schemas, semantics and vocabularies

### Part 2 — Understanding computers and software
13. Bits, bytes and binary
14. Computer hardware
15. Memory and storage
16. Operating systems and processes
17. Programming languages
18. Algorithms
19. Data structures
20. Software, applications and services
21. Networks, the internet and protocols
22. APIs and interfaces
23. Distributed systems and failure
24. Cloud computing
25. Containers and serverless computing
26. Identity, authentication and authorisation

### Part 3 — Working with data
27. Files and object storage
28. Databases and database management systems
29. Relational data, tables, keys and constraints
30. Non-relational databases
31. Data modelling
32. SQL and queries
33. Data ingestion
34. Data transformation
35. ETL and ELT
36. Batch processing
37. Streaming, events and change data capture
38. Data pipelines and orchestration
39. Warehouses, data lakes and lakehouses
40. Data formats, partitioning and compression
41. Distributed processing and query engines
42. Testing data systems
43. Deploying and operating data systems

### Part 4 — Organising and managing data
44. Data architecture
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
57. Access, stewardship and data governance

### Part 5 — Learning from data and making decisions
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
99. Pre-training
100. Fine-tuning, instruction tuning and alignment
101. Foundation models, large language models and multimodal models
102. Context windows and positional information
103. Prompting
104. Sampling, temperature and decoding
105. Information retrieval and semantic search
106. Vector search
107. Retrieval-Augmented Generation (RAG)
108. Hallucinations and model limitations
109. Generative AI evaluation
110. Inference and cost

### Part 8 — Agents and AI applications
111. AI agents and agentic systems
112. Tool use and function calling
113. Planning and task decomposition
114. State, context and memory
115. The observe–reason–act feedback loop
116. Workflows, orchestration and automation
117. Multi-agent systems
118. Model Context Protocol (MCP) and tool connections
119. Permissions, sandboxes and human approval
120. Agent evaluation, reliability and failure recovery

### Part 9 — Trustworthy data and AI
121. Security and threat modelling
122. Privacy, consent and data minimisation
123. AI governance
124. Fairness and bias
125. Transparency, interpretability and explainability
126. Provenance, auditability and reproducibility
127. Robustness, reliability and resilience
128. AI safety, misuse and human oversight
129. AI risk assessment and controls
130. AI regulation and compliance

## Mathematical foundations and cross-page boundaries

The initial architecture relied on readers picking up mathematics implicitly. That is not sufficient for a book intended for complete beginners. Part 5 now includes four explicit foundations before probability and the later machine-learning mathematics:

- **Mathematical thinking, algebra and notation:** symbols, variables, expressions, equations, rearranging simple equations and reading mathematical notation.
- **Functions, graphs and change:** inputs and outputs, functions, coordinates, graphs, rates of change at an intuitive level and interpreting relationships.
- **Vectors and matrices:** numbers arranged as vectors and matrices, dimensions, simple operations and transformations at a conceptual level.
- **Calculus, gradients and optimisation:** change, slope, derivatives as rates of change, gradients as directions of change, and the idea of improving an objective. Keep the treatment intuitive before formal derivations.

The later topics should apply these foundations rather than reteach them. **Vectors and matrices** teaches the mathematical objects; **Vectors and embeddings** (position 86) teaches how learned representations use vectors. The latter must not repeat matrix arithmetic or linear algebra foundations.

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
| AI agents / Observe–reason–act feedback loop | The complete agentic system / the recurring control-loop mental model within it. |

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

### Remaining coverage checks

As later blueprints are authored, explicitly check for: data ethics and responsible use; human-computer interaction and usability for AI applications; evaluation of data products from the consumer's perspective; and the deployment/monitoring lifecycle for ML and generative systems. Add a separate page only if the existing topics cannot teach the idea adequately without becoming overloaded.
## How many pages?

This revised map contains **130 candidate sketch-note topics**, including four explicit mathematical-foundation pages and the scope splits made in Pass 1. Some may merge if they are genuinely one idea; others may split if a single page cannot teach them properly. After the later learning-depth and coverage passes, some topics may still merge or split. For now, plan for roughly **130–140 concept pages**; this is a working range, not a target.

Add a small introduction, contents and index, and a practical book-length estimate is **125–140 pages**. This is a working estimate, not a fixed target.

## Keep the book complete, not bloated

- Include concepts that help a reader understand the subject, not every product, acronym or passing trend.
- Explain durable ideas before tools and brands.
- Give a concept its own page when it has a distinct meaning and mental model.
- Keep tightly connected details together when separating them would add no learning value.
- Add or remove topics when research and writing show a real reason.
- Do not create pages just to hit a number.

## Current pilot

- Page 1: Data.
- Page 2: Information.
- These two pages test the visual-note approach. They are not the whole of Part 1.
- Each page should be developed and reviewed in text before generating one image.

## Status

This is a **working contents list**, not a claim that every subject has been exhaustively audited. Continue in this order, one concept at a time. Keep this file as the single contents list.

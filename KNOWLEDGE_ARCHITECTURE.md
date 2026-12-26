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
24. Cloud, containers and serverless computing
25. Identity, authentication, authorisation and encryption

### Part 3 — Working with data
26. Files and object storage
27. Databases and database management systems
28. Relational data, tables, keys and constraints
29. Non-relational databases
30. Data modelling
31. SQL and queries
32. Data ingestion
33. Data transformation
34. ETL and ELT
35. Batch processing
36. Streaming, events and change data capture
37. Data pipelines and orchestration
38. Warehouses, data lakes and lakehouses
39. Data formats, partitioning and compression
40. Distributed processing and query engines
41. Testing, deployment and operating data systems

### Part 4 — Organising and managing data
42. Data architecture
43. Data domains and ownership
44. Data products
45. Data Mesh
46. Data Fabric
47. Self-service data platforms
48. Data contracts and interoperability
49. Data catalogues and business glossaries
50. Data lineage and provenance
51. Data quality, validation and observability
52. Master data and reference data
53. Data lifecycle, retention and archival
54. Access, stewardship and data governance

### Part 5 — Learning from data and making decisions
55. Descriptive, diagnostic, predictive and prescriptive analytics
56. Measurement, metrics and KPIs
57. Data visualisation
58. Mathematical thinking, algebra and notation
59. Functions, graphs and change
60. Vectors and matrices
61. Calculus, gradients and optimisation
62. Probability
63. Distributions
64. Sampling
65. Descriptive statistics
66. Statistical inference, estimation and hypothesis testing
67. Correlation, regression and causation
68. Experiments and A/B testing
69. Bias and confounding
70. Forecasting and time series
71. Decision analysis


### Part 6 — Machine learning
72. Artificial intelligence, machine learning and deep learning
73. ML problem framing, labels and features
74. Supervised learning
75. Unsupervised learning
76. Reinforcement learning
77. Training, validation and test data
78. Models, parameters, loss and objectives
79. Model training and optimisation
80. Generalisation
81. Overfitting, underfitting and regularisation
82. Data leakage, distribution shift and model drift
83. Classification and regression
84. Clustering and dimensionality reduction
85. Decision trees, ensembles and neural networks
86. Vectors and embeddings
87. Model evaluation, calibration and deployment

### Part 7 — Generative AI
88. Neural networks and sequence models
89. Tokens and tokenisation
90. Language models and next-token prediction
91. Attention and self-attention
92. Transformers
93. Pre-training
94. Fine-tuning, instruction tuning and alignment
95. Foundation models, large language models and multimodal models
96. Context windows and positional information
97. Prompting
98. Sampling, temperature and decoding
99. Information retrieval and semantic search
100. Vector search
101. Retrieval-Augmented Generation (RAG)
102. Hallucinations and model limitations
103. Generative AI evaluation, inference and cost

### Part 8 — Agents and AI applications
104. AI agents and agentic systems
105. Tool use and function calling
106. Planning and task decomposition
107. State, context and memory
108. The observe–reason–act feedback loop
109. Workflows, orchestration and automation
110. Multi-agent systems
111. Model Context Protocol (MCP) and tool connections
112. Permissions, sandboxes and human approval
113. Agent evaluation, reliability and failure recovery

### Part 9 — Trustworthy data and AI
114. Security and threat modelling
115. Privacy, consent and data minimisation
116. Data and AI governance
117. Fairness and bias
118. Transparency, interpretability and explainability
119. Provenance, auditability and reproducibility
120. Robustness, reliability and resilience
121. AI safety, misuse and human oversight
122. Risk assessment, controls and regulation

## Mathematical foundations and cross-page boundaries

The first architecture pass relied on readers picking up mathematics implicitly. That is not sufficient for a book intended for complete beginners. Part 5 now includes four explicit foundations before probability and the later machine-learning mathematics:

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
| Decision trees, ensembles and neural networks / Neural networks and sequence models | Introduces model families at a survey level / explains neural-network structure and sequence-oriented architectures. |
| Vectors and matrices / Vectors and embeddings | Mathematical foundations / learned representations and their use in similarity and retrieval. |
| Data quality / Data leakage, distribution shift and model drift | General fitness of data for use / specific ML risks across training and deployment. |
| Bias and confounding / Fairness and bias | Statistical bias and causal confounding / societal and model fairness concerns. |
| Data governance / Data and AI governance | Responsibilities for data assets / broader governance across data and AI systems. |
| Model evaluation / Generative AI evaluation / Agent evaluation | Predictive model performance / generative output, inference and cost / end-to-end agent behaviour and recovery. |
| AI agents / Observe–reason–act feedback loop | The complete agentic system / the recurring control-loop mental model within it. |

These are scope contracts, not reasons to remove connected topics. Each page should point to related pages without teaching their central lesson again.

### Remaining coverage checks

As later blueprints are authored, explicitly check for: data ethics and responsible use; human-computer interaction and usability for AI applications; evaluation of data products from the consumer's perspective; and the deployment/monitoring lifecycle for ML and generative systems. Add a separate page only if the existing topics cannot teach the idea adequately without becoming overloaded.
## How many pages?

This revised map contains **122 candidate sketch-note topics**, including four explicit mathematical-foundation pages. Some may merge if they are genuinely one idea; others may split if a single page cannot teach them properly. After a careful coverage and duplication check, plan for roughly **120–130 concept pages**.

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

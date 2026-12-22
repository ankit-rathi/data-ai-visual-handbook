# Knowledge Architecture — The Visual Handbook of Data & AI

This document defines how knowledge is organised, connected, taught and found. It is the structural companion to `PROJECT_BIBLE.md`.

## 1. Architecture in one sentence

Build a connected conceptual map of Data and AI, then make it navigable both as a progressive learning journey and as a searchable reference.

## 2. Intellectual backbone

The book's conceptual backbone is:

**Reality → Representation → Evidence → Intelligence → Decision → Action → Outcome → Learning**

This provides a way to connect seemingly separate topics:

- Reality: the world, events, entities and observations.
- Representation: data, models, schemas and computational representations.
- Evidence: quality, statistics, measurement, provenance and uncertainty.
- Intelligence: analysis, machine learning and generative systems.
- Decision: objectives, constraints, policies, judgement and choice.
- Action: workflows, software, automation and agents.
- Outcome: impact, performance, risk and value.
- Learning: feedback, evaluation, monitoring and improvement.

Not every entry must explicitly use all stages. Use the backbone to reveal meaningful connections.

## 3. Nine knowledge domains

The following counts are planning estimates, not targets. Concepts may be merged, split, moved or excluded after the graph is built.

| # | Domain | Indicative entries | Illustrative coverage |
|---:|---|---:|---|
| 1 | Foundations of Data | 35 | Data, information, metadata, entities, schemas, measurement |
| 2 | Computing and Technology | 35 | Binary, algorithms, programming, APIs, networks, systems |
| 3 | Data Engineering | 55 | Databases, SQL, ETL, pipelines, Spark, Kafka, cloud |
| 4 | Data Architecture and Management | 45 | Data Mesh, governance, quality, lineage, contracts, distributed systems |
| 5 | Analytics and Statistics | 45 | Probability, inference, experimentation, visualisation, forecasting |
| 6 | Machine Learning | 50 | ML methods, features, models, neural networks, optimisation |
| 7 | Generative AI | 50 | LLMs, transformers, tokens, attention, RAG, fine-tuning |
| 8 | Agentic AI | 35 | Agents, tools, planning, memory, MCP, orchestration, multi-agent systems |
| 9 | Trust and the Future | 30 | Explainability, privacy, fairness, evaluation, governance, emerging ideas |
| | **Indicative total** | **380** | |

The domains are navigation containers, not silos. A concept may connect across several domains; assign one primary home and cross-reference the rest.

## 4. Concept Knowledge Graph

Build this before writing the full handbook. The graph is the conceptual source of truth; domain lists and alphabetical indexes are views over it.

### Minimum concept record

Each concept should have:

- **Concept ID:** stable unique identifier.
- **Canonical name:** preferred name used in the book.
- **Aliases:** alternate names, acronyms, spelling variants and common buzzwords.
- **Domain:** primary domain.
- **Foundational concept:** the underlying idea, stated plainly.
- **Plain-English explanation:** concise explanation without depending on jargon.
- **Problem / purpose:** why the concept exists.
- **Prerequisites:** concepts the reader should understand first.
- **Related concepts:** concepts with meaningful relationships.
- **Building blocks:** concepts or mechanisms it depends on.
- **Applications:** where it is used and what it enables.
- **Mechanism:** how it works.
- **Associated terminology:** jargon, acronyms, frameworks, technologies and buzzwords.
- **Examples:** one or more grounded examples.
- **Entry depth:** Quick Decode / Concept Spread / Deep Dive / Concept Cluster.
- **Timelessness:** evergreen / evolving / emerging.
- **Confidence:** established / evolving / disputed.
- **Sources:** foundational and current evidence.
- **Review note:** what may need refreshing and when.

Do not over-engineer the first graph. Capture the fields needed to reason about dependencies, teaching and terminology. Add fields only when a repeated need appears.

### Relationship types

Use explicit relationship labels rather than a generic “related to” wherever possible:

1. **Prerequisite:** understand A before B.
2. **Builds on:** B extends or combines A.
3. **Part of:** A is a component of B.
4. **Enables:** A makes B possible or practical.
5. **Applied in:** B is an application of A.
6. **Alternative to:** A and B can solve a similar problem differently.
7. **Contrasts with:** A and B are commonly confused or meaningfully different.
8. **Implemented by:** a technology or framework implements a concept.
9. **Also called:** aliases and terminology variants.
10. **Evaluated by:** a concept is assessed using a measure or method.

Use relationship labels carefully. A link should teach the reader something.

## 5. Two navigation paths

### A. Learning Path

A progressive sequence that respects prerequisites. For example:

Reality and observation  
→ data and information  
→ representation and metadata  
→ storage and databases  
→ querying and transformation  
→ pipelines and architecture  
→ measurement and statistics  
→ analytics and machine learning  
→ neural networks and language models  
→ retrieval and generation  
→ agents and orchestration  
→ evaluation, governance and trust.

This is illustrative, not a final table of contents. The graph must determine the actual sequence.

### B. Reference Path

A reader may encounter a term such as RAG, embeddings, Data Mesh or MCP in a meeting or article. The index should route them to:

1. The canonical term.
2. A plain-English meaning.
3. The foundational concept.
4. The relevant entry.
5. Prerequisites and related ideas.
6. A deeper explanation if needed.

Acronyms and buzzwords should not become disconnected glossary entries when they represent a deeper concept.

## 6. Concept-first teaching sequence

Default teaching loop:

**Problem → Concept → Mechanism → Application → Terminology → Connections**

Example: embeddings

1. **Problem:** computers need a useful way to represent meaning and relationships numerically.
2. **Concept:** represent an item as a position in a numerical space.
3. **Mechanism:** a model maps items into vectors; relationships can be explored through their positions and similarity measures.
4. **Visual intuition:** points in a space, with a careful explanation that high-dimensional spaces cannot be fully pictured in a simple 2D drawing.
5. **Terminology:** embedding, vector, vector space, dimensions, similarity.
6. **Applications:** semantic search, recommendation, vector databases, retrieval-augmented generation and multimodal systems.
7. **Connections:** representation, machine learning, language models, retrieval and RAG.

The reader should understand the need and the concept before being asked to remember the terminology.

## 7. Timelessness and maturity classification

Classify knowledge so readers know how much confidence and shelf life to attach to it.

| Category | Treatment |
|---|---|
| Evergreen foundations | Explain deeply; preserve as durable knowledge |
| Established mechanisms | Explain principles and common implementations |
| Evolving technologies and frameworks | Explain the underlying concept, current role and implementation variation |
| Emerging terminology and buzzwords | Contextualise, date-check, explain uncertainty and avoid overstating maturity |
| Vendor-specific products | Include selectively when they materially help explain the ecosystem or a widely used implementation |

A foundational idea should not become obsolete merely because a tool changes. Keep implementation details distinct from principles.

## 8. Buzzword review

For each candidate term, ask:

- Is this genuinely new, or a new name for an existing idea?
- Is it a technical concept, a framework, a product category or marketing language?
- Is there a broadly accepted definition?
- Does the term mean different things to different organisations?
- Is it mature and useful enough to include?
- What underlying concept should the reader understand first?
- What claims are established, aspirational or disputed?

Examples:

- Data Mesh: principles, organisational implications and implementation realities.
- Data Fabric: architecture concept, common interpretations and overlap with Data Mesh.
- Agentic AI: distinguish tool use, planning, feedback and autonomy claims from marketing.
- AI-powered: identify what the AI actually does.
- Self-healing systems: explain detection, decision and remediation loops and their limits.
- Autonomous enterprise: describe as an aspiration rather than a universal present-day capability.

## 9. Concept selection and prioritisation

Prioritise concepts using:

- Foundational importance.
- Frequency in real-world Data and AI conversations.
- Explanatory value: does it unlock understanding of other ideas?
- Relevance across roles and domains.
- Beginner confusion or misconception risk.
- Durability and maturity.
- Visual explainability.
- Distinctiveness: does the concept add something not already covered?

Avoid including a term solely because it is trending. Avoid duplicate entries that differ only in wording; use aliases and cross-references where appropriate.

## 10. Research record

For each concept, maintain:

- Definition source.
- Foundational source.
- Current source.
- Publication date.
- Last checked date.
- Confidence: established / evolving / disputed.
- Review requirement.

Prefer original research and foundational textbooks, standards and official specifications, official technical documentation, reputable educational sources, then independently verified industry and community discussion for emerging language.

## 11. Navigation features

The finished handbook should support:

- Colour-coded domain markers.
- Alphabetical index.
- Thematic index.
- Acronym and alias directory.
- Cross-reference links.
- Visual map of the knowledge universe.
- Difficulty or depth indicators.
- Commonly confused term comparisons.
- “Where does this concept belong?” navigation.

## 12. Architecture quality checks

Before a concept is approved:

- Is its canonical name clear?
- Is its foundational idea distinguishable from its associated jargon?
- Are prerequisites explicit?
- Are its relationships meaningful and correctly labelled?
- Does it have a primary domain?
- Does it duplicate another concept?
- Can a reader find it from common aliases?
- Is its maturity and timelessness status honest?
- Is the proposed depth appropriate?
- Are its sources credible and sufficient?

Before the graph is considered coherent:

- Foundational concepts should have few or no unexplained prerequisites.
- Advanced concepts should connect to their foundations.
- Major terms and acronyms should resolve to canonical concepts.
- Cross-domain links should be intentional.
- No important concept should be an isolated island without a reason.
- A beginner learning path should be possible without reading every entry.

# Context Handoff — The Visual Handbook of Data & AI

Use this document to restore the project's context in a new ChatGPT conversation, with a collaborator, or after a long break.

## 1. Project identity

I am Ankit Rathi, authoring this project under my **From Data To Decisions** brand.

The current working title is:

**The Visual Handbook of Data & AI**  
*Concepts, Jargons, Technologies, Frameworks and Buzzwords Explained*

The title and subtitle are provisional. The product direction is a hybrid visual handbook.

## 2. What I am trying to build

I want to create a large-format, full-colour, illustrated hardcover that helps beginners, students, professionals, managers and technology enthusiasts understand Data and AI.

It should combine:

- The accessibility of a visual dictionary.
- The depth of a conceptual textbook.
- The usability of a professional reference handbook.

A reader should be able to open any page and understand a concept, look up a jargon term, or follow connected concepts to build holistic understanding.

## 3. The two most important principles

1. **Concepts must build on one another.** The book should not be a collection of isolated definitions. It must develop a coherent understanding through prerequisites, relationships and applications.
2. **The book must be timeless and concept-first.** Explain enduring ideas, then connect them to current Data and AI terminology, technologies, frameworks and buzzwords. Readers should understand the concept beneath the language.

The default teaching sequence is:

**Problem → Concept → Mechanism → Application → Terminology → Connections**

The book needs two reader journeys:

- A progressive learning path through prerequisites.
- A reference path from a jargon term or acronym to its underlying concept.

## 4. Product and visual direction

- English.
- Large-format portrait hardcover, provisionally 10 × 12 inches.
- Full colour.
- Hand-drawn pastel sketch-note aesthetic.
- Approachable but sophisticated; not childish.
- Concept maps, mind maps, comparisons, technical diagrams, visual vocabulary, process illustrations, charts and mathematical visualisations.
- Original visual identity. Do not copy another publisher's layouts, trade dress or artwork.
- Visuals must teach, not merely decorate.
- Use vector tools for precise technical diagrams and exact labels; generated artwork for suitable creative illustrations.

The product bible contains the detailed palette, typography, diagram grammar, writing rules, QA scorecard and production workflow.

## 5. Knowledge architecture

The proposed nine domains are:

1. Foundations of Data.
2. Computing and Technology.
3. Data Engineering.
4. Data Architecture and Management.
5. Analytics and Statistics.
6. Machine Learning.
7. Generative AI.
8. Agentic AI.
9. Trust and the Future.

Approximately 380 entries and 400 pages are planning estimates only. Do not treat them as quotas.

The conceptual backbone is:

**Reality → Representation → Evidence → Intelligence → Decision → Action → Outcome → Learning**

The next major intellectual task is to build a **Concept Knowledge Graph** before drafting the complete book. Each concept should have a canonical name, aliases, domain, plain-English explanation, problem, prerequisites, related concepts, mechanism, applications, associated terminology, examples, depth, timelessness, confidence and sources.

Use explicit relationship types such as prerequisite, builds on, part of, enables, applied in, alternative to, contrasts with, implemented by, also called and evaluated by.

## 6. Entry formats

- Quick Decode: approximately 1 page.
- Concept Spread: approximately 2 pages.
- Deep Dive: approximately 4 pages.
- Concept Cluster: approximately 4–8 pages.

Variable length is intentional. Do not give every term equal depth.

## 7. Pilot

The current proposal is a 24-page prototype with 12 two-page concept spreads:

1. Data vs Information.
2. Metadata.
3. SQL.
4. ETL vs ELT.
5. Data Mesh.
6. Data Quality.
7. Correlation vs Causation.
8. Overfitting.
9. Embeddings.
10. Transformer and Attention.
11. RAG.
12. AI Agent.

Also test a one-page Quick Decode and a four-page Deep Dive format. Adjust total page count if necessary.

The pilot should validate conceptual structure, writing, visual identity, page formats, cross-references, print legibility and reader comprehension.

## 8. Examples and characters

A fictional Everyday Bank can provide reusable examples:

- Maya — customer.
- Arjun — bank operations.
- Sara — data analyst.
- Ravi — data engineer.
- Alex — AI engineer.

Example transaction: `TXN-1042`, customer `C-208`, ₹25,000 INR, Delhi, 10:35 AM, Completed.

Use other industries when they provide a better example. Do not force banking into every concept. Distinguish unusual activity from confirmed fraud, and prediction from decision and outcome.

## 9. Editorial and research standards

Central principle:

**Make complex ideas feel simple without making the underlying ideas simplistic.**

Use first-principles explanations, simple precise English, active voice, meaningful examples and technically accurate diagrams. Explain acronyms on first use. Explain where analogies break. Include assumptions, limitations and trade-offs.

Treat buzzwords critically: distinguish genuine new ideas from renamed old concepts, marketing language, ambiguous terminology and emerging ideas. Date-check evolving claims.

Prioritise original research, foundational textbooks, standards, official specifications and documentation. Record definition and foundational sources, current source, publication date, last checked date, confidence and review requirement.

AI can accelerate research and production labour, but is not the source of truth. Human technical and editorial approval is required.

## 10. What to read in the repository

- `README.md`: overview and repository map.
- `PROJECT_BIBLE.md`: full product and editorial constitution.
- `KNOWLEDGE_ARCHITECTURE.md`: concept graph, domains and terminology system.
- `PILOT_PLAN.md`: prototype scope and validation workflow.
- This file: concise context restoration.

## 11. How a new collaborator or assistant should proceed

1. Read this file and `README.md`.
2. Read `PROJECT_BIBLE.md` for the full product rules.
3. Read `KNOWLEDGE_ARCHITECTURE.md` before adding or writing concepts.
4. Read `PILOT_PLAN.md` before proposing prototype work.
5. Preserve the two governing principles: connected conceptual progression and timeless concept-first teaching.
6. Do not silently change established decisions. If proposing a change, state the reason and impact.
7. Keep the repository lean. Update these core files rather than creating many small documents.
8. Separate confirmed decisions from provisional assumptions.
9. Do not start with artwork. Start with the concept and what the reader must understand.

## 12. Suggested opening prompt for a new conversation

> I am continuing work on The Visual Handbook of Data & AI. Please read the attached repository Markdown files as the source of truth. Preserve the product direction and the two governing principles: concepts must build on one another for holistic understanding, and the book must be timeless and concept-first while connecting foundational ideas to current Data and AI jargon. Do not re-open settled decisions unless there is a strong reason. Help me continue from the current project status, starting with the Concept Knowledge Graph and pilot when appropriate. Clearly distinguish established decisions from proposals.

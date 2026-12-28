# FND-44 — Data Architecture

## 1. Identity and place in the book
- **Topic ID and exact title:** FND-44 — Data Architecture
- **Part / position:** Part 4 — Organising data; first concept.
- **Slug:** data-architecture
- **Required visual header label:** `ORGANISING DATA • FND-44`.
- **Prerequisites:** FND-29 Data Modelling; FND-38 Data Pipelines and Orchestration; FND-39 Warehouses, Data Lakes and Lakehouses; FND-43 Deploying and Operating Data Systems.
- **Previous and next concepts:** FND-43 → FND-44 → FND-45 Data Domains and Ownership.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Readers have learned how individual data systems work. They now need a system-wide view of how data capabilities, components, flows and responsibilities fit together to serve organisational needs.
- **One-sentence central idea:** Data architecture is the set of deliberate structures and design decisions that shape how an organisation's data is created, moved, stored, understood, governed and used.
- **Beginner-friendly explanation / canonical definition:** A data architecture describes the important data assets and capabilities in a system, how they relate, where data comes from and goes, how it is represented and exchanged, and the principles and constraints that guide those choices. It connects business needs to data, applications, platforms, integration, access, quality and governance. It is not just a diagram or a list of technologies: it is a coherent view of the system and the decisions that make it work.
- **Why it matters:** Without an architecture, local solutions can become disconnected, duplicate data, disagree about meaning, create fragile integrations or make information difficult to trust and use. Architecture makes dependencies and trade-offs visible so that systems can evolve coherently.
- **One useful example:** A retailer needs a trusted view of orders, customers and inventory. Its architecture identifies operational source systems, shared definitions, data movement, storage and analytical capabilities, access controls, ownership and the ways reports or applications consume the data. The diagram is useful because it explains decisions and relationships, not because every box is a product.
- **Essential limits or common confusion:** There is no single universally correct architecture. It depends on goals, scale, constraints, existing systems, risks and organisational structure. Architecture is not the same as a technology stack, a target-state picture, a data model or a governance policy, though it connects to all of them.
- **What the reader should remember:** Architecture is the coherent arrangement of data capabilities and the decisions that connect them to organisational needs.

### Conceptual completeness check
- **Understand:** Explain what a data architecture describes and why it is broader than a platform diagram.
- **Connect:** Relate data models, pipelines, storage, applications, people, policies and consumers.
- **See it work:** Trace the retailer example from source to use, noting flows and responsibilities.
- **Why it matters:** Understand how architecture reduces fragmentation and makes trade-offs explicit.
- **Know its limits:** Recognise that architecture is context-dependent and evolves; a diagram alone does not make a system coherent.

## 3. Boundaries and coherence
- **This page teaches:** The system-wide view; architectural concerns and viewpoints; relationships among data, applications, integration, platforms, consumers, governance and operational qualities; principles and trade-offs; architecture as an evolving set of decisions.
- **It does not teach:** Detailed enterprise architecture frameworks; a catalogue of cloud products; data modelling notation; the full operating model of Data Mesh or Data Fabric; detailed domain ownership, product design or governance processes.
- **Earlier ideas it relies on:** Data modelling (FND-29), pipelines (FND-38), analytical platforms (FND-39) and production operation (FND-43).
- **Later ideas it prepares for:** Domains and ownership (FND-45), products (FND-46), Mesh (FND-47), Fabric (FND-48) and self-service platforms (FND-49).
- **Related topics and distinction:** FND-29 models a domain's data; FND-44 places models and systems within a wider organisational architecture. FND-47 and FND-48 are approaches that may shape architecture, not synonyms for architecture. FND-57 covers stewardship and governance responsibilities, not the whole architecture.
- **Prerequisite check:** The reader already understands data systems and how they are operated; do not reteach their mechanics.
- **Sequence hand-off:** Move from the broad architecture to the organisational boundaries within which data is produced and used.
- **Architecture decision:** Keep as-is. No split, merge or reordering is justified.

## 4. Visual brief
- **What the image must make clear:** Data architecture connects organisational needs to data sources, movement, storage, shared meaning, platforms, consumers and controls.
- **Main visual or example:** A simple organisation-wide map: business needs and people at the top or left; source systems and domains; connected data flows and shared capabilities; platforms and consumers; cross-cutting principles/controls.
- **Natural reading path:** Need → data-producing systems/domains → movement and shared capabilities → data use → feedback and architectural constraints.
- **Essential labels:** NEEDS; SOURCES; DATA & FLOWS; PLATFORMS; CONSUMERS; SHARED RULES / CONTROLS. Label relationships, not vendor products.
- **Takeaway:** A data architecture makes the parts, flows and decisions of a data environment fit together.
- **What must be shown:** Multiple connected capabilities and the fact that governance, quality, security and operations cut across the system.
- **What must not be implied:** One central database contains all organisational data; architecture is a single technology; every organisation needs the same design.
- **What to omit:** Detailed reference architecture, product logos, exhaustive layers, cloud-service names and dense notation.
- **Density intention:** One clear end-to-end system map with a small number of meaningful connections; avoid a generic enterprise-architecture poster.

## 5. Companion reader page
Explain architectural viewpoints and decisions, how architecture balances business value with cost, reliability, security, interoperability and change, and why architecture is iterative rather than a one-time drawing. Include the retailer example in enough detail to trace one data journey. Link FND-29, FND-38, FND-43 and FND-45–49.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Author-approved — `../assets/data-architecture-v01.png` (v01)
- Reader page: Not yet created — planned path `../pages/044_data-architecture.md`
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction are author-approved. The author-confirmed Part 4 label is `ORGANISING DATA • FND-XX`. FND-44 v01 has been manually uploaded and is author-approved. The v01 image is preserved; v01 is retained. Optional v02 only if a restrained feedback relationship improves clarity; see the RCA register. This evaluation artwork does not release book-wide production.

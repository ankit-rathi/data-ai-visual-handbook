# Part 4 Recap — Organising and Managing Data

> **Editorial status:** Author-approved — 27 December 2026.  
> **Scope:** FND-44–57.

Part 4 began with a system-wide question: how should an organisation arrange its data capabilities so that information can be created, moved, understood, governed and used coherently? It ends with a practical answer: architecture and technology matter, but dependable data also needs clear accountability, shared meaning and ongoing care.

## Reconstruct the whole picture

Imagine an organisation that wants people in different teams to use customer, product and payment data responsibly.

1. **Architecture gives the system a shape.** It connects business needs to data-producing systems, flows, platforms, consumers and cross-cutting controls.
2. **Domains and ownership locate responsibility.** Business domains provide meaningful boundaries; accountable owners make decisions about definitions, use and expectations.
3. **Products make data useful to consumers.** A data product is more than a table or file: it has a purpose, understandable meaning, access conditions, quality expectations and support.
4. **Architectural approaches and platforms enable collaboration.** Mesh distributes product responsibility to domains while coordinating shared platform and governance capabilities. Fabric focuses on connecting distributed data through metadata, integration and automation. A self-service platform provides reusable capabilities and guardrails.
5. **Contracts make exchange safer.** Producers and consumers agree on structure, meaning, quality and service expectations, and how changes will be managed.
6. **Discovery and traceability make data understandable.** Catalogues help people find and assess assets; glossaries establish shared business terms. Lineage traces data journeys; provenance records origin and history.
7. **Quality and observability support trust.** Validation checks explicit expectations for a defined use. Observability watches behaviour over time and helps investigate unexpected changes.
8. **Shared records and lifecycle decisions preserve consistency.** Master data represents important business entities; reference data provides controlled values. Lifecycle management determines why data is kept, retained, archived and disposed of.
9. **Governance and stewardship sustain responsible practice.** Governance establishes policies, decision rights and oversight; stewardship helps put those expectations into everyday work.

## Distinctions worth keeping clear

| Do not confuse | The useful distinction |
|---|---|
| Data architecture / Data Mesh | Architecture is the broad system design; Mesh is one sociotechnical approach to distributing data-product responsibility. |
| Data Mesh / Data Fabric | Mesh emphasises domain ownership and products with shared platform and federated governance; Fabric emphasises connecting distributed data through metadata, integration and automation. They may coexist. |
| Data domain / organisational department | A domain is a boundary of business meaning and responsibility; it need not map exactly to a department or application. |
| Data product / dataset | A product is designed for a consumer and outcome, with context and support; a dataset alone may lack these. |
| Catalogue / glossary | A catalogue helps discover and assess assets; a glossary defines shared business terms. |
| Lineage / provenance | Lineage shows the path and transformations; provenance records origin and supporting history. Usage can overlap. |
| Data quality / validation | Quality is fitness for purpose; validation checks selected expectations. Passing checks does not prove universal correctness. |
| Quality validation / observability | Validation tests stated rules; observability uses signals over time to detect and investigate changes in behaviour. |
| Master data / reference data | Master data describes important shared entities; reference data supplies agreed codes and classifications. |
| Retention / archival / disposal | Retention defines how long data is kept; archival preserves it for a purpose; disposal removes it when authorised. |
| Governance / stewardship | Governance establishes policy, decision rights and oversight; stewardship carries out practical data care. |

## The questions to ask of any data environment

- Can people explain how the data capabilities fit together?
- Is there a clear accountable owner for important data?
- Can intended consumers discover, understand and use the data?
- Are producer-consumer expectations explicit and changes managed?
- Can people trace important data to its sources and transformations?
- Are quality expectations tied to actual uses and risks?
- Can unexpected behaviour be detected and investigated?
- Are shared entities and code values consistent where they need to be?
- Is data kept only as long as there is a justified purpose or obligation?
- Do governance and stewardship make responsible use practical rather than merely procedural?

The goal is not maximum centralisation, maximum decentralisation or maximum control. It is a coherent arrangement that makes data useful, understandable, appropriately protected and fit for its intended purpose.

**The hand-off to Part 5:** Once data is organised and responsibly managed, the next challenge is to learn from it. Analytics, measurement, mathematics and evidence help turn data into insight and decisions.

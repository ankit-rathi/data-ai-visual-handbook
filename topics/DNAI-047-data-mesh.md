# DNAI-047 — Data Mesh

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-047 — Data Mesh
- **Part / position:** Part 4; fourth concept.
- **Slug:** data-mesh
- **Required visual header label:** Pending Part 4 series-label confirmation.
- **Prerequisites:** DNAI-044 Data Architecture; DNAI-045 Data Domains and Ownership; DNAI-046 Data Products.
- **Previous and next concepts:** DNAI-046 → DNAI-047 → DNAI-048 Data Fabric.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / system.
- **Why this concept needs its own page:** Data Mesh is a distinctive organisational and architectural approach that builds on domains, product thinking and shared platform capabilities. It needs to be understood as a set of connected principles rather than a technology.
- **One-sentence central idea:** Data Mesh is a sociotechnical approach to data architecture that distributes responsibility to domain teams while using data-as-a-product thinking, a self-service platform and federated computational governance.
- **Beginner-friendly explanation / canonical definition:** In a traditional centralised arrangement, a central data team may be expected to collect, model and serve data for many parts of an organisation. As demand and complexity grow, that team can become a bottleneck and may lack deep knowledge of every domain. Data Mesh proposes that domain teams take responsibility for the data they understand and publish it as products for others. A shared self-service platform reduces the need for every domain to build all infrastructure itself. Federated governance coordinates common rules and interoperability while allowing appropriate local decisions. The approach combines four ideas: domain-oriented ownership, data as a product, self-service data infrastructure, and federated computational governance.
- **Why it matters:** It offers a way to scale data responsibility and reduce central bottlenecks while retaining shared standards and cross-domain usability.
- **One useful example:** Customer, Payments and Risk domains each publish supported data products. A common platform provides reusable ingestion, access, discovery and observability capabilities. Federated governance defines shared identifiers, security and interoperability rules, while domain teams apply them and remain accountable for their products.
- **Essential limits or common confusion:** Mesh is not a product, platform, tool or simple decentralisation. It does not mean every domain independently invents standards or duplicates infrastructure. It requires capable domain teams, clear ownership, product discipline, platform investment and workable governance. It may be unsuitable or premature where organisational readiness is low.
- **What the reader should remember:** Data Mesh distributes data-product responsibility to domains and coordinates it through shared platform capabilities and federated governance.

### Conceptual completeness check
- Understand: describe the four principles and how they reinforce each other.
- Connect: show dependencies on domain ownership, products, platform and governance.
- See it work: trace three domains using shared infrastructure and rules.
- Why it matters: explain scalability and bottleneck reduction.
- Know its limits: understand organisational prerequisites and that Mesh is not a universal replacement.

## 3. Boundaries and coherence
- **This page teaches:** The four principles, how they fit together, the organisational change involved, federated decision-making and trade-offs.
- **It does not teach:** A full implementation playbook; vendor products; detailed platform architecture; the complete Data Fabric concept; a universal claim that decentralisation is always better.
- **Earlier ideas it relies on:** DNAI-044–46. Introduce the self-service-platform principle briefly as part of the four-principle model; DNAI-049 develops the platform concept in depth later. Explain each briefly in context but do not reteach.
- **Later ideas it prepares for:** Data Fabric (DNAI-048), interoperability and contracts (DNAI-050), catalogue, quality, observability and governance capabilities (DNAI-051–57).
- **Related topics and distinction:** DNAI-044 is broad data architecture; Mesh is one organisational/architectural approach. DNAI-048 addresses a different emphasis—connecting and making data usable across a distributed landscape through capabilities often described as metadata-driven integration and automation. Mesh and Fabric are not synonyms and may coexist.
- **Sequence hand-off:** Having explored domain-oriented responsibility, compare it with a complementary approach focused on connecting data across systems.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** Four mutually reinforcing principles form one operating approach; domain teams are accountable but rely on shared platform and federated rules.
- **Main visual or example:** Three domain product teams connected through one shared self-service platform, with a federated governance layer spanning all.
- **Natural reading path:** Domain ownership → data products → shared platform enablement → federated governance across domains.
- **Essential labels:** DOMAIN OWNERSHIP; DATA AS A PRODUCT; SELF-SERVICE PLATFORM; FEDERATED GOVERNANCE.
- **Takeaway:** Data Mesh distributes responsibility—not the need for shared standards and collaboration.
- **What must be shown:** Both decentralised domain accountability and shared capabilities/rules.
- **What must not be implied:** Four disconnected pillars; a central team disappears; all governance is centralised; Mesh is a software product.
- **What to omit:** Vendor stacks, maturity models, implementation phases and detailed operating-model matrices.
- **Density intention:** One coherent system illustration with four principles visibly connected; avoid a four-box definition list.

## 5. Companion reader page
Explain why the approach emerged, how the four principles depend on one another, what changes for domain teams and platform teams, and what organisational capabilities are prerequisites. Include trade-offs, failure patterns and cases where a more centralised model may be more appropriate. Link DNAI-044–46, DNAI-048–50 and DNAI-057.

## 6. Review and approval
- Teaching text: Draft
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Draft
- Image: Not generated
- Reader page: Not created
- Author review date: Pending

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

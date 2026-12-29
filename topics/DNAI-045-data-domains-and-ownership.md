# DNAI-045 — Data Domains and Ownership

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-045 — Data Domains and Ownership
- **Part / position:** Part 4; second concept.
- **Slug:** data-domains-and-ownership
- **Required visual header label:** Pending Part 4 series-label confirmation.
- **Prerequisites:** DNAI-003 Entities, Attributes and Relationships; DNAI-029 Data Modelling; DNAI-044 Data Architecture.
- **Previous and next concepts:** DNAI-044 → DNAI-045 → DNAI-046 Data Products.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Architecture needs an organisational way to locate responsibility for data. Domains and ownership explain how data responsibilities relate to areas of the organisation and who is accountable for them.
- **One-sentence central idea:** A data domain groups data around a coherent area of business meaning and responsibility, while data ownership makes accountability for that data explicit.
- **Beginner-friendly explanation / canonical definition:** A domain is a meaningful area of an organisation's work, such as customers, payments, orders or products. Data associated with that area has shared business meaning, rules and relationships. Ownership identifies the role, team or accountable function responsible for decisions about that data—such as definitions, appropriate use, quality expectations, access and change. Ownership does not mean one person personally controls every record or performs every technical task.
- **Why it matters:** When responsibility is unclear, definitions conflict, issues are passed between teams, changes surprise consumers and important data has no accountable decision-maker. Clear domains and ownership bring decisions closer to the people who understand the business meaning, while still requiring coordination across boundaries.
- **One useful example:** The payments domain is accountable for the meaning and business rules of payment data. A platform team may run the storage and pipelines, while a risk team consumes the data. Technical operation, domain accountability and consumer use are related but distinct responsibilities.
- **Essential limits or common confusion:** Domains are not necessarily departments, applications, databases or fixed organisational charts. Ownership can be shared or federated with explicit decision rights. A domain owner is not automatically the data steward, system operator or sole approver of every access request.
- **What the reader should remember:** Domains locate data in business context; ownership makes accountability and decision rights clear.

### Conceptual completeness check
- Understand: define a data domain and explain what ownership means.
- Connect: link business meaning, architecture and accountable roles.
- See it work: distinguish domain accountability from platform operation and consumption.
- Why it matters: explain how clear ownership improves decisions and issue resolution.
- Know its limits: distinguish domains from organisational silos and ownership from doing all the work.

## 3. Boundaries and coherence
- **This page teaches:** Domain boundaries, business meaning, accountability, decision rights, cross-domain dependencies and the difference between ownership, stewardship, custodianship and operation at a high level.
- **It does not teach:** A complete organisational operating model; detailed stewardship workflows; product lifecycle; Mesh implementation; access-control mechanics.
- **Earlier ideas it relies on:** Entities and relationships, data modelling and architecture.
- **Later ideas it prepares for:** Data products (DNAI-046) and Data Mesh (DNAI-047); stewardship and governance (DNAI-057).
- **Related topics and distinction:** DNAI-044 is the system-wide architecture; DNAI-045 establishes business domains and accountability. DNAI-047 may use domain-oriented ownership as an organising principle but must not reteach domain fundamentals. DNAI-057 develops stewardship and governance practices. DNAI-026 explains identity and access decisions, not data accountability.
- **Sequence hand-off:** Once a domain and its accountable responsibilities are clear, the next question is how it delivers useful data to consumers.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** Business domains provide meaningful boundaries; each has accountable ownership, while data may be used across domains.
- **Main visual or example:** Three connected domains—Customer, Payments and Risk—with ownership markers and a data-sharing relationship. Show a platform operator as a distinct supporting role.
- **Natural reading path:** Business area → domain data → accountable owner → shared use across a boundary.
- **Essential labels:** DOMAIN; BUSINESS MEANING; ACCOUNTABLE OWNER; PLATFORM OPERATOR; CONSUMER.
- **Takeaway:** Clear domains locate responsibility; clear ownership makes decisions possible.
- **What must be shown:** Cross-domain use and distinction between accountability and technical operation.
- **What must not be implied:** Domains must map one-to-one to departments; ownership means exclusive possession; one team performs every data task.
- **What to omit:** Complex RACI charts, org charts, detailed access workflows and Mesh terminology.
- **Density intention:** A small connected-domain illustration with role labels; keep the distinction visible without a governance matrix.

## 5. Companion reader page
Explain how domain boundaries can be discovered from business capabilities and shared meaning, how ownership decisions are made and recorded, and how cross-domain dependencies are handled. Clarify accountable owner, steward, custodian/platform operator and consumer without implying universal job titles. Link DNAI-044, DNAI-046, DNAI-047 and DNAI-057.

## 6. Review and approval
- Teaching text: Draft
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Draft
- Image: Not generated
- Reader page: Not created
- Author review date: Pending

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

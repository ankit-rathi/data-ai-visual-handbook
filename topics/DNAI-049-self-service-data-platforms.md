# DNAI-049 — Self-Service Data Platforms

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-049 — Self-Service Data Platforms
- **Part / position:** Part 4; sixth concept.
- **Slug:** self-service-data-platforms
- **Required visual header label:** Pending Part 4 series-label confirmation.
- **Prerequisites:** DNAI-020 Software, Applications and Services; DNAI-024 Cloud Computing; DNAI-038 Data Pipelines and Orchestration; DNAI-044 Data Architecture.
- **Previous and next concepts:** DNAI-048 → DNAI-049 → DNAI-050 Data Contracts and Interoperability.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / system.
- **Why this concept needs its own page:** Domain teams and data practitioners need reusable capabilities to build, publish and use data without repeatedly requesting bespoke infrastructure work. This concept explains the platform's enabling role and its boundaries.
- **One-sentence central idea:** A self-service data platform provides reusable, governed tools and capabilities that let teams perform common data tasks independently while relying on shared standards and platform support.
- **Beginner-friendly explanation / canonical definition:** A self-service data platform is an internal platform that makes common data work easier to perform through supported interfaces and reusable capabilities. Depending on the organisation, these may include data ingestion and transformation, storage, orchestration, development environments, deployment, access requests, discovery, quality checks, observability and documentation. The platform team builds and operates these capabilities; domain and delivery teams use them to create and maintain data solutions. Good self-service reduces repeated effort without hiding important responsibilities or removing appropriate controls.
- **Why it matters:** Without reusable platform capabilities, teams repeatedly solve the same infrastructure problems, wait for central support and create inconsistent implementations. A well-designed platform improves speed and consistency while allowing teams to focus on domain outcomes.
- **One useful example:** A domain team uses a supported platform template to create a pipeline, apply access controls, publish a data product and monitor freshness. The team remains responsible for its product and data meaning; the platform provides paved paths and shared services.
- **Essential limits or common confusion:** Self-service does not mean no support, no governance or unrestricted access. A platform is not simply a portal, tool collection or cloud account. Poorly designed platforms can create complexity, lock-in or a false promise of autonomy.
- **What the reader should remember:** A self-service platform provides reusable paths and guardrails so teams can deliver data capabilities without reinventing the foundations.

### Conceptual completeness check
- Understand: explain what the platform enables and who provides/uses it.
- Connect: relate platform capabilities to domains, products and governance.
- See it work: follow a team from pipeline creation to supported product operation.
- Why it matters: understand reuse, autonomy, consistency and reduced bottlenecks.
- Know its limits: distinguish self-service from ungoverned freedom or total independence.

## 3. Boundaries and coherence
- **This page teaches:** Platform as an internal product/service; platform team and user teams; reusable capabilities, paved paths, automation, guardrails, developer experience and feedback.
- **It does not teach:** A catalogue of specific platform engineering tools; cloud infrastructure fundamentals; Data Mesh as a whole; detailed data pipeline implementation; enterprise procurement.
- **Earlier ideas it relies on:** Software services, cloud, pipelines and architecture.
- **Later ideas it prepares for:** Data contracts and interoperability; supports Mesh and Fabric without defining them.
- **Related topics and distinction:** DNAI-047's self-service infrastructure is one principle within Data Mesh; DNAI-049 explains the platform concept more generally. DNAI-048 is an architectural approach to connecting distributed data, not a platform product. DNAI-038 explains data pipeline orchestration, not the reusable platform that enables teams to build and operate pipelines.
- **Sequence hand-off:** Shared platforms enable teams, but independently built products still need explicit expectations when data crosses boundaries. This leads to contracts and interoperability.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** A platform team provides reusable capabilities and guardrails; domain teams use them to deliver and operate data products.
- **Main visual or example:** One shared platform with reusable building blocks serving two domain teams, each producing a product and retaining domain responsibility.
- **Natural reading path:** Platform capabilities → team self-service → data product → shared guardrails and feedback.
- **Essential labels:** SHARED PLATFORM; REUSABLE CAPABILITIES; DOMAIN TEAM; GOVERNED SELF-SERVICE; DATA PRODUCT.
- **Takeaway:** Self-service means supported independence—not working alone without standards.
- **What must be shown:** Separation of platform enablement from domain/product accountability.
- **What must not be implied:** Platform team owns all data; teams can bypass controls; one platform must provide every possible capability.
- **What to omit:** Tool logos, detailed reference architecture, CI/CD pipeline code and exhaustive platform feature lists.
- **Density intention:** A single platform-to-teams relationship with only a few reusable capability examples.

## 5. Companion reader page
Explain platform as a product, internal consumers, paved roads versus guardrails, platform-team responsibilities, adoption and feedback, and how to avoid creating a mandatory central bottleneck. Link DNAI-038, DNAI-044, DNAI-047, DNAI-048 and DNAI-050.

## 6. Review and approval
- Teaching text: Draft
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Draft
- Image: Not generated
- Reader page: Not created
- Author review date: Pending

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

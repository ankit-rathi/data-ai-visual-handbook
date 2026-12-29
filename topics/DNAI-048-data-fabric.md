# DNAI-048 — Data Fabric

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-048 — Data Fabric
- **Part / position:** Part 4; fifth concept.
- **Slug:** data-fabric
- **Required visual header label:** Pending Part 4 series-label confirmation.
- **Prerequisites:** DNAI-011 Metadata; DNAI-022 APIs and Interfaces; DNAI-038 Data Pipelines and Orchestration; DNAI-044 Data Architecture.
- **Previous and next concepts:** DNAI-047 → DNAI-048 → DNAI-049 Self-Service Data Platforms.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / system.
- **Why this concept needs its own page:** Organisations often hold data across many platforms, domains and environments. Data Fabric describes an approach to making this distributed landscape more connected, discoverable and usable through shared metadata and integration capabilities.
- **One-sentence central idea:** Data Fabric is an architectural approach that uses shared metadata, integration and automation capabilities to connect data across distributed environments and make it easier to discover, access, manage and use.
- **Beginner-friendly explanation / canonical definition:** Data may be spread across databases, files, cloud services, applications and organisational domains. A Data Fabric aims to provide a coherent way to work across that landscape without requiring all data to be moved into one place. It commonly relies on metadata to understand what data exists, where it is, what it means and how it can be accessed; integration capabilities connect systems; automation can support discovery, policy application and data movement or access. The exact implementation varies. It is an architectural approach, not one product or a magical layer that removes complexity.
- **Why it matters:** It can reduce fragmented access and repeated integration work, improve visibility and help people use data across heterogeneous systems.
- **One useful example:** An analyst needs customer and payment information held in different systems. A fabric-style architecture uses metadata and integration services to locate relevant data, understand its meaning and apply access policies, then provides an appropriate route to use it—whether through virtual access, movement or a combination.
- **Essential limits or common confusion:** Data Fabric does not mean all data is physically unified, automatically clean or instantly interoperable. Metadata can be incomplete or stale; automation needs trustworthy definitions and policies. It is not synonymous with Data Mesh, a data lakehouse, a catalogue or a single integration tool.
- **What the reader should remember:** Data Fabric focuses on connecting and coordinating a distributed data landscape through metadata, integration and automation.

### Conceptual completeness check
- Understand: explain the problem and core approach.
- Connect: link metadata, integration, automation and distributed data.
- See it work: trace a cross-system consumer request.
- Why it matters: explain how it can reduce fragmentation and improve access.
- Know its limits: recognise that it does not erase physical, semantic or organisational differences.

## 3. Boundaries and coherence
- **This page teaches:** Distributed data landscape, metadata-driven understanding, integration, automation and policy-aware access; common capabilities and trade-offs.
- **It does not teach:** A specific vendor's product definition; a complete catalogue implementation; Data Mesh principles; a detailed semantic modelling or knowledge-graph lesson.
- **Earlier ideas it relies on:** Metadata, APIs, pipelines and architecture.
- **Later ideas it prepares for:** Self-service platforms, contracts, catalogues, lineage, quality and observability.
- **Related topics and distinction:** Data Mesh (DNAI-047) emphasises domain ownership and data products with federated governance. Data Fabric (DNAI-048) emphasises connecting distributed data through metadata, integration and automation. They address different concerns and may coexist. DNAI-051 is the catalogue/glossary capability; a catalogue can contribute to a fabric but is not the whole fabric.
- **Sequence hand-off:** Once the reader understands the architectural approach, the next concept explains the platform capabilities that help teams use data without rebuilding infrastructure.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** Data remains across distributed systems, while shared metadata and integration capabilities help people find and use it coherently.
- **Main visual or example:** Several distinct source environments connected by a metadata/integration fabric to a consumer request, with policy-aware access.
- **Natural reading path:** Distributed sources → shared metadata understanding → integration/automation → governed access and use.
- **Essential labels:** DISTRIBUTED DATA; SHARED METADATA; INTEGRATION; AUTOMATION; POLICY-AWARE ACCESS; CONSUMER.
- **Takeaway:** A Data Fabric connects the landscape; it does not require all data to live in one place.
- **What must be shown:** Physical distribution remains, while logical connection and coordinated capabilities improve use.
- **What must not be implied:** Metadata alone creates interoperability; automation guarantees correctness; a fabric is a single central database.
- **What to omit:** Vendor product architecture, exhaustive component taxonomies, AI-generated metadata claims and dense technical topology.
- **Density intention:** One distributed-landscape metaphor with clear connecting capabilities; avoid a complex network diagram.

## 5. Companion reader page
Explain metadata-driven integration, access versus movement, automation, policy and the limits of metadata quality. Compare Data Fabric with Mesh in a balanced table and note that implementations vary. Link DNAI-011, DNAI-044, DNAI-047 and DNAI-049–54.

## 6. Review and approval
- Teaching text: Draft
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Draft
- Image: Not generated
- Reader page: Not created
- Author review date: Pending

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

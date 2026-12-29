# DNAI-024 — Cloud Computing

**Part:** 2 — Understanding computers and software  
**Position:** Concept 24  
**Prerequisites:** DNAI-020 — Software, Applications and Services; DNAI-021 — Networks, the Internet and Protocols; DNAI-023 — Distributed Systems and Failure  
**Previous concept:** DNAI-023 — Distributed Systems and Failure  
**Next concept:** DNAI-025 — Containers and Serverless Computing  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-024`  
**Planned image:** `assets/cloud-computing-v01.png`  
**Status:** Teaching text and visual brief author-approved after integrated Pass 7 review. Eligible for isolated evaluation-pilot generation; image not generated; book-wide production release remains pending.

## Purpose

Explain cloud computing as an approach to obtaining computing resources and capabilities over a network on demand, rather than owning and operating every physical resource directly. Show the practical shift from procuring and maintaining infrastructure to provisioning resources as needed, while clarifying that the underlying computers still exist and someone remains responsible for operating them.

## Teaching responsibility

- **Teaching shape:** Foundational and comparative.
- **Why this concept needs its own page:** DNAI-023 explains distributed systems. Cloud computing explains a common way organisations obtain and use computing infrastructure and managed capabilities.
- **Central idea:** Cloud computing provides on-demand access to shared computing resources and services that can be provisioned and adjusted as needs change.
- **Beginner explanation:** Instead of buying a server and preparing it yourself, an organisation can rent computing, storage or managed services from a cloud provider and access them over a network.
- **Why it matters:** Cloud computing can reduce the time needed to obtain infrastructure, support changing demand and provide access to managed capabilities. It also introduces cost, security, reliability and responsibility considerations.

## Core teaching

### From owning equipment to obtaining capability

Traditionally, an organisation might purchase servers, install them in a facility, connect them to networks and maintain them. With cloud computing, it can request computing resources or services from a provider and use them when needed.

The provider operates large pools of physical infrastructure. Customers access allocated resources or managed capabilities through service interfaces and pay according to the provider's pricing model.

Cloud does not mean there are no computers or that infrastructure is infinitely available. It changes how resources are provisioned, accessed and managed.

### Common characteristics

Cloud services commonly offer:
- **On-demand provisioning:** resources can be requested when needed.
- **Network access:** capabilities are available through network connections.
- **Shared resource pools:** provider infrastructure serves multiple customers with logical separation.
- **Elasticity:** capacity can often be increased or reduced as demand changes.
- **Measured usage:** consumption can be tracked and charged according to a pricing model.

Not every provider or service delivers every characteristic equally. Avoid presenting cloud as one uniform product.

### Different levels of responsibility

Cloud providers offer different levels of managed capability. At one end, customers manage more of the operating system and application environment on rented infrastructure. At another, the provider manages much of the underlying platform or complete application service.

The more the provider manages, the less infrastructure work the customer may need to perform—but the customer still has responsibilities such as data, identities, configuration, access and appropriate use. Keep service-model terminology light; detailed comparisons are not the purpose of this page.

### Cloud is not a synonym for remote or distributed

A system can be distributed without being cloud-based. Cloud services can support distributed systems, but cloud computing is about how resources and capabilities are provided and consumed. A company may also run some systems in its own facilities and others in a cloud environment.

## Essential limits and common confusion

- Cloud computing does not eliminate physical infrastructure; it changes who operates it and how customers obtain access.
- Cloud is not automatically cheaper, more secure, more reliable or environmentally better. Outcomes depend on design, usage and management.
- Elasticity does not mean unlimited capacity or instant scaling without constraints.
- Moving to cloud does not remove customer responsibility for data, identity, configuration and application behaviour.
- Do not teach vendor-specific services, pricing tables, regions, availability zones, networking or migration patterns in depth.
- Do not conflate cloud computing with distributed systems, containers or serverless computing.
- Do not imply all cloud services are public or that every workload should move to cloud.

## Boundaries and coherence

**This page teaches:** on-demand provision of computing resources/services; common cloud characteristics; provider/customer responsibility at a high level; cloud versus owned infrastructure and distributed systems.

**It does not teach:** detailed service/deployment models; cloud architecture; vendor catalogues; containers and serverless (DNAI-025); identity/access management (DNAI-026); cost optimisation or cloud migration.

**Earlier ideas it relies on:** software uses networked capabilities; distributed systems coordinate components across machines.

**Later ideas it prepares for:** containers and serverless are ways to package and run software in modern environments; identity and authorisation control access to resources; Part 3 introduces data systems built on these foundations.

**Related distinctions:**
- **DNAI-023 — Distributed Systems and Failure:** system architecture across computers versus resource-provisioning model.
- **DNAI-025 — Containers and Serverless Computing:** deployment and execution abstractions that may be used on cloud infrastructure.
- **DNAI-026 — Identity, Authentication and Authorisation:** controls over who can access cloud resources and what they can do.

**Sequence check:** distributed systems explain multi-computer cooperation; cloud computing explains a common resource model; containers/serverless then introduce two ways software can be packaged or run within such environments.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** Cloud computing lets an organisation request and adjust computing capabilities from a provider instead of managing every physical machine itself.

**Main visual:** Contrast a small organisation's own server room (procure, install, maintain) with a cloud provider's shared resource pool from which the organisation provisions compute, storage and a managed capability. Show the customer accessing those capabilities over a network. Keep physical servers visible within the provider boundary.

**Natural reading path:** organisation needs capability → requests resources from provider → provider allocates from shared infrastructure → organisation uses and adjusts resources → usage is measured.

**Essential labels:**
- **CUSTOMER**
- **ON-DEMAND RESOURCES**
- **CLOUD PROVIDER**
- **SHARED PHYSICAL INFRASTRUCTURE**
- **PROVISION / SCALE / RELEASE**
- **USAGE IS MEASURED**

**Takeaway:** **Cloud computing makes computing resources available when and as they are needed.**

**Must show:** underlying physical infrastructure exists; provider/customer roles; provisioning and adjustment; network access.

**Must not imply:** infinite capacity; zero customer responsibility; cloud is always cheaper or safer; cloud equals the internet or a single provider.

**Omit:** vendor logos, pricing examples, region/zone maps, detailed service models, containers, serverless, cloud migration.

**Density intention:** One provider/customer relationship with a simple contrast to self-managed equipment. Avoid a cloud-service catalogue.

## Companion reader page

Explain provisioning, elasticity, shared resource pools, measured usage and responsibility boundaries. Add a concise caution about cost, security and reliability being design-dependent. Introduce infrastructure/platform/software service models only if useful and without turning them into a second taxonomy page. Link to DNAI-023, DNAI-025 and DNAI-026.

## Integrated review — Pass 7

- Teaching text: Author-approved after integrated Part 2 review.
- Architecture, prerequisites, boundaries and sequence: Passed; no Part 2 topic additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-024`.
- Image: Not generated; no production asset exists. Individual evaluation-pilot eligibility does not release book-wide production.
- Reader page: To be created when an approved visual note is uploaded.
- Editorial approval date: 27 December 2026.

## Pass 7 integrated review notes

The topic was reviewed as part of the complete DNAI-019–DNAI-026 sequence. Its teaching responsibility, prerequisite assumptions, adjacent-topic boundary, example and visual composition were found coherent with the Part 2 learning journey. No architecture change is required.

# DNAI-023 — Distributed Systems and Failure

**Part:** 2 — Understanding computers and software  
**Position:** Concept 23  
**Prerequisites:** DNAI-020 — Software, Applications and Services; DNAI-021 — Networks, the Internet and Protocols; DNAI-022 — APIs and Interfaces  
**Previous concept:** DNAI-022 — APIs and Interfaces  
**Next concept:** DNAI-024 — Cloud Computing  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-023`  
**Planned image:** `assets/distributed-systems-and-failure-v01.png`  
**Status:** Teaching text and visual brief author-approved after integrated Pass 7 review. Eligible for isolated evaluation-pilot generation; image not generated; book-wide production release remains pending.

## Purpose

Introduce a distributed system as software whose components run on multiple networked computers and cooperate to provide a capability. Explain why distribution creates useful scale and separation, but also introduces delays, communication problems and partial failures: one component may fail while others continue.

The reader should leave with a realistic mental model of a system spread across machines, not an assumption that a network makes distant components behave like one reliable computer.

## Teaching responsibility

- **Teaching shape:** Process/system.
- **Why this concept needs its own page:** DNAI-021 and DNAI-022 establish communication and interfaces. This page explains the system-level consequences when components depend on one another across a network.
- **Central idea:** A distributed system combines components on multiple computers, and its parts can experience delays or failures independently.
- **Beginner explanation:** An online photo service may use one component to manage accounts, another to store images and another to deliver them. They cooperate, but they do not share one machine or one perfectly reliable connection.
- **Why it matters:** Many modern applications depend on distributed systems. Understanding partial failure helps explain why systems need timeouts, retries, monitoring, redundancy and careful recovery.

## Core teaching

### What makes a system distributed?

A **distributed system** is made of components running on multiple computers that communicate and coordinate to provide a service or achieve a shared purpose.

Distribution can allow a system to:
- serve users in different locations;
- divide work across components;
- scale parts of the system independently;
- use specialised or independently managed components;
- continue operating when some components are unavailable, if designed to do so.

These benefits are not automatic. Distribution also adds complexity.

### Communication is not the same as sharing one machine

Components communicate by sending messages or making requests over networks. Communication takes time. Responses may be delayed, lost, duplicated or arrive after the caller has stopped waiting. A component may be healthy while the network path to it is not.

A remote component may be working even when a caller cannot reach it. Conversely, a caller may receive a timeout without knowing whether the requested operation completed. This uncertainty is a central challenge.

### Partial failure changes the problem

In a single simple program, a failure may stop the whole program. In a distributed system, one component can fail or become unreachable while other components continue running.

For example, a photo service may still show account details while its image-storage component is temporarily unavailable. The user sees a partial failure rather than a complete system shutdown.

Systems use techniques such as timeouts, retries, redundancy, health checks and graceful degradation to manage failures. Each technique has limits: retries can repeat an operation; redundancy adds coordination; a timeout does not prove that the remote work never happened.

Keep these as intuitive examples, not a design manual.

## Essential limits and common confusion

- A **distributed system** is more than two computers connected to a network; the components cooperate as part of a system.
- A network connection does not make remote communication instantaneous or perfectly reliable.
- A **timeout** means a response did not arrive within the expected time; it does not prove the remote operation failed.
- A system can be partially available. One capability may fail while another continues.
- Do not teach consensus algorithms, distributed transactions, CAP theorem, clock synchronisation, consensus protocols or detailed replication.
- Do not imply adding servers automatically makes a system faster, more reliable or more scalable.
- Do not conflate distributed systems with cloud computing. Distributed systems can run in a data centre, on premises or in the cloud.
- Do not imply every component is a microservice.

## Boundaries and coherence

**This page teaches:** multiple computers cooperating; network communication and delay; partial failure; basic reasons distribution is used; intuitive failure-management techniques.

**It does not teach:** detailed network engineering; API design; cloud service models; containers and serverless; microservice patterns; advanced distributed algorithms or consistency models; operational monitoring in depth.

**Earlier ideas it relies on:** applications and services provide capabilities; networks connect computers; APIs define interactions.

**Later ideas it prepares for:** cloud computing provides shared computing resources; containers and serverless offer deployment/execution abstractions; data systems and AI services often depend on distributed operation.

**Related distinctions:**
- **DNAI-021 — Networks, the Internet and Protocols:** how communication is carried.
- **DNAI-022 — APIs and Interfaces:** the contract for interaction.
- **DNAI-024 — Cloud Computing:** a way to obtain computing resources, not a synonym for distributed systems.
- **DNAI-043 — Deploying and Operating Data Systems:** production operation of data pipelines and platforms.
- **DNAI-111 — Deploying and Operating Generative AI Systems:** operational lifecycle for generative AI systems.

**Sequence check:** the reader now understands the communication and interaction mechanisms, and why distributed components can fail independently. Cloud computing follows as one way organisations obtain and operate computing resources.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** A distributed service is made of cooperating components on different computers, so one part can fail while others remain available.

**Main visual:** A simple photo service with three labelled components on separate machines: account/profile, image storage and image delivery. A user request crosses the network. Show image storage temporarily unavailable while account/profile remains responsive; make the partial nature of the failure unmistakable.

**Natural reading path:** user request → cooperating components across machines → one component becomes unreachable → some capabilities remain while one is degraded → system response/recovery.

**Essential labels:**
- **DISTRIBUTED SYSTEM**
- **COMPONENTS ON DIFFERENT COMPUTERS**
- **NETWORK REQUEST**
- **IMAGE STORAGE UNAVAILABLE**
- **ACCOUNT SERVICE STILL RESPONDS**
- **PARTIAL FAILURE**

**Takeaway:** **In a distributed system, one part can fail while the rest keeps running.**

**Must show:** distinct machines/components; communication between them; partial rather than total failure; different capabilities affected differently.

**Must not imply:** failure is always detected immediately; timeout proves an operation did not happen; redundancy guarantees availability; all components are microservices.

**Omit:** CAP theorem, consensus, distributed transactions, Kubernetes, detailed architecture diagrams, cloud branding, packet-level networking.

**Density intention:** One system and one partial-failure scenario. The reader should understand the challenge at a glance.

## Companion reader page

Explain why organisations distribute work, latency and partial failure, the difference between unavailable and slow, and why retries/timeouts/redundancy require care. Keep consistency and consensus as later or advanced topics. Link to DNAI-021, DNAI-022, DNAI-024, DNAI-043 and DNAI-111.

## Integrated review — Pass 7

- Teaching text: Author-approved after integrated Part 2 review.
- Architecture, prerequisites, boundaries and sequence: Passed; no Part 2 topic additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-023`.
- Image: Not generated; no production asset exists. Individual evaluation-pilot eligibility does not release book-wide production.
- Reader page: To be created when an approved visual note is uploaded.
- Editorial approval date: 27 December 2026.

## Pass 7 integrated review notes

The topic was reviewed as part of the complete DNAI-019–DNAI-026 sequence. Its teaching responsibility, prerequisite assumptions, adjacent-topic boundary, example and visual composition were found coherent with the Part 2 learning journey. No architecture change is required.

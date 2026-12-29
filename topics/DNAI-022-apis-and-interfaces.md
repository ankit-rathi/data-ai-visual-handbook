# DNAI-022 — APIs and Interfaces

**Part:** 2 — Understanding computers and software  
**Position:** Concept 22  
**Prerequisites:** DNAI-020 — Software, Applications and Services; DNAI-021 — Networks, the Internet and Protocols  
**Previous concept:** DNAI-021 — Networks, the Internet and Protocols  
**Next concept:** DNAI-023 — Distributed Systems and Failure  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-022`  
**Planned image:** `assets/apis-and-interfaces-v01.png`  
**Status:** Teaching text and visual brief author-approved after integrated Pass 7 review. Eligible for isolated evaluation-pilot generation; image not generated; book-wide production release remains pending.

## Purpose

Explain an interface as a defined boundary through which people or software interact with a system, and an API as an interface intended for software-to-software interaction. Show how an API makes a capability available through agreed operations and data expectations without requiring the caller to know the internal implementation.

## Teaching responsibility

- **Teaching shape:** Foundational and comparative.
- **Why this concept needs its own page:** DNAI-021 explains network communication rules. It does not explain the software contract that one component offers to another. DNAI-022 bridges network foundations and distributed systems.
- **Central idea:** An API defines how one software component can request or use another component's capability through an agreed interface.
- **Beginner explanation:** A user interface lets a person use an application; an API lets another program use a capability. The caller follows the published rules rather than reaching inside and manipulating the other program's internals.
- **Why it matters:** APIs allow software to be reused and connected. They make systems easier to integrate while allowing each component to change internally, provided its external contract remains compatible.

## Core teaching

### An interface is a boundary

An **interface** describes how one party interacts with another. A user interface presents controls and information to a person. A software interface defines how one component interacts with another.

An interface hides some internal detail and makes the permitted interaction clearer. It does not mean the internal system is simple or that every implementation detail is invisible.

### An API is an interface for software

An **application programming interface (API)** is a defined set of operations, requests, responses and rules through which software can use a capability.

An API may specify:
- what operation can be requested;
- what information must be supplied;
- what result or response may be returned;
- what errors or conditions may occur;
- what permissions or usage rules apply.

APIs are not limited to web services. They can be provided by libraries, operating systems, local applications, devices or remote services.

### A simple request and response

Imagine a garden application asking a plant-record service for the latest observation of a plant. The application sends a request that follows the API's contract. The service checks the request and returns a defined response, such as the observation date and recorded condition.

The caller does not need to know how the service stores the record or how its internal code is organised. It does need to follow the contract.

### Contracts need to remain understandable

If an API changes in a way that breaks callers, connected software may stop working. Clear documentation, stable expectations and deliberate versioning help systems evolve. Keep versioning at the level of the idea; detailed API lifecycle management belongs elsewhere if required.

## Essential limits and common confusion

- An **API** is a software interface/contract, not the network itself. Network protocols carry communication; the API defines the operations and data the software expects.
- A **user interface** is designed for people; an API is designed for software interaction. Some systems provide both.
- An API is not necessarily HTTP, REST or JSON. Those are particular technologies or styles, not the definition of an API.
- An API does not automatically guarantee security, correctness, availability or compatibility.
- Do not teach endpoint syntax, authentication protocols, REST constraints, GraphQL, gRPC or OpenAPI in depth.
- Do not imply the caller can see or control the provider's internal implementation.
- Do not confuse an API with a user-facing application or with a service itself.

## Boundaries and coherence

**This page teaches:** interface as a boundary; API as software-to-software interface; request/response contract; separation of external behaviour from internal implementation.

**It does not teach:** network protocols in depth; API design standards; authentication and authorisation (DNAI-026); distributed-system failure patterns (DNAI-023); microservices; data contracts and interoperability (Part 4).

**Earlier ideas it relies on:** applications and services provide capabilities; networks and protocols enable communication.

**Later ideas it prepares for:** distributed components use interfaces to interact; cloud services expose capabilities through interfaces; identity and permissions govern who may use them.

**Related distinctions:**
- **DNAI-020 — Software, Applications and Services:** the capability being offered.
- **DNAI-021 — Networks, the Internet and Protocols:** the communication path and rules.
- **DNAI-023 — Distributed Systems and Failure:** what happens when interacting components are separated and failures occur.
- **DNAI-026 — Identity, Authentication and Authorisation:** who is making a request and what they may do.
- **DNAI-050 — Data Contracts and Interoperability:** agreements about data exchanged between data producers and consumers.

**Sequence check:** DNAI-021 explains how systems communicate; DNAI-022 explains the software-level contract they communicate through; DNAI-023 examines the consequences of coordinating components across machines.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** An API is the agreed boundary that lets one software component request a capability from another.

**Main visual:** Two software components separated by a clear boundary. The caller (garden application) sends a labelled request through an API contract to a plant-record service; the service returns a defined response. Show the service's internal storage/code behind the boundary but visually screened from the caller.

**Natural reading path:** caller needs capability → API contract (operation + required information) → provider performs work internally → defined response returns.

**Essential labels:**
- **CALLER**
- **API — AGREED SOFTWARE INTERFACE**
- **REQUEST**
- **PROVIDER / SERVICE**
- **INTERNAL IMPLEMENTATION**
- **DEFINED RESPONSE**

**Takeaway:** **An API lets software use a capability without needing to know how it is built inside.**

**Must show:** caller and provider as software; contract boundary; request and response; hidden internal implementation.

**Must not imply:** APIs must be web-based; API equals network protocol; API guarantees secure or successful operation; caller can access internal data freely.

**Omit:** code, URLs, endpoint syntax, JSON payloads, REST/GraphQL comparisons, auth token diagrams, microservice architecture.

**Density intention:** One interaction across one boundary. Keep the contract visible but simple.

## Companion reader page

Explain user interfaces versus software interfaces, API operations and data expectations, local versus remote APIs, compatibility and why documentation matters. Distinguish APIs from protocols, services and data contracts. Link to DNAI-020, DNAI-021, DNAI-023, DNAI-026 and DNAI-050.

## Integrated review — Pass 7

- Teaching text: Author-approved after integrated Part 2 review.
- Architecture, prerequisites, boundaries and sequence: Passed; no Part 2 topic additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-022`.
- Image: Not generated; no production asset exists. Individual evaluation-pilot eligibility does not release book-wide production.
- Reader page: To be created when an approved visual note is uploaded.
- Editorial approval date: 27 December 2026.

## Pass 7 integrated review notes

The topic was reviewed as part of the complete DNAI-019–DNAI-026 sequence. Its teaching responsibility, prerequisite assumptions, adjacent-topic boundary, example and visual composition were found coherent with the Part 2 learning journey. No architecture change is required.

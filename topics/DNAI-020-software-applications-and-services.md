# DNAI-020 — Software, Applications and Services

**Part:** 2 — Understanding computers and software  
**Position:** Concept 20  
**Prerequisites:** DNAI-016 — Operating Systems and Processes; DNAI-017 — Programming Languages; DNAI-018 — Algorithms; DNAI-019 — Data Structures  
**Previous concept:** DNAI-019 — Data Structures  
**Next concept:** DNAI-021 — Networks, the Internet and Protocols  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-020`  
**Planned image:** `assets/software-applications-and-services-v01.png`  
**Status:** Teaching text and visual brief author-approved after integrated Pass 7 review. Eligible for isolated evaluation-pilot generation; image not generated; book-wide production release remains pending.

## Purpose

Move from the building blocks of computation to the software people and organisations use. Explain software as instructions and related components that make a computer perform useful tasks; distinguish applications designed around user tasks from services that provide capabilities to users or other software.

The reader should see software as more than a single program window, while avoiding a premature dive into software architecture, APIs or microservices.

## Teaching responsibility

- **Teaching shape:** Foundational and comparative.
- **Why this concept needs its own page:** Programming languages explain how instructions are expressed, algorithms explain procedures and data structures organise information. This page explains how these pieces become usable software capabilities.
- **Central idea:** Software combines instructions and supporting components to provide capabilities; applications organise capabilities around tasks, while services make capabilities available through defined interactions.
- **Beginner explanation:** A photo-editing application helps a person edit pictures. A photo-storage service may let that application or another system save and retrieve pictures. Both are software, but they present capabilities in different ways.
- **Why it matters:** Modern digital experiences depend on software components working together. Understanding applications and services prepares readers for networks, APIs, distributed systems and cloud computing.

## Core teaching

### Software is the instruction-bearing part of a computer system

Software includes programs and the supporting elements needed to make them useful, such as configuration and related resources. It is distinct from the physical hardware that executes instructions. A program is a set of instructions; when it runs, it executes as a process (DNAI-016).

A complete software product may contain multiple programs, stored data, configuration, user-facing screens and connections to other capabilities. Do not reduce every product to one executable file.

### Applications organise software around tasks

An **application** (or app) is software intended to help a user perform a task or set of related tasks: editing a photograph, writing a document, managing a garden register or communicating with others.

Applications often provide a user interface, but the interface is not the whole application. The application may also contain logic, data handling and connections to other systems.

### Services provide capabilities through an interaction

A **software service** makes a capability available to a user or another software component through an agreed interaction. A service may run locally or across a network; many familiar services are remote, but "service" does not simply mean "website" or "microservice".

For example, a photo application may use a storage service to save and retrieve an image. The user thinks about editing a photograph; the application uses another software capability to keep the photograph available.

Applications and services are not mutually exclusive categories. An application may itself expose services, and a larger product may combine several applications and services.

### Software is built and operated as a system

Software depends on hardware, operating systems, data and often other software. It is designed, tested, released, updated and maintained. This page introduces that lifecycle only at a high level; later topics explain networks, distributed systems, cloud operations and data systems in more detail.

## Essential limits and common confusion

- **Software** is broader than an application; an application is software organised around user tasks.
- A **service** is a capability made available through an interaction, not necessarily a separate company, website, server or microservice.
- A **user interface** is one way a person interacts with software. An API is an interface for software-to-software interaction (DNAI-022).
- A **process** is a running instance of a program, not the software product as a whole.
- Do not introduce detailed software architecture, service-oriented architecture, microservices, APIs, deployment models or cloud service categories.
- Do not imply all applications require a network or that every service is remote.
- Do not imply that an application and a service are always separate components.

## Boundaries and coherence

**This page teaches:** software as a capability built from programs and supporting elements; applications as task-oriented software; services as capabilities exposed through interactions; how applications and services may cooperate.

**It does not teach:** programming syntax, algorithms or data structures; user-interface design; API contracts and protocols; network architecture; microservices; cloud deployment; software development lifecycle in depth.

**Earlier ideas it relies on:** hardware executes instructions; operating systems manage processes and resources; programming languages express instructions; algorithms and data structures support computation.

**Later ideas it prepares for:** networks enable remote communication; APIs define software interaction; distributed systems coordinate components across computers; cloud computing provides resources for software.

**Related distinctions:**
- **DNAI-017 — Programming Languages:** how instructions are expressed.
- **DNAI-018 — Algorithms:** procedures that solve problems.
- **DNAI-022 — APIs and Interfaces:** how software capabilities are exposed and invoked.
- **DNAI-023 — Distributed Systems and Failure:** what changes when components run across multiple computers.

**Sequence check:** after algorithms and data structures, this page shows how software turns computational building blocks into user and system capabilities. The next topics explain how those capabilities communicate.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** An application can combine capabilities and use a service to complete a task.

**Main visual:** A person using a simple photo application to edit a Maple plant photograph. Show the application as the user-facing task environment and a distinct photo-storage service providing save/retrieve capability behind it. Make clear both are software; distinguish their roles by the interaction, not by suggesting one is hardware.

**Natural reading path:** user's task → application → request to storage service → saved photograph / result returned to application.

**Essential labels:**
- **SOFTWARE — instructions and supporting components**
- **APPLICATION — helps a person do a task**
- **SERVICE — provides a capability**
- **User-facing interaction**
- **Software-to-software request** (preview only; detailed API mechanics belong to DNAI-022)

**Takeaway:** **Applications help people do tasks; services make software capabilities available.**

**Must show:** the application and service are both software; the service supports a capability used by the application; the user task remains the organising story.

**Must not imply:** every service is remote; every application is one program; applications and services are mutually exclusive; a service is necessarily a microservice or website.

**Omit:** network topology, API endpoint syntax, microservices, cloud icons, deployment pipelines, code, UI design patterns.

**Density intention:** One task and two software roles. Avoid turning the page into a software taxonomy.

## Companion reader page

Expand software versus hardware, program versus process, application versus service, and user interface versus software interface. Explain that a product can combine multiple programs and services, and that the boundary depends on design. Link to DNAI-016, DNAI-017, DNAI-022 and DNAI-023.

## Integrated review — Pass 7

- Teaching text: Author-approved after integrated Part 2 review.
- Architecture, prerequisites, boundaries and sequence: Passed; no Part 2 topic additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-020`.
- Image: Not generated; no production asset exists. Individual evaluation-pilot eligibility does not release book-wide production.
- Reader page: To be created when an approved visual note is uploaded.
- Editorial approval date: 27 December 2026.

## Pass 7 integrated review notes

The topic was reviewed as part of the complete DNAI-019–DNAI-026 sequence. Its teaching responsibility, prerequisite assumptions, adjacent-topic boundary, example and visual composition were found coherent with the Part 2 learning journey. No architecture change is required.

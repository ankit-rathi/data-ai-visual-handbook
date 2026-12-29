# DNAI-025 — Containers and Serverless Computing

**Part:** 2 — Understanding computers and software  
**Position:** Concept 25  
**Prerequisites:** DNAI-016 — Operating Systems and Processes; DNAI-020 — Software, Applications and Services; DNAI-023 — Distributed Systems and Failure; DNAI-024 — Cloud Computing  
**Previous concept:** DNAI-024 — Cloud Computing  
**Next concept:** DNAI-026 — Identity, Authentication and Authorisation  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-025`  
**Selected image:** [`containers-and-serverless-computing-v01.png`](../assets/containers-and-serverless-computing-v01.png)  
**Status:** Teaching text, visual brief and manually uploaded visual note author-approved; selected for the published reader page. The reader page is published.

## Purpose

Introduce two modern ways to package and run software: containers, which package an application with its dependencies into a consistent runnable unit, and serverless computing, which lets developers run code or services without managing the underlying server capacity directly.

The central teaching responsibility is to compare what each abstraction manages and what it leaves to the user. They are not opposites and can be used together.

## Teaching responsibility

- **Teaching shape:** Comparative/relational.
- **Why this concept needs its own page:** DNAI-024 explains cloud resources. This page explains two abstractions that change how applications are packaged, deployed and operated on those resources.
- **Central idea:** Containers package software for consistent execution; serverless platforms abstract much of the server management and run code in response to requests or events.
- **Beginner explanation:** A container carries an application and the software it needs to run in a defined environment. A serverless platform lets a developer provide code while the platform manages the machines and capacity needed to run it.
- **Why it matters:** These approaches can improve consistency, deployment speed and operational focus, but they introduce different trade-offs in control, scaling, execution model and responsibility.

## Core teaching

### Containers package an application environment

A **container** packages an application with its required libraries and dependencies so it can run in a consistent, isolated environment. Containers share the host operating system's kernel rather than each carrying a complete guest operating system as a virtual machine typically does.

The package helps reduce differences between development, testing and production environments. A container still needs a host and a platform or runtime to start, manage, connect and monitor it.

Do not imply containers make applications automatically secure, portable across every environment or independent of host configuration.

### Serverless shifts infrastructure management to the platform

**Serverless computing** is a model in which a provider manages much of the server provisioning and capacity management, while developers focus on code or application logic. Code may run in response to a request, schedule or event, and the platform manages execution resources.

"Serverless" does not mean there are no servers. It means users do not manage the underlying servers in the traditional way. The platform still runs on physical infrastructure.

Serverless services vary. Some are short-lived functions; others support broader application or container-based workloads. Avoid defining serverless only as one vendor's function product.

### Compare the abstraction, not a false opposition

Containers answer: **How do we package and run this application environment consistently?**

Serverless answers: **How much of the underlying execution infrastructure do we want the platform to manage?**

They can coexist. A platform may run containerised workloads while managing much of the infrastructure in a serverless way. Choice depends on workload, control needs, execution pattern, cost, portability and operational capacity.

## Essential limits and common confusion

- Containers are not the same as virtual machines. Containers generally share the host kernel; VMs provide a separate guest operating-system environment.
- Containers do not remove the need for infrastructure, orchestration, security and operations.
- Serverless does not mean server-free, cost-free or automatically scalable without limits.
- Serverless platforms may impose execution, concurrency, runtime or configuration constraints.
- Containers and serverless are not mutually exclusive categories.
- Do not teach Docker commands, image layers, Kubernetes, orchestration architecture, container networking or detailed isolation internals.
- Do not teach vendor-specific function products, pricing or cold-start optimisation.
- Do not imply every application should use either approach.

## Boundaries and coherence

**This page teaches:** container packaging and runtime environment; serverless infrastructure abstraction; the distinct questions each addresses; possible coexistence and trade-offs.

**It does not teach:** virtualisation in depth; container orchestration; Kubernetes; cloud service catalogues; CI/CD pipelines; detailed application architecture; identity and permissions (DNAI-026).

**Earlier ideas it relies on:** operating systems and processes; applications and services; distributed systems; cloud resource provisioning.

**Later ideas it prepares for:** data pipelines and services may be deployed using these abstractions; access control governs who can operate or invoke them.

**Related distinctions:**
- **DNAI-016 — Operating Systems and Processes:** processes and the operating-system environment in which software runs.
- **DNAI-024 — Cloud Computing:** resource delivery model versus packaging/execution abstractions.
- **DNAI-023 — Distributed Systems and Failure:** system architecture, not a deployment product.
- **DNAI-026 — Identity, Authentication and Authorisation:** identity and permissions across software and infrastructure.

**Sequence check:** cloud computing establishes the resource environment; containers and serverless explain different ways software is packaged or run within managed environments; identity and access control then explain how access to those resources is governed.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** Containers package the application environment; serverless platforms manage much of the underlying execution infrastructure.

**Main visual:** Use one familiar application workload as the anchor, then show two different questions it raises. On the left, show an application and its required libraries/dependencies packaged together inside a clearly bounded container, running through a container runtime on a host operating system. On the right, show a developer supplying code or a service while a cloud platform provisions and manages the execution environment and capacity in response to a request or event. Keep the two sides visually comparable without implying they are rival products or mutually exclusive deployment choices. Add a small, accurate bridge showing that a managed/serverless platform may run containerised workloads; do not imply every serverless service is container-based or expose its internal implementation.

**Natural reading path:** Workload → container packaging → serverless execution abstraction → what each manages → possible coexistence.

**Essential labels:**
- **CONTAINER**
- **APPLICATION + DEPENDENCIES**
- **CONTAINER RUNTIME / HOST**
- **SERVERLESS**
- **DEVELOPER SUPPLIES CODE**
- **PLATFORM MANAGES EXECUTION INFRASTRUCTURE**
- **THEY CAN COEXIST**

**Takeaway:** **Containers package the environment; serverless shifts more infrastructure work to the platform.**

**Must show:** what is packaged in a container; what the serverless platform manages; physical infrastructure still exists; coexistence is possible.

**Must not imply:** container equals VM; serverless has no servers; the approaches are mutually exclusive; either approach guarantees security or lower cost.

**Omit:** Docker/Kubernetes logos, command lines, YAML, cloud vendor brands, architecture deep dives, pricing charts, orchestration details.

**Density intention:** A clear comparison with one shared application example. Avoid a technology catalogue.

## Companion reader page

Expand container image/runtime/host at a conceptual level; compare containers with VMs briefly; explain serverless execution and provider/customer responsibilities; discuss fit and trade-offs without prescribing one universal choice. Link to DNAI-016, DNAI-023, DNAI-024 and DNAI-026.

## Review and approval

- Teaching text: Approved for evaluation pilot.
- Architecture and boundary review: Reviewed against DNAI-016, DNAI-020, DNAI-023, DNAI-024 and DNAI-026; scope and hand-off accepted.
- Visual brief: Approved for evaluation pilot; composition refined to distinguish packaging from infrastructure abstraction without implying mutual exclusivity.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-025`.
- Image: v01 uploaded to `assets/` by the author; treated as author-approved artwork under the repository approval rule.
- Reader page: Created at `pages/025_containers-and-serverless-computing.md` and linked to the visual note.
- Author approval: Editorial approval recorded 27 December 2026.

## Visual review — uploaded v01

- Visual QA: Pass. The series label and topic ID are correct; the container clearly packages the application and dependencies above a runtime/host; the serverless platform is shown managing execution infrastructure; the coexistence relationship is explicit without claiming all serverless workloads are containers.
- The image preserves the central distinction and uses a clear, readable comparison with the approved hand-drawn identity.
- No blocking accuracy, hierarchy, legibility or spelling issue observed.

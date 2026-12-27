---
topic_id: FND-25
title: "Containers and Serverless Computing"
page_status: published
visual_status: author-approved
image: ../assets/containers-and-serverless-computing-v01.png
blueprint: ../topics/FND-25-containers-and-serverless-computing.md
teaching_status: author-approved
visual_brief_status: author-approved
---

# FND-25 — Containers and Serverless Computing

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Containers and Serverless Computing — approved visual note](../assets/containers-and-serverless-computing-v01.png)

Containers and serverless computing are two ways to change how software is packaged and run. They address different questions: a container packages an application with the dependencies it needs; a serverless platform manages much of the infrastructure used to execute code.

## Containers package an application environment

A **container** packages an application with its required libraries and dependencies so it can run in a consistent, isolated environment. Containers generally share the host operating system's kernel, unlike a virtual machine, which typically provides its own guest operating-system environment.

The package helps reduce differences between development, testing and production. It does not remove the need for a host, runtime, security controls or operational management.

## Serverless shifts infrastructure management to the platform

With **serverless computing**, a provider manages much of the server provisioning and capacity management. Developers focus on code or application logic, while the platform provides the execution environment in response to requests, schedules or events.

“Serverless” does not mean there are no servers. Physical infrastructure still exists; the difference is that users do not manage it in the traditional way. Services vary: some run short-lived functions, while others support broader application or container-based workloads.

## Two different questions, not competing opposites

- **Containers ask:** How can we package an application and its dependencies so it runs consistently?
- **Serverless asks:** How much of the execution infrastructure should the platform manage for us?

They can coexist. A managed platform may run containerised workloads while taking responsibility for much of the infrastructure. The right choice depends on the workload, required control, execution pattern, cost and operational capacity.

Neither approach guarantees security, portability, lower cost or unlimited scaling. Each introduces its own constraints and responsibilities.

[Read the approved teaching blueprint](../topics/FND-25-containers-and-serverless-computing.md).

---

[Part 2 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Previous concept: FND-24 — Cloud Computing](../topics/FND-24-cloud-computing.md) | [Next concept: FND-26 — Identity, Authentication and Authorisation](../topics/FND-26-identity-authentication-and-authorisation.md)

---
part_id: 2
part_title: "Understanding computers and software"
page_type: part-recap
page_status: editorial-draft
concept_range: DNAI-013–DNAI-026
---

# Part 2 Recap — From Digital Representation to Computing Systems

The central lesson of this Part is that **computers combine digital representations, physical resources and software instructions to perform useful work**. When capabilities are spread across connected systems, communication rules, managed resources and access controls become part of the picture.

## Reconstruct the mental model

- **Digital representation:** information is represented through patterns of bits. A bit has one of two conventional values; bits are grouped into bytes and interpreted according to agreed rules. A bit pattern does not carry its meaning by itself.
- **The computer as a working system:** hardware provides processing, memory, storage, input and output. Working memory holds information needed during a task; persistent storage keeps information for later. These roles complement one another.
- **Software execution:** an operating system manages resources and provides services. A program is a set of instructions; a process is a running instance. Programming languages let people express computations, while language implementations and runtime components prepare and support execution.
- **Procedures and organisation:** an algorithm describes a precise procedure for a task. A data structure organises the information used by a procedure. The choice of structure affects which operations are natural or costly; neither replaces the other.
- **Software capabilities:** applications organise software around tasks for users. Services make capabilities available to users or other software. Their internal components may be more extensive than a single screen or program.
- **Communication and distribution:** networks connect devices; protocols define shared communication rules. An interface defines an interaction boundary, and an API is an interface for software. A distributed system coordinates components across computers, where delay and partial failure are real possibilities.
- **Provisioning and execution abstractions:** cloud computing changes how computing resources are obtained and managed; it does not make the underlying infrastructure disappear. Containers package applications with dependencies. Serverless platforms manage much of the server provisioning and capacity. These approaches can coexist.
- **Access decisions:** an actor claims an identity, authentication checks that claim, and authorisation determines permitted actions. Least privilege limits access to what is needed.

## Distinctions worth keeping clear

| Do not confuse | Remember |
|---|---|
| Bit and byte | A bit is one binary digit; a byte is a group of eight bits. |
| Memory and storage | Memory is working space; storage retains information for later. |
| Program and process | A program is instructions; a process is a running instance. |
| Programming language and algorithm | A language expresses instructions; an algorithm describes a procedure for solving a problem. |
| Algorithm and data structure | A procedure describes what steps to take; a structure organises the data those steps use. |
| Application and service | An application supports user tasks; a service provides a capability through an interaction. These roles can overlap. |
| Internet and web | The internet connects networks; the World Wide Web is one system that uses it. |
| Protocol and API | A protocol defines communication rules; an API defines operations and expectations at a software interaction boundary. |
| Distributed system and cloud | Distribution describes cooperating components across computers; cloud describes a way of obtaining computing resources and capabilities. |
| Container and serverless | A container packages an application environment; serverless shifts much infrastructure management to a platform. They are not opposites. |
| Identification, authentication and authorisation | State a claimed identity; verify the claim; decide what actions are permitted. |

## What you should now be able to do

You should be able to explain, at a high level, how a computer represents and processes digital information; how software runs with the help of an operating system; how algorithms use organised data; and how applications and services communicate across networks.

You should also be able to reason about the trade-offs introduced by distributed systems and managed computing platforms, and explain why identity and permissions matter whenever a system grants access.

## Limits to remember

These are foundational mental models, not complete descriptions of every computer or software platform. Hardware architectures differ; language implementations can combine compilation and interpretation; cloud services vary in what they manage; and distributed systems do not become reliable simply because they have multiple components. Authentication does not make every later action safe, and a valid identity does not automatically imply permission.

## The next step

Part 3 applies these computing foundations to data itself. It explores how data is stored in files and databases, modelled, queried, ingested, transformed and processed in batch or streaming systems—and how pipelines and data platforms are tested, deployed and operated.

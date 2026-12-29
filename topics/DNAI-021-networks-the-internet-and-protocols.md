# DNAI-021 — Networks, the Internet and Protocols

**Part:** 2 — Understanding computers and software  
**Position:** Concept 21  
**Prerequisites:** DNAI-013 — Bits, Bytes and Binary; DNAI-020 — Software, Applications and Services  
**Previous concept:** DNAI-020 — Software, Applications and Services  
**Next concept:** DNAI-022 — APIs and Interfaces  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-021`  
**Planned image:** `assets/networks-the-internet-and-protocols-v01.png`  
**Status:** Teaching text and visual brief author-approved after integrated Pass 7 review. Eligible for isolated evaluation-pilot generation; image not generated; book-wide production release remains pending.

## Purpose

Explain how computers and other devices communicate over networks, introduce the internet as a global network of interconnected networks, and show why communication requires shared protocols. Distinguish the internet from the World Wide Web without teaching network engineering.

## Teaching responsibility

- **Teaching shape:** Foundational with a process/system example.
- **Why this concept needs its own page:** DNAI-020 introduces software capabilities. This page explains the communication infrastructure and shared rules that let devices exchange information.
- **Central idea:** A network connects devices so they can exchange data; protocols provide agreed rules that make that exchange understandable.
- **Beginner explanation:** When one device requests a webpage or sends a message, information travels through connected networks. The devices and software need shared rules about how to address, format, send and interpret the communication.
- **Why it matters:** Networks make remote applications, online services, collaboration and distributed computing possible.

## Core teaching

### What is a network?

A **computer network** is a group of connected devices that can exchange data. Connections may use wired or wireless technologies. A network can be small, such as devices in a home, or large, connecting organisations and service providers.

A device may communicate directly with another device on a local network, or data may pass through several network devices and networks before reaching its destination.

### The internet connects networks

The **internet** is a global system of interconnected networks that use a shared family of communication protocols. It is infrastructure that allows many independent networks and devices to communicate.

The **World Wide Web** is one major system of information and services that uses the internet. Email, file transfer, voice/video communication and many other services also use the internet. The web and the internet are related, but they are not the same thing.

### Protocols are shared communication rules

A **protocol** defines agreed rules for communication: how participants identify one another, how messages are structured, how information is exchanged and how errors or delivery are handled.

Use familiar names only as examples:
- **IP** helps address and route data between networks.
- **TCP** provides a reliable, ordered byte stream between communicating endpoints.
- **HTTP** defines request-and-response communication commonly used by the web.
- **DNS** helps translate human-friendly domain names into network addresses.

Do not teach protocol headers, port numbers, packet formats or the full protocol stack. The point is that different protocols solve different parts of communication.

### Data travels through a path

A request from a device may be broken into smaller units for transmission and travel through multiple network links. The receiving system reassembles or interprets the communication according to the relevant protocols. The route and timing can vary; communication is not necessarily one direct cable between two devices.

## Essential limits and common confusion

- The **internet** is the interconnected network infrastructure; the **web** is one service ecosystem that uses it.
- A **network** is not necessarily the internet; private and local networks exist.
- A **protocol** is an agreed communication rule, not a physical cable or a particular application.
- Do not imply every message follows the same path or arrives instantly.
- Do not teach the OSI model, subnetting, routing algorithms, packet headers, wireless standards or network configuration.
- Do not conflate IP addressing, domain names and URLs.
- Do not imply TCP is used by every internet application; other transport protocols exist.
- Do not teach APIs here; DNAI-022 explains the software interface, while this page explains communication between systems.

## Boundaries and coherence

**This page teaches:** networks, interconnected networks, the internet, protocols and a simple request/response journey; internet versus web.

**It does not teach:** API design, endpoint contracts, application architecture, distributed-system consistency or failure handling, cloud networking, network security, protocol implementation.

**Earlier ideas it relies on:** bits represent data; applications and services provide capabilities that may need to communicate.

**Later ideas it prepares for:** APIs define how software requests capabilities; distributed systems rely on network communication; cloud services are accessed over networks.

**Related distinctions:**
- **DNAI-020 — Software, Applications and Services:** what capabilities software provides.
- **DNAI-022 — APIs and Interfaces:** how software components define interactions.
- **DNAI-023 — Distributed Systems and Failure:** how multi-computer components coordinate and cope with partial failures.
- **DNAI-024 — Cloud Computing:** how computing resources are provided and accessed as services.

**Sequence check:** software capabilities come first; networks provide communication; APIs then explain the software-level contract used across those connections.

## Approved visual brief — evaluation pilot

**One idea the image must teach:** Devices exchange data across connected networks by following shared protocols.

**Main visual:** A laptop requesting a photograph from a web service. Show the laptop on a small home network, a few interconnected network segments and a remote server/network. Show the request travelling out and the response returning. Add a small protocol layer label to communicate that shared rules govern the exchange.

**Natural reading path:** requesting device → local network → interconnected networks / internet → destination service → response returns.

**Essential labels:**
- **DEVICE**
- **NETWORK**
- **INTERNET = NETWORKS CONNECTED**
- **PROTOCOL = SHARED COMMUNICATION RULES**
- **REQUEST**
- **RESPONSE**
- **THE WEB USES THE INTERNET**

**Takeaway:** **Networks connect devices; protocols let them communicate.**

**Must show:** more than one network joined; a request and response; protocols as rules, not hardware; web as one use of the internet.

**Must not imply:** the web and internet are synonyms; a message always follows one fixed route; all devices connect directly; all internet traffic uses one protocol.

**Omit:** OSI stack, detailed packet anatomy, router configuration, IP address syntax, ports, cables catalogue, cybersecurity.

**Density intention:** One clear communication journey and a small distinction between internet and web. Avoid a technical network map.

## Companion reader page

Explain local versus wide-area networks at a high level, the internet's network-of-networks character, protocol roles and the web/internet distinction. Give short examples of IP, TCP, HTTP and DNS without protocol internals. Link to DNAI-020, DNAI-022, DNAI-023 and DNAI-024.

## Integrated review — Pass 7

- Teaching text: Author-approved after integrated Part 2 review.
- Architecture, prerequisites, boundaries and sequence: Passed; no Part 2 topic additions, removals or reordering required.
- Visual brief: Author-approved for an isolated evaluation pilot.
- Part 2 series label: Confirmed — `COMPUTERS & SOFTWARE • DNAI-021`.
- Image: Not generated; no production asset exists. Individual evaluation-pilot eligibility does not release book-wide production.
- Reader page: To be created when an approved visual note is uploaded.
- Editorial approval date: 27 December 2026.

## Pass 7 integrated review notes

The topic was reviewed as part of the complete DNAI-019–DNAI-026 sequence. Its teaching responsibility, prerequisite assumptions, adjacent-topic boundary, example and visual composition were found coherent with the Part 2 learning journey. No architecture change is required.

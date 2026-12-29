---
topic_id: DNAI-044
title: "Data Architecture"
page_status: published
visual_status: author-approved
image: ../assets/data-architecture-v01.png
blueprint: ../topics/DNAI-044-data-architecture.md
---

# DNAI-044 — Data Architecture

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![DNAI-044 — Data Architecture](../assets/data-architecture-v01.png)

**Data architecture** is the deliberate arrangement of the data capabilities, systems, flows and decisions an organisation needs to create, move, store, understand, govern and use data.

It is broader than a diagram or a technology stack. A diagram is useful when it makes the important relationships and choices visible: where information comes from, how it moves, what gives it shared meaning, where it is stored, who can use it and what controls apply.

## Connect organisational needs to data

Architecture begins with a purpose. A business may need to understand customers, manage orders, forecast demand or meet reporting obligations. Those needs shape the data capabilities and design choices required.

A useful architecture view connects several concerns:

- **Sources and domains:** where data originates and which business areas create or own it.
- **Data and flows:** how information is collected, combined, transformed and exchanged.
- **Platforms and capabilities:** where data is stored, processed, governed and made available.
- **Consumers:** the people, reports, applications and services that use the data.
- **Shared controls:** quality, security, standards and operational responsibilities that apply across the environment.

These are connected parts of a system, not necessarily five sequential stages. Data may move between several systems, be used by multiple consumers and return as feedback that changes business needs or design choices.

## Example: a retailer's view of orders and inventory

A retailer wants a trusted view of orders, customers and available stock.

The operational order system records purchases. Inventory systems hold stock information. Customer data may come from several channels. The architecture describes how these sources are connected, how common meanings are maintained, how data is moved and stored, and how reports or applications receive information.

It also makes decisions visible: which system is authoritative for a particular fact, how often information is refreshed, who may access it, what quality checks apply and how failures are handled. The architecture is valuable because it explains how the parts work together—not because each box represents a particular product.

## Architecture is a set of decisions that evolves

There is no single architecture that suits every organisation. Choices depend on business goals, existing systems, scale, cost, reliability, security, interoperability and the organisation's ability to operate what it builds.

A diagram alone does not make a system coherent. The people responsible must understand its assumptions, trade-offs and dependencies, and revisit them as needs change. Architecture is therefore an evolving set of decisions, not a one-time drawing.

**Data modelling** describes the structure and meaning of data within a particular area. **Data architecture** places models, systems, platforms, people and controls in a wider view. Governance and data ownership are important parts of architecture, but they are not the whole of it.

The next concept moves from this system-wide view to the business domains that create and use data, and the responsibilities they hold.

**Remember:** Data architecture connects organisational needs to data capabilities, flows, consumers and shared controls through deliberate design decisions.

---

[Part 4 overview](../parts/part-04-overview.md) | [Part 4 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

Previous concept: DNAI-043 — Deploying and Operating Data Systems (reader page not yet published) · Next concept: DNAI-045 — Data Domains and Ownership (reader page not yet published)

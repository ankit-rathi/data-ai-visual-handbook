# FND-03 — Entities, Attributes and Relationships

**Part:** 1 — Understanding the world and data  
**Position:** Concept 3  
**Planned image:** assets/pages/entities-attributes-and-relationships-v01.png  
**Status:** Visual note author-approved by manual upload to `assets/pages/entities-attributes-and-relationships-v01.png`.

## Purpose

Give the reader a simple way to think about the things that exist in a situation, the characteristics we can describe about them, and the ways they are connected. This page prepares the reader to understand what data can describe.

## Core teaching

- **Entity:** a distinct thing or concept we want to recognise or talk about.
- **Attribute:** a characteristic or property of an entity.
- **Relationship:** a connection or association between entities.

An entity can be a person, place, object, organisation or an abstract concept that matters in a particular context. An attribute describes an entity; a relationship connects one entity to another.

These are roles in a description, not permanent labels attached to things. What counts as an entity depends on the question and the level of detail.

## Simple running example

Use a small library scene:

- Entities: **Reader**, **Book** and **Library**.
- Attributes: a reader has a name; a book has a title; a library has a location.
- Relationships: a reader borrows a book; a book belongs to a library.

Make the visual distinction obvious:
- Draw each entity as a recognisable thing.
- Place a few attributes beside the entity they describe.
- Connect entities with labelled relationship lines.

Use only a few attributes and connections. The purpose is to establish the mental model, not to design a database.

## Why it matters

When we describe the world, we need to know what we are talking about, which characteristics matter, and how different things are connected. This way of thinking helps organise descriptions consistently and later supports data modelling and database design.

## Important boundaries

This page introduces the three ideas only.

Do not teach:
- Database tables, rows, columns, primary keys or foreign keys.
- Entity-relationship diagrams as a formal notation.
- Object-oriented programming classes or objects.
- Data modelling methods, normalisation or schemas.
- Data types, data recording, metadata or information.

Do not imply:
- An entity must be a physical object; concepts and events can also be treated as entities in suitable contexts.
- Every attribute uniquely identifies an entity.
- A relationship is necessarily one-to-one or permanent.
- The same thing cannot be described at different levels of detail.

## Suggested page structure

Use one coherent library illustration:
1. Show a reader, a book and a library as the three main entities.
2. Add two or three simple attributes near the relevant entity.
3. Draw labelled connections: **borrows** and **belongs to**.
4. Include a tiny visual key: **Thing → characteristic; thing ↔ connection**.
5. Let the picture explain the idea; keep text brief.

Avoid a formal database diagram or a dense grid of labels.

## Suggested wording

- **Entity:** A distinct thing or concept we want to describe.
- **Attribute:** A characteristic of an entity.
- **Relationship:** A connection between entities.

Central takeaway:

**Entities are the things; attributes describe them; relationships connect them.**

## What the reader should remember

To describe a situation clearly, identify the things involved, the characteristics that matter and the connections between those things.

## Review gates before image generation

- [ ] Entity, attribute and relationship are clearly distinguished.
- [ ] The library example demonstrates all three.
- [ ] Attributes are attached to the correct entities.
- [ ] Relationship labels describe connections between entities.
- [ ] No database or formal modelling concepts are taught.
- [ ] The page is understandable to a complete beginner.
- [x] Author approval recorded by manual upload of the correctly named final PNG.

## Image generation

Manual upload of the correctly named PNG to `assets/pages/` is treated as author approval. Do not regenerate an uploaded visual note unless the author requests a revision.

- **Filename:** entities-attributes-and-relationships-v01.png
- **Path:** assets/pages/entities-attributes-and-relationships-v01.png
- **Format:** PNG, landscape, exactly 16:9.

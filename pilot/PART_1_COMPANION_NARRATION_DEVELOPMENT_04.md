# Pass 04 — Part 1 Companion Narration Development

**Date:** 2 January 2027  
**Status:** Complete — author-approved narration integrated into all sixteen canonical reader pages  
**Scope:** 12 concept reader pages + 4 Part 1 sequence reader pages  
**Canonical integration:** Completed after explicit author approval; integrated into the existing `pages/` and `book-pages/` Markdown files  
**Branch:** `main`

## 1. Outcome

This pass developed one complete narration for each of the sixteen reader-facing pages in the Part 1 reading journey. It uses the operational editorial standard, the locked learning architecture, the twelve topic blueprints, the existing reader-page copy, the historical Pass 06 draft package and the author-approved Part 1 overview/recap source documents.

The two representative prototypes are retained as the starting copy:
- **DNAI-001 — Reality, Events and Observations:** the author-approved garden/rain explanation.
- **DNAI-008 — Data Types, Values and Units:** the author-approved plant-height explanation, including the distinction between physical units and other kinds of values.

The remaining ten concept narrations are selectively refined from the strongest existing explanations. This is not a wholesale rewrite: established accurate wording is retained where it already serves the beginner, while transitions, boundaries, qualifications and paragraph flow are improved where useful.

The four sequence pages have distinct jobs:
1. **Nine-Part Journey:** orient the reader in the complete book.
2. **Part 1 Coverage Map:** explain the four movements and the reader promise for this Part.
3. **Part 1 Recap:** reconstruct the mental model and reinforce distinctions.
4. **Part 2 Preview:** hand off from what data means to how computers represent and process it.

The author-approved `parts/part-01-overview.md` and `parts/part-01-recap.md` are treated as authoritative source inputs, not as additional reader pages to duplicate. The coverage map is not a second overview, and the reader recap is not a verbatim copy of the source recap.

## 2. Editorial decisions

- Keep the reader's learning journey in the locked four movements: world (001–003); records and meaning (004–007); values and expression (008–009); organisation and shared interpretation (010–012).
- Preserve concept boundaries: information for a question/purpose (005) versus context shaping interpretation (006); context and evidence versus knowledge (007); type/value/unit (008) versus representation/format/encoding (009); expression versus organisation (010); metadata (011) versus schema/semantics/vocabulary (012).
- Use the plant/garden thread where it helps continuity, but retain the library example for entities and the transaction record for data/information. A single forced story would be less natural and could obscure the concept.
- Avoid introducing computer implementation mechanics before Part 2.
- Preserve important limits: records are selective; observations may be incomplete; interpretation is not proof; experience is not certainty; metadata and structure do not guarantee truth or quality.
- No uniform word count is imposed on the four sequence pages. Concept narration length remains proportionate to teaching need.
- No artwork, page status, selected asset, blueprint or canonical reader page is changed in this pass.

## 3. Proposed copy — twelve concept pages

The text below is the complete proposed companion explanation for each existing concept reader page. Existing frontmatter, title, approved image embed and navigation footer remain untouched. The author may approve the whole batch or identify individual passages for revision.

---

## DNAI-001 — Reality, Events and Observations

**Reader job:** Help the reader distinguish the world that exists, what happens in it and what an observer notices—without implying that observation creates reality or is complete.

Imagine two people standing in the same garden while it rains. One notices raindrops on a leaf. The other hears the rain hitting the roof. They are experiencing the same situation, but each is paying attention to a different part of it.

This helps us separate three connected ideas. **Reality** is the world as it exists, whether or not anyone notices it. An **event** is something that happens or changes in that world. An **observation** is an aspect of a thing, condition or event that someone notices.

An observation gives us a view of reality, not the whole of it. What we notice depends partly on where we are, what we pay attention to and what we are able to sense. We may also overlook something or misunderstand what we notice. Two people can therefore make different observations of the same situation without the underlying world being different.

Why begin here? Because any description of the world is selective. Before asking what someone has noticed, we should remember that the situation itself is larger than any one person's view of it.

**Remember:** Reality is what exists; events happen within it; observations are the parts someone notices.

**Optional transition:** Next, we look at how noticing something differs from measuring it.

**Editorial note:** This is the author-approved Pass 03 prototype copy, retained as the starting narration for this page.

---

## DNAI-002 — Observation and Measurement

**Reader job:** Explain how noticing differs from determining a value for a particular attribute.

An observation is something we notice about the world. A measurement goes further: it determines or estimates the value of a particular attribute by using a defined method and, where relevant, a unit.

Imagine a gardener looking at two plants. The gardener may observe that one appears taller than the other. If the gardener uses a ruler and the same method to determine each plant's height, the observation becomes more specific: one plant is 24 cm tall.

The difference is not that one observation is useful and the other is not. A gardener can notice that a leaf looks yellow, that soil feels damp or that a plant smells unusual without turning those observations into numbers. These are qualitative observations. A measurement is useful when a defined quantity can help answer the question being asked.

A measurement also depends on what attribute is chosen, how it is measured and which unit is used. A number without that information can be misleading. Using a method does not make a result perfect: measurements can still be affected by limitations or error.

**Remember:** Measurement is one way to make an observation more specific and comparable—not a replacement for every kind of observation.

**Boundary / bridge:** Measurements and other descriptions refer to things and their characteristics. The next page gives us a way to identify those things and the connections between them.

---

## DNAI-003 — Entities, Attributes and Relationships

**Reader job:** Introduce a simple vocabulary for describing things, their characteristics and their connections.

When we describe a situation, three questions help us organise what matters: **What things are we talking about? What characteristics describe them? How are they connected?**

An **entity** is a distinct thing or concept we want to recognise or describe. An **attribute** is a characteristic or property of an entity. A **relationship** is a connection or association between entities.

Consider a small library. A reader, a book and the library are entities. A reader has a name; a book has a title; a library has a location. A reader borrows a book, and a book belongs to a library. The attributes describe individual entities; the relationships connect them.

These roles depend on the question and the level of detail. An entity does not have to be a physical object: an organisation or an abstract concept can also be treated as an entity when it matters to the description. An attribute does not necessarily identify an entity uniquely, and relationships are not always permanent or one-to-one.

This way of thinking helps us describe a situation without mixing up the things involved, the properties we notice and the connections between them. It will later support more formal ways of organising data, but we do not need to design a database to understand the distinction.

**Remember:** Entities are the things; attributes describe them; relationships connect them.

**Boundary / bridge:** Once we know what we want to describe, selected details can be recorded. That is where data enters the story.

---

## DNAI-004 — Data

**Reader job:** Establish data as recorded representation, not the reality it represents.

Data are recorded representations of values, observations, events or states. Recording allows selected details to be kept, checked, shared and revisited after the original moment has passed.

A record might preserve a value such as 32°C, an observation such as “Sky is cloudy”, an event such as “Purchase made”, or a state such as “Status = Completed”. These are different kinds of things, but each can be represented in a record.

Imagine a transaction record containing an identifier, customer reference, amount, currency, city, time and status. The record preserves selected details about a transaction. It is not the transaction itself, and it does not reveal everything about the people or circumstances involved.

Data do not have to be raw, meaningless or unstructured. A record may already be labelled, organised, checked or transformed. The important point is that it represents something. The choices made when recording determine which aspects are preserved and which are left out.

This is why a record should never be mistaken for the whole situation. It can be useful and carefully prepared while still being incomplete.

**Remember:** Data are what we record about the world—not the world itself.

**Boundary / bridge:** A record contains represented details. The next page asks what we can understand from those details when we interpret them for a particular question.

---

## DNAI-005 — Information

**Reader job:** Explain information as data interpreted in context to address a question or purpose.

A record contains representations of selected details. To make sense of them, we need to interpret what the values mean and consider the question we are trying to answer. **Information is data interpreted in context to address a question or purpose.**

Imagine a transaction record that includes an amount of ₹25,000, a city of Delhi, a time of 10:35 AM and a status of Completed. If we ask, “What transaction was recorded as completed in Delhi?”, we can use those fields to say: “A transaction of ₹25,000 was recorded as completed in Delhi.”

That answer is an interpretation of the record. It does not tell us why the transaction happened, whether it was unusual or what the customer intended. Those claims would need additional information and evidence.

The same record may help answer different questions. Which fields matter depends on the purpose, and we must stay within what the record supports. If a field is unclear, its meaning or the circumstances in which it was recorded may need to be checked.

Context helps us interpret a record; evidence supports or weakens a claim. An interpretation can be useful without being complete or certain.

**Remember:** Information is not simply more data; it is meaning drawn from data for a purpose.

**Boundary / bridge:** The next page looks more closely at context itself: the surrounding circumstances that help us decide what a word, symbol or value means.

---

## DNAI-006 — Context and Meaning

**Reader job:** Explain how surrounding circumstances help determine what an expression signifies, without repeating the full data-to-information lesson.

Context is the relevant situation surrounding something. Meaning is what a word, symbol, observation or piece of data signifies in that situation.

Consider the word **bank**. Beside a river, it refers to the land alongside the water. On a town street, beside a cash machine, it may refer to a financial institution. The letters are the same, but the surrounding scene helps us understand which meaning is intended.

The same issue appears with values. The number “12” might represent twelve people on an attendance list or an hour position on a clock. The characters alone do not tell us what is being described. We need to know where the value appears and what it refers to.

Context narrows the possible interpretations, but it does not give us permission to invent facts. Sometimes more than one interpretation remains possible. We may need clarification or additional evidence before deciding which one is correct.

Without context, we can misread a message, misunderstand a measurement or draw an unsupported conclusion from data. Recognising the surrounding circumstances helps us ask better questions about what a representation means.

**Remember:** Context is the surrounding frame; meaning is what we understand within it.

**Boundary / bridge:** Context helps interpretation, but understanding develops further when we connect information with evidence, experience and what we already know. That is the focus of knowledge.

---

## DNAI-007 — Knowledge

**Reader job:** Explain knowledge as organised understanding developed by connecting information with evidence, experience and prior understanding.

Knowledge is an organised understanding of something. It develops when we interpret information and relate it to evidence, experience and what we already understand. It is more than simply collecting facts or possessing information.

Imagine a gardener learning how to care for a particular plant. A note says that the soil is dry and the leaves are drooping. The gardener checks the soil, recalls how this plant has responded before and considers the recent weather. By connecting these things, the gardener develops a practical understanding: this plant tends to need soil kept lightly moist, but not waterlogged.

That understanding is useful, but it is not a universal rule for every plant. It is based on the evidence and experience available for this plant. If the conditions change or new evidence appears, the gardener may need to revise the explanation.

Knowledge can be explicit, such as an explanation in a guide, or practical, such as know-how developed through experience. These forms can overlap. Experience can also be limited or misleading, so confidence alone does not prove that an idea is correct.

Learning, reflection, practice, testing and correction all help understanding develop.

**Remember:** Knowledge is not just having information; it is understanding how it fits and when it applies.

**Boundary / bridge:** With this first progression complete, we now turn to the values that data can contain and the ways those values are expressed.

---

## DNAI-008 — Data Types, Values and Units

**Reader job:** Make type, value and unit distinct through one measured example, then show why not all values are measurements.

Consider a plant that is **24 centimetres tall**. The measurement contains three parts that answer different questions.

- **Type — Number:** What kind of value is it?
- **Value — 24:** Which particular value was recorded?
- **Unit — centimetres (cm):** In what unit is the measured length expressed?

The type tells us what kind of value we are dealing with. The value is the particular content. The unit gives a shared reference for expressing a measured quantity. A unit is important because a number alone may not tell us what has been measured.

For example, **24 cm** and **0.24 m** express the same length in different units. But **24 cm** and **24 m** do not describe the same length. Changing the unit changes how the quantity is expressed, not the length itself.

Not every value is a physical measurement. “Maple” is text, and “true” is a Boolean value. A date identifies a calendar day. A number may also be a count, score or identifier rather than a measured quantity. These values do not need units such as centimetres or kilograms.

Values can look alike but still be different kinds of thing. Numeric **24** and text **“24”** may appear identical on a page, but one is a number and the other is text. Different technologies may classify values in different ways, so these examples are common categories, not a universal type system.

**Remember:** Type tells us what kind; value tells us which one; unit tells us how a measured quantity is expressed.

**Optional transition:** Next, we look at how values and other content are represented and expressed.

**Editorial note:** This is the author-approved Pass 03 prototype copy, retained as the starting narration for this page.

---

## DNAI-009 — Representation, Formats and Encoding

**Reader job:** Distinguish the content being expressed from its representation, format conventions and encoding rules.

The same content can often be expressed in more than one way. Imagine recording a garden check on 26 December 2026. The date could be written as **26 Dec 2026** or **2026-12-26**. Both can refer to the same calendar date, but they use different conventions. The second follows the year-month-day form used by ISO 8601 for calendar dates.

Three related ideas help us think about this:

- **Representation** is the form used to express or depict something, such as words, numbers or symbols.
- **Format** is the arrangement and conventions that govern how represented content is organised.
- **Encoding** is a set of rules that maps information or symbols into a particular representation so they can be expressed and interpreted consistently.

The distinctions are useful, although technical fields sometimes use these terms in overlapping ways. Ask: How is it expressed? What conventions organise it? What mapping rules are used?

A date such as **03/04/2026** can be ambiguous: depending on the convention, it may mean 3 April or March 4. The characters alone do not settle the question. People and systems need to share or identify the convention.

A format or encoding does not make the represented content identical to the thing itself. Nor does a file extension alone prove that a file follows a particular format.

**Remember:** The same content can be represented in different ways; shared conventions help us interpret it correctly.

**Boundary / bridge:** This page introduces expression, not the internal workings of digital encoding. Part 2 explores bits and bytes; the next page in this Part looks at how data is organised.

---

## DNAI-010 — Structured, Semi-Structured and Unstructured Data

**Reader job:** Explain the broad categories of data organisation without equating structure with quality or meaning.

Data about the same subject can be organised in different ways. Imagine recording details about a Maple plant.

A **structured** record might place Plant, Height, Unit and Condition in consistent table fields. A **semi-structured** record might use labels or keys to identify those values, even if every record does not follow one rigid table. An **unstructured** record might describe the plant in a free-form note or show it in a photograph.

The key difference is how explicitly the organisation is defined. Structured data often has predictable fields and relationships. Semi-structured data includes clues—such as labels, keys or tags—that help identify its parts. Unstructured data does not follow a predefined model of fields and records in the same way.

Unstructured does not mean meaningless or impossible to analyse. A photograph can contain rich information, and a paragraph can be understood by a person or processed by software. It simply is not organised into one consistent set of predefined fields in the same way.

These are broad categories, not rigid boxes. A real resource or system can combine characteristics of more than one. Nor does structure guarantee quality: a carefully arranged table can still contain incorrect values.

The organisation chosen affects how easily people and software can find, combine, validate and analyse particular details.

**Remember:** These categories describe how data is organised, not whether it is useful or trustworthy.

**Boundary / bridge:** The next page considers descriptive details that help us identify and understand a data resource.

---

## DNAI-011 — Metadata

**Reader job:** Explain metadata as information describing a data item or resource, and qualify what it can and cannot establish.

Imagine finding a photograph of a Maple plant. The image shows the plant, but descriptive details can help us identify it and understand its background. A title, capture date, location, creator or description are examples of **metadata**: information that describes other data or a data resource.

For example, the photograph might be labelled “Maple by the garden path”, captured on 26 December 2026, in the North garden, by the Garden team. These details help someone recognise the image and decide whether it is relevant. They do not replace the photograph itself.

Metadata can describe many kinds of resources: photographs, documents, files, datasets, tables and reports. Depending on the purpose, it may help people find a resource, understand what it contains, identify who is responsible for it or learn when it was created or updated.

Metadata does not always sit in a separate label. It may be embedded in a file, stored alongside the content or maintained in another system. Some details are supplied by people; others are captured or generated by software.

It is important to check metadata rather than assume it is correct. It can be incomplete, outdated or mistaken. A location field does not prove where a photograph was taken, and a creator field does not prove that its content is accurate.

**Remember:** Metadata helps us understand, find and use data by describing it.

**Boundary / bridge:** Descriptive details are not the same as agreements about the expected shape and meaning of data. The final concept introduces those agreements.

---

## DNAI-012 — Schemas, Semantics and Vocabularies

**Reader job:** Distinguish expected structure, intended meaning and shared terms, using a practical exchange between two teams.

When two teams exchange plant-care records, matching files or familiar field names are not enough. They need to understand the expected structure of the records, what the fields mean and which terms they use.

A **schema** describes the expected structure of data. It may specify fields, relationships, required values and permitted kinds of values. It answers: *What shape should this record have?*

**Semantics** concerns the meaning of the data and the concepts it represents. It answers: *What does each element actually mean?*

A **vocabulary** is a shared set of terms and their agreed meanings within a subject area or community. It answers: *Which words and labels are we using, and what do we mean by them?*

Imagine one team records `plant_name`, `height_cm` and `condition`, while another uses `species`, `height` and `health_status`. Some fields may refer to the same intended concepts, but the teams must check. Does “height” mean the same measurement? Does “condition” describe overall health or watering needs? Have both teams agreed what “Healthy” means?

A schema can make a record's structure predictable without guaranteeing that its meaning is understood correctly. Shared labels help, but similar words do not prove that two teams mean the same thing.

These agreements make exchange and interpretation clearer; they do not guarantee that the data is true, complete or high quality.

**Remember:** Schemas describe expected structure, semantics concerns meaning, and vocabularies help people use shared terms consistently.

**Boundary / bridge:** This completes Part 1's foundations. The recap brings the ideas together before Part 2 turns to the computers that represent, store and process digital information.

---

## 4. Proposed copy — four Part 1 sequence pages

These pages have different purposes from the twelve concept explanations. Their copy is intentionally shorter and should not be expanded to meet the concept narration planning range.

---

## BM-FRONT-10 — The Nine-Part Journey

**Reader job:** Orient the reader in the complete book and show why Part 1 is the starting point.

This book follows a journey from understanding the world and the data we create about it to understanding the systems and decisions built around data and AI.

We begin with the world itself: what exists, what happens and what people observe. From there, we explore how computers work with digital information, how data is collected and organised, and how people use it to learn and make decisions.

Later Parts introduce mathematics and statistics, machine learning, generative AI and systems that can use tools to carry out tasks. The journey also considers how these technologies should be designed and used responsibly, with attention to trust, safety, privacy and human oversight.

You do not need technical experience to begin. **Part 1 builds the language and mental models that help make the later topics understandable.** Each Part adds a new layer to the journey; the map is an orientation, not a promise that every topic can be reduced to a single straight line.

---

## BM-PART1-01 — Part 1: Understanding the World and Data

**Reader job:** Explain the four movements of this Part and the reader's intended learning outcome. This is the opening route map, not the end-of-Part synthesis.

Before we can work with data, we need to understand what it represents. Data does not begin as rows in a table or numbers on a screen. It begins with a world in which things exist, events happen and people notice particular aspects of what is happening.

This Part builds that understanding in four movements. First, we look at the world: what exists, what happens, how we observe and measure, and how we describe things and their relationships. Next, we explore how selected details are recorded as data and interpreted as information and knowledge. Then we look at the kinds of values data can contain and the ways those values are expressed. Finally, we examine how data is organised, described and given shared meaning.

Each movement builds on questions raised by the one before it. You do not need to know how a computer or database works yet. The goal is to understand the ideas that make data meaningful before exploring how technology handles it.

By the end, you should be able to explain what a record represents, what it leaves out, and why context, representation and shared definitions matter when people interpret data.

---

## BM-PART1-02 — Part 1 Recap: From the World to Meaningful Data

**Reader job:** Reconstruct the mental model and reinforce the distinctions most likely to be confused. This is a synthesis, not another contents page.

Look back at the journey through this Part. We began with a world that exists whether or not anyone observes it. Events happen in that world, and people notice selected aspects of them. Sometimes we measure an attribute using a defined method and unit. To describe a situation, we identify the things that matter, their characteristics and their relationships.

We then saw why selected details may be recorded as data. A record lets us revisit and share those details, but it is only a representation of what happened. When we interpret a record to answer a question, we create information. The interpretation must stay within what the record supports. Context helps us understand what a value or expression means, while knowledge develops as we connect information with evidence, experience and what we already understand.

We also learned to look carefully at how values are expressed and organised. Type, value and unit answer different questions. Representation, format and encoding describe related aspects of expression. Structured, semi-structured and unstructured data describe different ways of organising content.

Finally, metadata describes a resource; schemas describe expected structure; semantics concerns meaning; and vocabularies provide shared terms.

Carry these cautions forward: a record is not the whole world; a plausible interpretation is not proof; metadata can be wrong; and a well-structured record can still contain incorrect or unclear information.

The habit to keep is simple: **ask what is being represented, what has been selected, what it means in context, and what the available evidence really supports.**

---

## BM-PART1-03 — Part 2 Preview: Understanding Computers and Software

**Reader job:** Bridge from the meaning and organisation of data to the digital systems that work with it.

You now have a way to think about data before thinking about computers. You have seen that data represents selected aspects of the world, that values need to be interpreted carefully, and that shared structure and meaning help people understand records.

But how does a computer work with these representations? A computer cannot rely on human understanding alone. It needs ways to represent information digitally, keep it available and carry out operations on it.

That is the next step. **Part 2 — Understanding Computers and Software** moves from what data means to how computers work with digital information. We will explore bits and bytes, the parts of a computer, memory and storage, software and algorithms.

For now, keep one question in mind: **How can a machine represent and work with information that people want to preserve and use?**

---

## 5. Sequence and source reconciliation

| Reader page | Source relationship | Editorial decision |
|---|---|---|
| Nine-Part Journey | Historical Pass 06 series-map blueprint and current designed reader page | Keep the whole-book orientation. Do not turn it into a list of all concepts or duplicate the Part 1 map. |
| Part 1 Coverage Map | Author-approved `parts/part-01-overview.md`, current `book-pages/002` and locked four-movement architecture | Retain the four movements and reader promise. Use the overview as source, but do not duplicate its full section structure or turn the map into a recap. |
| Part 1 Recap | Author-approved `parts/part-01-recap.md`, current `book-pages/015` and the twelve concept boundaries | Retain the complete synthesis and core cautions. The reader-page narration is a companion to the recap visual, not a second standalone recap asset. |
| Part 2 Preview | Locked Part 1 → Part 2 hand-off in `KNOWLEDGE_ARCHITECTURE.md`, historical Pass 06 and current `book-pages/016` | Move from what data means to how computers represent, store and process it. Do not begin teaching bits, hardware or software here. |

The author-approved overview and recap remain unchanged. They are not additional pages in the sixteen-page review batch.

## 6. Quality review and known limits

### Completed in this pass

- All sixteen page purposes are explicit and distinct.
- The twelve concepts follow the locked sequence and preserve their blueprint scope.
- DNAI-001 and DNAI-008 use the author-approved prototype direction.
- The remaining concepts retain the strongest existing explanation where sound and avoid unnecessary rewriting.
- Examples are internally consistent: the plant height is 24 cm; 24 cm equals 0.24 m; the transaction interpretation does not infer intent or fraud; illustrative garden metadata is not presented as real-world evidence.
- The four sequence pages have distinct orientation, coverage, synthesis and transition roles.
- No new technical prerequisites, technology catalogues or implementation mechanics have been introduced.
- All sixteen approved narrations have now been integrated into their existing canonical reader pages. Each page records `narration_status: author-approved`.

### Limitations carried forward

**Artwork pixels were not available for direct inspection through the repository interface.** The proposed text has been compared with the approved image paths, the existing reader-page wording, the topic blueprints and the documented visual teaching responsibilities. This is not a pixel-level artwork–narration alignment approval. Pass 07 must inspect the actual PNGs and confirm that each narration complements rather than duplicates, contradicts or silently repairs its selected artwork.

The copy is now **author-approved and integrated**. Artwork–narration alignment is still not pixel-level approved; that is a separate visual validation gate for Pass 07.

## 7. Author approval and canonical integration

The author reviewed the complete Pass 04 report and explicitly authorised integration. The approved narration was inserted into all sixteen existing canonical reader pages: the twelve concept pages in `pages/` and the four sequence pages in `book-pages/`.

- The existing frontmatter, page titles, selected artwork embeds, table-of-contents links and previous/next navigation were preserved.
- Each page now carries `narration_status: author-approved`.
- Existing `page_status`, `visual_status`, `artwork_status`, artwork paths, selected image versions and topic blueprints were not changed.
- The approved Part overview and recap source documents were not duplicated or modified.
- No separate narration directory or duplicate reader pages were created.

This approval applies to the narration text. It does not certify artwork–narration alignment, print readiness or the page's overall publication status.

## 8. Next pass

**Pass 05 — Subject-Matter Expert Audit.** Audit the complete sixteen-page integrated, author-approved narration against the twelve canonical topic blueprints, locked learning architecture and the author-approved Part 1 source documents. Check definitions, technical precision, example validity, conceptual boundaries, unsupported implications and the Part 1 → Part 2 hand-off. Record any required corrections as proposals. Do not silently alter approved copy or blueprints; present substantive corrections for author decision.


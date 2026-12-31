# Part 1 — Facing Narration and Page Blueprint Drafts
## Pass 06 — Blueprint and Narration Development

**Book:** The Visual Handbook of Data & AI  
**Part:** Part 1 — Understanding the World and Data  
**Author:** Ankit Rathi  
**Brand:** FROM DATA TO DECISIONS  
**Status:** EDITORIAL DRAFT — author review required; not approved for publication  
**Prepared:** 31 December 2026  
**Governing inputs:** Part 1 Publication Charter; Knowledge Architecture; Pass 04 technical-accuracy audit; Pass 05 beginner-comprehension and teaching-depth audit.

---

## 1. Purpose and editorial status

This document develops the complementary narration layer for the twelve existing Part 1 concept notes and the explanatory copy for five distinct Part-level assets.

It is a **draft content package**, not an instruction to replace the current reader pages. Existing published pages, selected images, visual approvals and publication states remain untouched. The author should review the complete package before any draft is integrated into the publication.

The visual note should communicate the central mental model. Its companion narration should make the idea easier to understand by adding explanation, reasoning, context, qualifications and an example walkthrough. It should not simply translate labels on the image into sentences.

### Drafting principles

- Assume no prior coding, database, data-industry or AI knowledge.
- Use everyday English; introduce specialist terms only when they help.
- Explain an essential term close to where it is first needed.
- Prefer one main example per concept; do not add examples merely to increase length.
- Preserve the concept boundaries and transition contracts in `KNOWLEDGE_ARCHITECTURE.md`.
- Do not imply that observation is complete, records are reality, interpretation is proof, knowledge is certainty, or structure guarantees quality.
- Use variable depth according to the concept's difficulty. DNAI-008, 009 and 012 deliberately receive more explanation.
- Keep the nine-Part map, Part 1 map, recap and Part 2 preview distinct in purpose.
- Do not introduce computer implementation mechanics before Part 2.

### How to read this draft

Each concept unit contains:
1. **Reader job** — what the narration is intended to accomplish.
2. **Narration draft** — proposed copy for author review.
3. **Boundary / transition** — the idea to carry forward without teaching the next concept prematurely.

The Part-level units additionally include a concise content and visual blueprint. The visual notes and new Part-level artwork are not being generated in this pass.

---

# 2. Twelve concept-facing narrations

## DNAI-001 — Reality, Events and Observations

**Reader job:** Establish that the world is larger than any one person's account of it. Give the reader a simple distinction between what exists, what happens and what someone notices.

### Narration draft

Imagine standing in a garden while it is raining. The garden is there whether anyone is watching or not. Rain is falling, leaves are moving and water is collecting on the path. These things belong to what is happening in the world.

Now imagine two people looking at the same garden. One notices the raindrops on a leaf. The other hears the rain hitting the roof. They are in the same situation, but they notice different things.

This is the difference between **reality**, an **event** and an **observation**. Reality is the world as it exists. An event is something that happens or changes in that world. An observation is an aspect someone notices.

An observation gives us a view of reality, not the whole of it. Our attention, position and senses affect what we notice. We can also overlook something or misunderstand what we see. That does not mean the world itself changes to match our account.

This distinction matters because every description begins with selection. Before we can record or interpret anything, we should remember that what we notice is only part of a much larger situation.

**Keep in mind:** The world is not limited to what has been observed or written down.

**Boundary / transition:** Next, explore how noticing differs from measuring. Not every observation needs to become a number.

---

## DNAI-002 — Observation and Measurement

**Reader job:** Show that measurement is a defined way of determining a value for a chosen attribute, while preserving the value of qualitative observations.

### Narration draft

A gardener looks at two plants and says, “This one seems taller.” That is an observation. The gardener has noticed a difference, but has not yet determined how large the difference is.

Suppose the gardener wants to compare their heights. First, the gardener must decide what to measure: the plant's **height**, which is one of its characteristics, or attributes. Then the gardener uses a defined method—for example, measuring from the soil surface to the highest point with a ruler—and records the result with a unit.

The result might be 24 centimetres for one plant and 19 centimetres for the other. Now the comparison is more specific. We know which attribute was measured and how the values are expressed.

A measurement is not automatically perfect. The starting point may be chosen differently, the ruler may be difficult to read, or the plant may move. Using a consistent method and unit makes comparisons more meaningful, but it does not remove every possible error.

And not everything useful can or should be measured. Leaf colour, the smell of soil or the sound of rain can be observed without being reduced to a number. These observations can still help us understand a situation.

**Keep in mind:** Measurement is a method for determining a value for a chosen attribute; it is not a replacement for every kind of observation.

**Boundary / transition:** To organise descriptions of the world, we next need to identify the things being described, their characteristics and their connections.

---

## DNAI-003 — Entities, Attributes and Relationships

**Reader job:** Make the three building blocks tangible without assuming database or formal modelling knowledge.

### Narration draft

Suppose you are describing a small library. You might want to know which readers borrow which books, and which library owns each book. Before writing anything down, it helps to separate three questions.

First, **what are the things we want to describe?** A reader, a book and a library can each be treated as an entity. An entity is a distinct thing or concept that matters to the description. It does not have to be something you can touch; an organisation or an idea can also be an entity when the question calls for it.

Second, **what characteristics describe each thing?** A reader may have a name, a book may have a title, and a library may have a location. These characteristics are called attributes.

Third, **how are the things connected?** A reader borrows a book. A book belongs to a library. These connections are relationships.

An attribute describes one entity; a relationship connects entities. A book's title does not tell us which reader borrowed it. We need the relationship for that.

The choice of entities and attributes depends on what we are trying to understand. A description of a library for a visitor may need its address and opening hours. A description for a librarian may need different details.

**Keep in mind:** Ask what things matter, which characteristics describe them, and how they are connected.

**Boundary / transition:** Once we know what we want to describe, selected details can be recorded. That leads to the idea of data.

---

## DNAI-004 — Data

**Reader job:** Explain why data is a recorded representation and why every record is selective.

### Narration draft

Things happen, people notice them and measurements are made. But if we want to revisit those details later, we need some way to record them. A record might preserve a value, a description, an event or the state of something at a particular point.

For example, after a purchase, a record might contain an amount, a time, a location and a status. Those details can help someone remember what was recorded, share it with another person or check it later.

The record is not the purchase itself. It is a representation of selected details about that purchase. It may not tell us why the person bought something, what they were thinking or what else was happening at the time.

This is an important limitation. Whenever we create a record, we choose what to include. Other details are left out. Two records of the same event may therefore differ because they were created for different purposes.

In this book, we use **data** as a practical term for recorded representations of values, observations, events or states. Data may already be labelled, organised or changed from its original form. It is not necessarily a pile of untouched numbers.

Recording allows us to preserve and revisit selected details. It does not turn those details into the whole reality they represent.

**Keep in mind:** Data are recorded representations of selected aspects of the world—not the world itself.

**Boundary / transition:** A record becomes useful for a particular question when we interpret what its details tell us. That is the next idea: information.

---

## DNAI-005 — Information

**Reader job:** Walk the reader from a record to a bounded interpretation for a specific question, without overclaiming.

### Narration draft

A record can contain many details, but a question helps us decide which details matter.

Imagine a transaction record showing an amount of ₹25,000, a city of Delhi, a time of 10:35 AM and a status of Completed. If someone asks, “What transaction was recorded as completed in Delhi?”, we can use the relevant fields to answer:

**A transaction of ₹25,000 was recorded as completed in Delhi.**

The answer is an interpretation of the recorded details for that question. In this book, we use **information** to mean data interpreted in context to address a question or purpose.

Notice how carefully the answer is worded. The record says that the transaction was recorded as completed in Delhi. It does not tell us why it happened, whether the amount was unusual, whether the customer intended it or whether anything improper occurred.

Those would be different questions. They might require other records, comparisons, explanations or evidence. A statement can sound convincing and still go beyond what the available data supports.

The same record may help answer several questions. Each question directs our attention to different details, and each answer should stay within what those details can reasonably support.

**Keep in mind:** Information is not simply more data. It is an interpretation made for a purpose, and the strength of that interpretation depends on what the record actually supports.

**Boundary / transition:** The same word, value or record can be understood differently in different circumstances. Next, we look more closely at context and meaning.

---

## DNAI-006 — Context and Meaning

**Reader job:** Explain how circumstances help us interpret an expression or value, without treating context as proof.

### Narration draft

Imagine seeing the word **bank** on a sign. If the sign stands beside a river, you are likely to think of the land beside the water. If it stands on a town street beside cash machines, you are more likely to think of a financial institution.

The letters have not changed. The surrounding situation has changed, and that helps you understand the intended meaning. That surrounding situation is the **context**.

The same problem appears with data. A number such as **12** does not explain itself. On an attendance list, it might be the number of people present. On a clock face, it marks the twelve o'clock position. The number is the same, but what it signifies depends on what is being described and where the value appears.

Context can include the question being asked, the time and place, the purpose of a record, the definitions being used and other relevant circumstances. We do not need every possible detail—only the details that help interpret the thing in front of us.

Context helps us choose a plausible meaning, but it does not prove that our interpretation is correct. If important details are missing, we may still need evidence or clarification.

**Keep in mind:** Context is the surrounding situation that helps us understand what something means.

**Boundary / transition:** Context helps us interpret information. Knowledge develops when we connect information with evidence, experience and what we already understand.

---

## DNAI-007 — Knowledge

**Reader job:** Show knowledge as developing, revisable understanding—not an automatic result of receiving information.

### Narration draft

Imagine a gardener caring for one particular plant. A note says that the soil is dry and the leaves are drooping. The note describes the situation, but it does not by itself explain everything the gardener needs to know.

The gardener checks the soil, considers how this plant has responded before and thinks about recent weather. The gardener is connecting the information with observations, evidence, experience and existing understanding.

Over time, the gardener may develop a practical understanding: **for this plant, in these conditions, keeping the soil lightly moist may work better than allowing it to become completely dry or leaving it waterlogged.** This is a working understanding of one plant in a particular setting—not a universal rule for every plant.

That distinction matters. Experience can be helpful, but it can also be incomplete. A plant may respond differently as it grows or as conditions change. If new observations do not fit the gardener's understanding, the gardener should check and revise it.

In this book, **knowledge** means an organised understanding developed by connecting information with evidence, experience and what is already understood. It can include explanations we can describe and practical know-how we develop through doing.

Knowledge is not simply a larger pile of facts, and confidence does not make an idea certain.

**Keep in mind:** Knowledge is understanding how information fits together and when that understanding may apply.

**Boundary / transition:** To interpret a claim responsibly, we also need to know what kind of value it contains and, for measurements, which unit is being used.

---

## DNAI-008 — Data Types, Values and Units

**Reader job:** Secure the difference between type, value and unit, then extend carefully beyond physical measurements.

### Narration draft

Consider the statement: **A plant is 24 centimetres tall.** It looks like one piece of information, but three different questions are being answered.

- **Type:** What kind of value are we dealing with? Here, it is a number.
- **Value:** Which particular value? Here, it is 24.
- **Unit:** In what unit is the measured length expressed? Here, it is centimetres.

The unit matters because a number on its own may not tell us what has been measured. Twenty-four centimetres and twenty-four metres are very different lengths. But 24 centimetres and 0.24 metres describe the same length in different units.

A **unit** is a defined reference quantity adopted by convention for expressing and comparing quantities of the same kind. In everyday terms, it gives people a shared scale for saying how much length, mass, time or another measurable quantity they mean.

Not every value is a physical measurement. “Maple” is a text value. A calendar date identifies a day. “True” and “False” can express yes/no-style values. A number can also be an identifier or a count, rather than a measurement with a physical unit.

Even two values that look alike may be different kinds of thing. Numeric 24 and the text “24” look similar on a page, but one is a number and the other is a sequence of characters.

Different technologies may classify values in different ways. The examples here are useful common categories, not a universal list that every system must follow.

**Keep in mind:** Type tells us what kind of value; value tells us which one; unit tells us how a measured quantity is expressed.

**Boundary / transition:** Knowing a value is not the same as knowing how it is written or encoded. Next, we look at the forms used to express content.

---

## DNAI-009 — Representation, Formats and Encoding

**Reader job:** Distinguish intended content from its expression, arrangement conventions and mapping rules. Use a date example rather than computer mechanics.

### Narration draft

Suppose a gardener records the date of a plant inspection: **26 December 2026**. The same calendar date could be written as **26 Dec 2026** or **2026-12-26**. The date being referred to is the intended content; the written forms are different ways of expressing it.

A **representation** is the form used to express something. Words, numbers and symbols are all possible forms. A **format** provides conventions for arranging that expression. For example, the year-month-day order in 2026-12-26 follows a recognised date convention.

Why do conventions matter? Imagine receiving the date **03/04/2026**. In one place, the first number may mean the day; somewhere else, it may mean the month. Without a shared convention, two people can read the same characters and understand different dates.

**Encoding** is about the rules that map information or symbols into a particular form so that the form can be expressed and interpreted consistently. The exact technical meaning of encoding depends on the context, but the important idea here is that it involves rules for expressing content—not the content itself.

These three ideas are connected, and technical fields sometimes use the words in more specialised ways. For this introduction, ask three questions: **How is it expressed?** That is representation. **What conventions arrange it?** That is format. **What mapping rules express it in a form?** That is encoding.

This is a conceptual introduction, not yet a lesson in how computers turn symbols into bits and bytes. That comes next in the book.

**Keep in mind:** The content, the way it is expressed and the rules used to express it are related, but they are not identical.

**Boundary / transition:** Once content is expressed, we can ask how its parts are organised. That is different from the representation and encoding choices just discussed.

---

## DNAI-010 — Structured, Semi-Structured and Unstructured Data

**Reader job:** Explain degrees and forms of predefined organisation using comparable content, without turning the page into a JSON or file-format tutorial.

### Narration draft

Imagine three people recording information about the same Maple plant.

One person uses a table with the same fields for every plant: name, height, unit and condition. Each value has an expected place. This is an example of **structured data**.

Another person writes a labelled record. It contains labels such as “plant”, “height” and “condition”, followed by their values. The labels help a reader identify each piece, even if every record does not follow one identical table. This is an example of **semi-structured data**.

A third person writes a free-form note: “The young maple near the path is about 24 centimetres tall and looks healthy.” The information is understandable, but it is not arranged into the same predefined fields. This is an example of **unstructured data** in the sense used here.

The difference is how explicitly the information has been organised—not whether it has meaning. A photograph, a recording or a paragraph can contain rich detail and internal organisation, even when it does not follow a fixed set of fields.

These categories are broad guides, not perfect boxes. A real collection of information can combine different forms. And none of the categories tells us whether the content is correct. A neat table can contain mistakes; a free-form note can be useful.

Organisation affects how easily people or software can find and work with particular details. But the best form depends on what the information is for.

**Keep in mind:** Structured, semi-structured and unstructured describe how data is organised—not how valuable or trustworthy it is.

**Boundary / transition:** Organisation tells us how content is arranged. Next, we look at information that describes a resource, rather than being the resource's main content.

---

## DNAI-011 — Metadata

**Reader job:** Make metadata tangible through a photograph, explain its uses and limits, and prepare the distinction from schema.

### Narration draft

Imagine opening a photograph of a Maple plant. The image shows the plant, but you may also want to know what the photograph is called, when it was taken, who created it or which garden it came from.

Those descriptive details are **metadata**—information that describes other data or a resource. The photograph is the main content. Its title, capture date, location and creator are details that help someone identify and understand it.

Metadata is useful in many situations. A document may have a title and author. A dataset may have an owner, description and last-updated date. A photograph may have a location or a note describing what it shows. These details can help people find the right item, understand its background and decide how it may be used.

Metadata does not always sit in a separate label. Some details may be stored inside a file, some beside it and some in another place. People may enter them, or software may capture or generate them.

But metadata is not proof. A location field may be wrong. A description may be out of date. A creator's name does not guarantee that the content is accurate. Metadata helps describe a resource; it does not replace the resource or verify every claim about it.

**Keep in mind:** Metadata helps us find, identify and understand data by describing the resource.

**Boundary / transition:** A description tells us about a resource. A schema does a different job: it describes the structure data is expected to follow. We now bring structure, meaning and shared terms together.

---

## DNAI-012 — Schemas, Semantics and Vocabularies

**Reader job:** Explain three complementary agreements in a sequence, using the garden-team example to show why matching labels do not guarantee matching meaning.

### Narration draft

Imagine two garden teams exchanging plant-care records. Both teams want to share information, but they have created their records independently. One team uses the field name “condition”; the other uses “health status”.

Before combining the records, the teams need to settle three different questions.

First, **what should the record look like?** Which fields are expected? Which values are required? What form should each entry take? A **schema** describes this expected structure. It helps people and systems recognise whether a record has the expected shape.

Second, **what does each field actually mean?** One team might use “condition” to describe the plant's overall health. Another might use it to describe whether the plant needs watering. This is a question of **semantics**: the meaning of the data and the concepts it represents.

Third, **which terms are we using, and what do we mean by them?** The teams may agree on labels such as “Healthy”, “Needs water” and “Damaged”, along with definitions for each. A shared **vocabulary** provides common terms and their intended meanings within the subject.

These agreements support one another, but they are not interchangeable. A schema can check that a field is present without proving that its value is understood correctly. Shared labels can make records look alike while hiding different meanings. Even when two field names differ, the concepts behind them may be the same—but the teams must check rather than assume.

None of these agreements guarantees that the original observations are true or complete. They make the structure and intended meaning clearer so that people and systems have a better chance of interpreting records consistently.

**Keep in mind:** A schema describes expected structure; semantics concerns meaning; a vocabulary provides shared terms and definitions.

**Boundary / Part 1 conclusion:** We have moved from the world and what people notice to records, interpretation, expression and shared understanding. The next question is how computers represent, store and process digital data.

---

# 3. Part-level explanatory assets

These five items have different reader jobs. Their visual briefs should be developed separately; this document provides the content purpose and proposed explanatory copy only.

## BM-FRONT-10 — Nine-Part series map

**Reader job:** Orient the reader in the whole book and show where Part 1 sits. This is not a detailed contents page.

**Content blueprint:**
- Show the nine Parts in canonical order and use their exact titles.
- Give each Part a short plain-language description, not a catalogue of concept names.
- Make Part 1 visibly the reader's starting point.
- Show a clear progression without implying that every later Part is only a simple consequence of the previous one.
- Do not crowd the map with all 132 concept titles.

**Proposed map labels / descriptions:**

1. **Understanding the world and data** — What data represents, how it is described and how meaning is understood.
2. **Understanding computers and software** — How computers represent, store and process digital information.
3. **Working with data** — How data is collected, stored, queried, transformed and moved.
4. **Organising data** — How data is designed, governed, shared and managed across people and systems.
5. **Learning from data** — How analysis, mathematics and statistics help us describe patterns, reason from evidence and make informed judgements.
6. **Machine learning** — How systems learn patterns from examples and use models to make predictions or support tasks.
7. **Generative AI** — How modern AI models generate and work with text, images and other forms of content.
8. **Agents and AI applications** — How AI capabilities are connected to tools, workflows and applications that can act toward goals.
9. **Trustworthy data and AI** — How privacy, security, fairness, governance, safety and oversight help keep data and AI use responsible.

**Narration / caption draft:**

This book is a journey from understanding data to understanding the systems and decisions built around it. We begin with the world itself: what exists, what happens and what people observe. From there, we learn how computers work with digital information, how data is stored and organised, and how people use it to learn and make decisions.

Later Parts explore machine learning, generative AI and systems that can use tools and carry out tasks. The journey also asks how these technologies can be used responsibly—with attention to trust, safety, privacy and human oversight.

You are here at the beginning. Part 1 builds the language and mental models needed for the Parts that follow. You do not need technical experience to start.

**Do not:** Add all concept names, vendor logos, technology buzzwords, unexplained acronyms or claims that the journey guarantees expertise.

---

## BM-PART1-01 — Part 1 coverage map and opening explanation

**Reader job:** Explain the four learning movements and why they belong together. It is a route map for this Part, not the whole-book map or end-of-Part recap.

**Content blueprint:**
- Show the four locked movements in canonical order.
- Place the twelve concept titles within those movements, with legible hierarchy.
- Show a simple progression of the reader's developing understanding.
- Keep the central idea visible: data represents selected aspects of the world; it is not the world itself.
- Do not introduce the implementation details assigned to later Parts.

**Proposed map labels:**

1. **Understand the world** — Reality, events, observations, measurement, entities, attributes and relationships.
2. **Understand records and meaning** — Data, information, context and knowledge.
3. **Understand values and expression** — Types, values, units, representation, formats and encoding.
4. **Understand organisation and shared interpretation** — Structuredness, metadata, schemas, semantics and vocabularies.

**Opening narration draft:**

Before we can work with data, we need to understand what it represents. Data does not begin as rows in a table or numbers on a screen. It begins with a world in which things exist, events happen and people notice particular aspects of what is happening.

In this Part, we will build that understanding in four movements. First, we look at the world and how we describe the things and events within it. Then we explore how selected details are recorded as data and interpreted as information and knowledge. Next, we look at the kinds of values data can contain and the ways those values are expressed. Finally, we examine how data is organised, described and given shared meaning.

Each movement builds on the questions raised by the one before it. You do not need to know how a computer or database works yet. The goal is to understand the ideas that make data meaningful before exploring how technology handles it.

By the end, you should be able to explain what a record represents, what it leaves out, and why context, representation and shared definitions matter when people interpret data.

**Do not:** Repeat the nine-Part map, compress the twelve concepts into unreadable labels, or show a deterministic pipeline that implies every observation automatically becomes knowledge.

---

## BM-FRONT-06 — How to use this book

**Reader job:** Teach the reader how the visual note and companion narration work together, without assuming one preferred learning style or a rigid study method.

**Content blueprint:**
- Explain the distinct job of the sketch note and narration.
- Show how to move between the two parts of a learning unit.
- Explain the concept sequence, navigation and recap.
- Invite the reader to pause and explain an idea in their own words.
- Keep instructions welcoming, optional and practical.

**Narration draft:**

Each concept in this book is presented in two complementary ways: a hand-drawn visual note and a plain-language explanation.

Start with the visual note. Look for its title, the main idea and the way the parts connect. You do not need to understand every label immediately. Try to notice the central message the page is communicating.

Then read the accompanying explanation. It adds the reasoning behind the idea, walks through examples and points out details that are easy to miss. It may also explain where an idea is useful and what it cannot tell us. The explanation is not intended to repeat every word on the visual note.

You can move back and forth between the two. A useful check is to look away from the page and explain the main idea in your own words. If you cannot yet do that, return to the example or the part that felt unclear. There is no need to memorise every term on the first reading.

The concepts are arranged in a learning sequence, so reading them in order will make the connections easier to follow. Use the navigation and contents to revisit a topic, and use the Part recap to bring the ideas together.

Most importantly, take your time. This book is designed to build understanding one worthwhile concept at a time.

**Do not:** Tell readers they must follow a single learning style, promise mastery after one reading, or assume the final physical spread will necessarily place narration on the left and the visual on the right.

---

## BM-PART1-02 — Part 1 recap visual and narration

**Reader job:** Reconstruct the Part's mental model and reinforce the most important distinctions. This is a synthesis, not a miniature contents page.

**Content blueprint:**
- Bring together the four learning movements.
- Preserve the distinctions between reality, observation, measurement, data, information and knowledge.
- Connect type/value/unit and expression/organisation.
- Distinguish metadata from schema, semantics and vocabulary.
- Make limitations visible: selective records, uncertain interpretations and no automatic guarantee of truth or quality.
- Avoid implying an automatic pipeline from reality to knowledge.

**Proposed recap narration draft:**

Look back at the journey through this Part. We began with a world that exists whether or not anyone observes it. Events happen in that world, and people notice selected aspects of them. Sometimes we measure an attribute using a defined method and unit. To describe a situation clearly, we identify the things that matter, their characteristics and their relationships.

We then saw why selected details may be recorded as data. A record lets us revisit and share those details, but it is only a representation of what happened. It leaves things out. When we interpret a record to answer a question, we create information—but the answer must stay within what the record supports. Context helps us understand what a value or expression means, while knowledge develops as we connect information with evidence, experience and existing understanding.

We also learned to look carefully at how values are expressed and organised. Type, value and unit answer different questions. Representation, format and encoding describe related aspects of expression. Structured, semi-structured and unstructured data describe different ways of organising content.

Finally, metadata describes a resource; schemas describe expected structure; semantics concerns meaning; and vocabularies provide shared terms.

The ideas work together, but none removes the need to think carefully. A record is not the whole world. A plausible interpretation is not proof. Metadata can be wrong, and a well-structured record can still contain incorrect or unclear information.

The habit to carry forward is simple: **ask what is being represented, what has been selected, what it means in context, and what the available evidence really supports.**

**Do not:** Reproduce twelve definitions as a dense list, imply a guaranteed step-by-step transformation from reality to knowledge, or introduce analytics/AI as if already taught.

---

## BM-PART1-03 — Part 2 preview / transition

**Reader job:** Close Part 1 and open the next question without teaching Part 2 in advance.

**Content blueprint:**
- Begin with what Part 1 established: what data represents and how people interpret and organise it.
- Shift the viewpoint from meaning to computer implementation.
- Use the next question as the bridge: how do computers represent, store and process digital data?
- Mention only the canonical high-level topics: bits, hardware, memory, software and algorithms.
- Do not explain binary, hardware architecture or programming here.

**Narration draft:**

You now have a way to think about data before thinking about computers. You have seen that data represents selected aspects of the world, that values need to be interpreted correctly, and that shared structure and meaning help people understand records.

But how does a computer work with these representations? A computer cannot rely on human understanding alone. It needs ways to represent information, keep it available and carry out operations on it.

That is the next step in the journey. **Part 2 — Understanding Computers and Software** moves from what data means to how computers work with digital information. We will explore bits and bytes, the parts of a computer, memory and storage, software and algorithms.

For now, keep one question in mind: **How can a machine represent and work with information that people want to preserve and use?**

**Do not:** Explain binary arithmetic, hardware components, memory hierarchy, operating systems or programming. Those ideas belong to Part 2.

---

# 4. Terminology and editorial consistency decisions proposed for author review

These are drafting recommendations, not approved changes to the existing pages or blueprints.

| ID | Proposed treatment in this draft | Author decision required |
|---|---|---|
| T04-01 | Measurement is described as a defined process for determining a value for a specified attribute; “defined method” replaces “agreed method” in proposed narration. | Confirm whether to adopt the precision refinement in the concept page/blueprint. |
| T04-02 | Unit is described as a defined reference quantity adopted by convention for quantities of the same kind. | Confirm the accessible definition and its placement. |
| T04-03 | Representation, format and encoding are introduced through the date example and separated by three questions. Encoding is not equated with binary. | Confirm the wording and the deliberately introductory scope. |
| T04-04 | DNAI-005 focuses on interpreting a record for a question; DNAI-006 focuses on the surrounding situation shaping meaning. | Confirm the boundary and remove duplicated context teaching if needed. |
| T04-05 | Plant-care understanding is explicitly conditional, limited to one plant and its conditions, and open to checking. | Confirm this qualification for the example. |
| T04-06 | Data and information definitions are introduced as the practical usage adopted in this book; knowledge is similarly framed as a working explanation. | Confirm whether to add a short note that these terms can be defined differently across disciplines. |

### Preferred recurring terms

Use consistently unless a specific context requires otherwise:

- **record** — a preserved representation of selected details;
- **data** — recorded representations of values, observations, events or states (the book's practical working definition);
- **interpretation** — working out what recorded details mean in relation to a question or situation;
- **information** — data interpreted in context to address a question or purpose (the book's practical working definition);
- **evidence** — information or observations that support or weaken a claim;
- **attribute** — a characteristic of an entity or thing being described;
- **unit** — a defined reference quantity adopted by convention for expressing quantities of the same kind;
- **representation** — the form used to express or depict content;
- **format** — conventions governing the arrangement of an expression;
- **encoding** — rules that map information or symbols into a particular form;
- **schema** — a description of expected data structure;
- **semantics** — meaning of data and the concepts it represents;
- **vocabulary** — shared terms and their intended meanings in a subject area.

Do not use “raw data” as a synonym for all data, “unstructured” as a synonym for meaningless, or “metadata” as a synonym for schema.

---

# 5. Editorial review checklist for the author

Review the package as a whole, not only sentence by sentence:

- [ ] Does each narration add something beyond the selected visual note?
- [ ] Can a beginner understand each narration without having to consult a technical glossary?
- [ ] Are the examples understandable and appropriately qualified?
- [ ] Are the DNAI-005/006, DNAI-008/009/010 and DNAI-011/012 boundaries clear?
- [ ] Are the practical working definitions acceptable?
- [ ] Does the series map use the exact canonical nine-Part titles?
- [ ] Are the series map and Part 1 coverage map clearly different?
- [ ] Does the how-to-use page explain the paired learning method without locking an untested spread layout?
- [ ] Does the recap synthesise rather than merely repeat?
- [ ] Does the Part 2 preview create a clear next question without teaching the next Part prematurely?
- [ ] Is any narration too long, too short, too repetitive or too abstract?
- [ ] Are any statements that need sourcing or qualification identified before publication?

**Suggested author review approach:** Review the complete twelve-concept batch first for voice, depth, examples and boundaries. Then review the five Part-level assets for their separate jobs. Any requested change should be recorded as an author decision before the approved reader pages or blueprints are updated.

---

# 6. Pass 06 exit and non-changes

This is a complete first draft package for author review, not final approved copy.

- Twelve concept-facing narration drafts are included.
- Five distinct Part-level explanatory assets are briefed and drafted.
- The six Pass 04 refinements are incorporated as proposals in the draft language and explicitly listed for author decision.
- No current published reader page, topic blueprint, Part overview, Part recap, selected image, image version, visual approval or page publication state was modified.
- No artwork was generated, edited, selected or approved.
- The two-page layout remains untested and unlocked.
- No word-count rule or final pagination has been imposed.
- Visual briefs for the cover, series map, Part 1 map, recap and Part 2 preview remain for Pass 07; this document defines their content responsibilities only.

**Next pass:** Pass 07 — Artwork and Visual Teaching Audit. Review the twelve existing selected concept images at full resolution, normal reading size and thumbnail against the locked master and acceptance rubric. Prepare separate visual briefs for the five Part-level assets. Do not generate or replace artwork without explicit author authorisation.

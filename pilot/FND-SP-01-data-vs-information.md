---
spread_id: "FND-SP-01"
topic: "Data vs Information"
canonical_concept_ids:
  - "FND-04"
  - "FND-05"
status: "VISUAL_PRODUCTION"
active_blueprint: "v0.4"
blueprint_score: null
human_approval: "APPROVED"
image_generation: "AUTHORISED"
last_reviewed: "2026-12-25"
---



# Current pilot guide — simple execution view

**Current content baseline:** approved page blueprints v0.4. Earlier v0.1–v0.3 versions and their review/approval history are retained below.  
**Current production rule:** one concept per page; each page teaches its concept holistically.  
**Visual canvas:** one separate 16:9 landscape PNG per page.  
**Visual style:** original, genuinely hand-drawn handwritten learning notes—not a corporate infographic, slide or card grid.

## Two concepts, two pages

| Page | Canonical concept | What this page must teach | What it must not become |
|---|---|---|---|
| P01 | Data — FND-04 | What data are: recorded representations of values, observations, events or states; why recording matters; concrete examples; data need not be raw or meaningless. | A lesson about Information, Metadata or Data Quality. |
| P02 | Information — FND-05 | How data are interpreted in context to answer a question or serve a purpose; how meaning, context and evidence bound the interpretation. | A second Data definition page or a Metadata lesson. |

**Dependency:** Information depends on Data and Context and Meaning (FND-09). Data is taught on P01. Introduce only the Context and Meaning foundation needed to understand P02 before relying on it.  
**Forward link:** Metadata (FND-06) may be named briefly as the next concept; do not teach it here.

## Holistic page test

Each page should help a beginner explain its concept in their own words. Use the relevant parts of this sequence: definition → why it matters → mental model → how it works → concrete example → limits/common confusion → connections. These are not mandatory boxes or separate panels. The visual should tell one coherent story.

## Current production status

- Page plans: v0.4 approved.
- P01 image: one candidate exists in the primary conversation; author review pending; binary not committed.
- P02 image: textual review completed; one candidate authorised as a text-first workflow/interoperability test.
- Next action: review both candidates together; do not generate variants for exploration.
- No image is an accepted book asset until the author approves it.

---


# FND-SP-01 — Data vs Information

**Topic status:** Blueprint v0.4 approved by the author on 25 December 2026; Page 01 visual prototyping authorised.  
**Image generation:** Current author instruction authorises one candidate for FND-SP-01-P02 (Information) as a text-first workflow test. The earlier Page 01-only hold is superseded for this test; both candidates remain unapproved.  
**Canonical concepts:** `FND-04` Data; `FND-05` Information.  
**Spread:** `FND-SP-01` (two pages).  
**Current active blueprint:** v0.4 (author-approved 25 December 2026).  
**History:** v0.1 and v0.2 remain historical; v0.3 remains an earlier author-approved specification; v0.4 is the current restructuring draft.  
**Migration note:** This file consolidates the complete Concept 01 research dossier, manuscript, visual teaching brief, production blueprint v0.1 and v0.2 from the former Sections 12 and 14 of `PILOT_PLAN.md`. Content and approval status are preserved.

---

## 12. Concept 01 — Data vs Information

**Concept nodes:** `FND-04` Data and `FND-05` Information  
**Entry type:** Concept Spread (two pages)  
**Research status:** Complete for first draft  
**Manuscript status:** Draft v0.1; editorial and reader review pending  
**Research checked:** 23 December 2026  
**Stability:** Evergreen  
**Evidence status:** Mixed across disciplines; practical data-management distinction is well established in that context

### A. Scope and working definition

This spread teaches the distinction used in data management and information systems. It does not attempt to settle every philosophical, legal or mathematical definition of information.

- **Data:** recorded representations of values, observations, events or states, organised in a form that can be stored, communicated or processed.
- **Information:** what those data communicate when interpreted in a particular context and in relation to a question or purpose.

A useful mental model is **data + context + question/purpose → information**. This is an explanatory model, not a universal equation or a claim that information must always be produced by software processing.

### B. Research findings and editorial decisions

1. **The distinction is context-dependent.** DAMA-DMBOK uses the practical data-management formulation “information is data in context” and identifies business meaning, format, timeframe and relevance to intended use as important context. The US government Data.gov glossary similarly describes data as values representing concepts and explains that meaning varies with context.
2. **Do not define data as meaningless or necessarily raw.** A labelled, structured dataset can already be meaningful. Processed and aggregated outputs can still be data in another system. Data can be collected, observed, measured, generated, simulated or derived.
3. **Do not define information only as processed data.** Processing can produce a result that is irrelevant or misleading. Meaning depends on interpretation, context, definitions and purpose. Some formal/legal definitions use “information” more broadly to include facts, data and opinions in any medium.
4. **The distinction is often functional, not physical.** Ackoff described the difference as functional rather than structural. Buckland's information-science analysis includes data, documents, objects and events among things that can be informative. The same recorded item can be data for one task and information for a person or process asking a question of it.
5. **DIKW is a model, not a law of nature.** Ackoff's influential data–information–knowledge–understanding–wisdom hierarchy is useful as a discussion aid, but the definitions and transformation sequence have been debated. Do not present a rigid pyramid as universal consensus.
6. **Information theory is a different technical use.** Shannon's mathematical theory treats information in terms of message possibilities and uncertainty for communication engineering; it explicitly abstracts away from semantic meaning. Do not conflate that measure with business information or human understanding.

### C. Source register

| Source | What it supports | Caveat / editorial use |
|---|---|---|
| [DAMA-DMBOK, 1st edition, Chapter 1.2 — Data, Information, Knowledge](https://media.techtarget.com/searchDataManagement/downloads/A_taste_of_DAMA_DMBOK.pdf#page=2) | Data as representations of facts; information as data in context; relevant context includes meaning, format, timeframe and usage | Strong professional data-management framing; do not claim it is the only definition across all disciplines |
| [Data.gov — Glossary: Data vs. Information](https://resources.data.gov/glossary/data-vs.-information/) | Data as values representing concepts; context affects meaning; information emerges through analysis/combination in this practical framing | Government glossary, useful for applied interpretation rather than a universal theory |
| [ISO/IEC 2382:2015 — Information technology vocabulary](https://www.iso.org/standard/63598.html) | Authoritative IT vocabulary reference; official ISO catalogue says the standard was last reviewed and confirmed in 2025 and remains current | Use as a terminology anchor; avoid implying that one standard resolves every disciplinary meaning |
| [NIST CSRC — Information glossary](https://csrc.nist.gov/glossary/term/information) | Shows that information has multiple formal definitions, including broad communication/representation definitions and context-sensitive semantic definitions | Demonstrates why the book must name the context in which a definition is being used |
| [Ackoff (1989), “From Data to Wisdom”](https://faculty.ung.edu/kmelton/documents/datawisdom.pdf) | Classic articulation of the DIKW hierarchy; data as symbols representing properties of objects/events; functional distinction between data and information | Historical conceptual model, not a universally accepted law or mandatory transformation pipeline |
| [Buckland (1991), “Information as Thing”](https://people.ischool.berkeley.edu/~buckland/thing.html) | Distinguishes information-as-process, information-as-knowledge and information-as-thing; includes data and records among things regarded as informative | Information-science perspective; use to explain why categories can overlap |
| [Shannon (1948), “A Mathematical Theory of Communication”](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) | Separates communication-engineering information measures from semantic meaning; information relates to the set/probability of possible messages | Technical information theory, not a definition of semantic or business information |
| [Zins (2007), “Conceptual Approaches for Defining Data, Information, and Knowledge”](https://doi.org/10.1002/asi.20508) | Review of 130 definitions from 45 scholars, demonstrating conceptual diversity | Useful evidence of definitional plurality, not a settled replacement definition |
| [Rowley (2007), “The Wisdom Hierarchy”](https://doi.org/10.1177/0165551506070706) and [Frické (2009), “The Knowledge Pyramid: A Critique”](https://doi.org/10.1177/0165551508094050) | Reviews and critiques the DIKW model and the lack of clarity/consensus around transformation claims | Present DIKW as an influential model with limitations, not a fixed universal ladder |
| [Tredinnick (2025), “Theory and Metatheory in the Nature of Information”](https://doi.org/10.3390/info16090791) | Recent review documents continuing conceptual ambiguity and lack of a single foundational theory of information | Current scholarly review; supports careful qualification rather than pretending the debate is closed |

### D. Manuscript draft v0.1

# Data vs Information

## The difference is context

A system can store millions of values and still fail to answer a simple question: **What do these values actually tell us?**

That question points to the difference between data and information.

**Data are recorded representations of values, observations, events or states. Information is what those data communicate when we interpret them in a particular context and for a particular purpose.**

The two are closely connected, but they are not interchangeable in every situation.

### Start with a transaction

Imagine a row from a bank's transaction system:

| Transaction ID | Amount | Currency | City | Time | Status |
|---|---:|---|---|---|---|
| TXN-1042 | 25,000 | INR | Delhi | 10:35 AM | Completed |

These recorded values are **data**. They describe a transaction, but interpreting them requires us to know what each field means. Is the amount in rupees? Is the time the transaction time or the time it was processed? What does “Completed” mean in this system?

Those definitions, units, time references and business rules provide **context**.

Now ask a question: *Did this completed transaction exceed the bank's configured ₹20,000 review threshold?*

With the field definitions and threshold understood, the same row communicates something more specific: **TXN-1042 is a completed ₹25,000 transaction in Delhi at 10:35 AM, and its amount is above the configured review threshold.**

That interpretation is **information** for the question being asked. It does not mean the transaction is fraudulent. The threshold is a review rule, not proof of wrongdoing.

### Context changes what data can tell us

The same transaction can answer different questions:

- **What was the amount?** ₹25,000.
- **Was it completed?** Yes.
- **Did it exceed the review threshold?** Yes, assuming the configured threshold is ₹20,000.

The recorded values did not change. The question and relevant context changed, so the information we drew from them changed too.

Context can include:

- The meaning of each field and the definitions people agree to use.
- Units, formats, time zones, dates and the period being described.
- The entity, population or business process the data refers to.
- Where the data came from and how it was produced.
- The question being asked and the decision or task the result is meant to support.

This is why a number without a label can be difficult to interpret, while the same number in a well-defined table may be immediately useful. Metadata and schemas help make some of this context explicit; they do not replace the need to understand the question.

### The distinction is about use, not file format

It is tempting to say that data are raw and information is processed. That can be a useful first approximation, but it is too rigid.

Data do not have to be raw. A cleaned table, a calculated total or a machine-generated prediction can still be data for the next system that receives it. And information does not have to be a polished report: a single labelled value can be informative when its meaning and context are understood.

The same item can play both roles. A daily transaction summary may be information for an operations manager. When that summary is stored in a reporting table and passed to another application, it becomes data for that application to process.

So data and information are not necessarily two different substances. The distinction is often **functional**: are we looking at recorded representations, or at what they mean for a particular question and use?

### A useful way to remember it

**Data tell us what has been recorded. Information tells us what those records mean in this situation.**

Keep the context attached. Without definitions, units, timeframes and purpose, a perfectly accurate value can still lead to the wrong interpretation. And adding context does not guarantee truth: the source data may be incomplete, outdated or wrong.

> **Go deeper — two cautions**  
> The familiar Data → Information → Knowledge → Wisdom (DIKW) pyramid is an influential way to discuss how people use recorded observations, but it is not a universal law. The definitions and the idea of a fixed upward transformation have been debated.  
> In information theory, “information” has a more technical meaning related to uncertainty across possible messages. Shannon's theory deliberately separates that engineering measure from the semantic meaning of a message.

**Connect the dots:** Next, explore **Metadata**—the descriptions that help people and systems interpret data consistently. Later, connect this idea to **Data Quality**, because whether data are “good” depends on what they are meant to support.

### E. Visual teaching brief

**Learning objective:** The reader should understand that data are recorded representations and information is their interpreted meaning in context—not simply raw values versus processed output.

**Main visual:** A three-stage horizontal visual: **Recorded data → Context → Answer to a question**. Keep the data row constant. Place context cards around it (field definitions, INR currency, time meaning, completion status, review threshold and intended question). Show two different questions producing two different information statements from the same row.

**Secondary visual:** A loop or role-switch illustration: “A report is information to a person; stored as a table, it is data to the next system.” This prevents a rigid one-way pipeline interpretation.

**Misconceptions to prevent:**

- Do not depict data as meaningless, context-free or always raw.
- Do not imply that processing alone guarantees useful information.
- Do not imply that exceeding a review threshold means fraud.
- Do not draw DIKW as a compulsory natural law.
- Do not confuse semantic meaning with Shannon's mathematical measure of information.

**Cross-links:** `FND-06` Metadata; `FND-08` Schema; `FND-09` Context and Meaning; `DQ-01` Data Quality; later entry on Knowledge/DIKW if selected for the full handbook.

### F. Editorial questions before approval

- Check whether the main title/subtitle should say “data and information” or retain “Data vs Information” for discoverability.
- Decide how much DIKW critique fits on the spread without overwhelming beginners; keep the core explanation primary.
- Verify that the visual distinguishes field-level metadata from wider business context.
- Test with a reader unfamiliar with databases: can they explain why the same row can yield different information for different questions?
- Keep the ₹20,000 threshold clearly identified as an illustrative configured rule, not a statement about a real bank's policy.

**Current decision:** the working definition above is approved for the manuscript draft, subject to normal editorial and reader testing. The philosophical and disciplinary caveat remains visible.

---

## 14. Concept 01 — Data vs Information: textual page blueprint v0.1

**Status: DRAFT — AWAITING HUMAN REVIEW. No image generation is authorised until both page blueprints are approved together.**

**Spread ID:** `FND-SP-01`  
**Concept IDs:** `FND-04` Data; `FND-05` Information  
**Domain:** Foundations of Data and Information  
**Canvas:** two separate 16:9 landscape PNG images for the digital pilot; physical trim remains open.  
**Page roles:** Page 01 = Visual Concept Board; Page 02 = Companion Explanation.  
**Central idea:** Data are recorded representations of values, observations, events or states. Information is data interpreted in context to address a question or purpose. This is a practical data-management framing, not a universal definition across all disciplines.

### 14.1 Spread-level learning objectives

By the end of the spread, the reader should be able to:

1. Explain the practical distinction between data and information.
2. Understand why the same data can support different information for different questions.
3. Identify the role of definitions, units, time, comparison, entity and purpose.
4. Distinguish a recorded observation, an interpretation, an alert and a confirmed fact.
5. Explain why information is not necessarily certain, complete or correct.
6. Recognise how metadata helps establish meaning and context.

**Core memory statement:** “Data is what we record. Information is what we understand from it in a particular context.”

---

### 14.2 Page 01 — Visual Concept Board

**Page ID:** `FND-SP-01-P01`  
**Page title:** *Same data. Different questions. Different information.*  
**Supporting line:** Context helps us understand what recorded data tells us.

**Learning objective:** Show visually that a fixed record can support different interpretations depending on the question and relevant context.

**Core message:** The same record can support different answers, but an answer must never claim more than the available evidence supports.

#### Exact content

**Opening sequence:** `DATA → CONTEXT → QUESTION → INFORMATION`

**Example record — A transaction is recorded:**

| Field | Value |
|---|---|
| Transaction ID | TXN-1042 |
| Amount | ₹25,000 |
| Currency | INR |
| City | Delhi |
| Time | 10:35 AM |
| Status | Completed |

**Question 1 — Is this a large transaction?**  
Context: The illustrative review threshold is ₹20,000.  
Interpretation: **It exceeds the review threshold.**

**Question 2 — Is this unusual for the customer?**  
Context required: The customer's historical transaction pattern.  
Interpretation: **Cannot determine from this record alone.**

**Question 3 — Is this fraud?**  
Context required: Additional evidence, risk indicators and investigation.  
Interpretation: **This record alone cannot establish fraud.**

**Closing takeaway:** *The same record can support different answers. But an answer must never claim more than the available evidence supports.*

#### Visual composition and reading order

Use a clear left-to-right path:

1. Left: a hand-drawn transaction slip containing the six fields above.
2. Middle: contextual clues around it—field meaning, illustrative threshold, customer history and evidence.
3. Right: three separate question branches, each leading to its exact interpretation above.
4. Bottom: the closing takeaway as the strongest memory anchor.

Use three coordinated but distinguishable branch colours. Make “cannot determine” visibly different from a confirmed result. Use a magnifying glass as a symbol of investigation, not certainty. A character such as Sara (analyst) may guide the reader, but should not obscure the record or branches.

#### Must show / must not imply

- Must show that the transaction record remains unchanged across all three questions.
- Must show that different context is needed for different questions.
- Must label ₹20,000 as an illustrative configured review threshold, not a real bank policy.
- Must not imply that crossing the threshold proves fraud or that the customer is suspicious.
- Must not invent customer history or investigation results.
- Must not use a one-way “raw data becomes truth” pipeline.

#### Page 01 quality checks

- Can the central idea be understood at a glance?
- Are the three questions meaningfully different?
- Is the illustrative threshold clearly labelled?
- Is an alert/review condition distinguished from a confirmed finding?
- Does the visual show where more evidence is required?
- Are all transaction values identical to the companion page?

---

### 14.3 Page 02 — Companion Explanation

**Page ID:** `FND-SP-01-P02`  
**Page title:** *What changes when we add context?*  
**Supporting line:** Data and information are closely related, but they emphasise different things.

**Learning objective:** Explain the terms, the role of context, the limits of the distinction and the connection to metadata.

**Core message:** Meaning depends on context, purpose and the evidence available; information is not automatically truth or certainty.

#### Zone A — Understand the terms

**DATA**  
Recorded representations of values, observations, events or states.  
Examples: `25000`, `Delhi`, `10:35 AM`, `Completed`.

**INFORMATION**  
Data interpreted in context to address a particular question or purpose.  
Example: “A completed transaction of ₹25,000 in Delhi.”

Editorial qualification: This is a practical data-management distinction. Disciplines such as information science and information theory use broader or different definitions.

#### Zone B — What does context contribute?

Show five contextual elements around the same transaction:

| Context element | What it tells us |
|---|---|
| Meaning | What does the amount represent? |
| Definition | What does Completed mean? |
| Time | When did the event happen? |
| Comparison | Is ₹25,000 large relative to a baseline? |
| Purpose | What question are we trying to answer? |

Exact explanatory sentence: “A number by itself may be difficult to interpret. Its meaning becomes clearer when we know what it measures, when it was recorded, what it relates to and why we are examining it.”

#### Zone C — Three important distinctions

1. **Data is not always raw or meaningless.** Data can already be structured, labelled, validated or transformed.
2. **Information is not simply processed data.** Processing can change data without necessarily producing a useful answer.
3. **Information is not the same as certainty.** A warning, prediction or interpretation can be useful information without proving that the underlying claim is true.

#### Zone D — Go deeper: two meanings of information

“Information” has different meanings in different disciplines. In everyday data management, we often describe information as data interpreted in context. In information theory, information is treated mathematically in relation to uncertainty across possible messages; Shannon's theory deliberately abstracts away from semantic meaning. Keep this as a small note, not a second technical lesson.

#### Zone E — Connect the dots: Metadata

Use this conceptual illustration, not a mandatory processing pipeline:

- **DATA:** `25000`
- **METADATA:** Amount · INR · Transaction value · Field definition
- **INFORMATION:** A completed transaction of ₹25,000.

Caption: “Metadata helps establish the meaning and context of data.”

Bridge to next concept: **“How does a system know what a field means? That is where Metadata comes in.”**

#### Zone F — Remember it this way

**Data is what we record.**  
**Information is what we understand from it.**

Qualification: “Understanding depends on context, purpose and the evidence available.”

#### Visual composition and reading order

Use four principal visual zones, not six equally weighted panels:

1. Top: side-by-side definitions of Data and Information.
2. Centre: five contextual clues arranged around the recurring transaction slip.
3. Lower left: three misconceptions and their corrections.
4. Lower right: Metadata connection and a compact “Go Deeper” note.
5. Bottom edge: memorable closing statement and next-concept bridge.

Retain the same transaction slip, character, palette, paper texture, line quality and visual symbols from Page 01. Use blue for Data, green for Information and purple for Context/Metadata, but ensure labels and shape also carry meaning so colour is not the only signal.

#### Must show / must not imply

- Must show that data may already be structured or meaningful.
- Must show that information depends on question/purpose and relevant context.
- Must show that metadata helps explain data but is not identical to all context.
- Must show that information may be incomplete, misleading or uncertain.
- Must not depict Data and Information as permanently separate substances or a compulsory one-way pipeline.
- Must not present DIKW as a universal hierarchy; the DIKW pyramid is deliberately omitted from this spread.
- Must not conflate semantic information with Shannon's mathematical treatment.
- Must not call a transaction fraudulent based only on its amount or threshold.

#### Page 02 quality checks

- Does this page explain rather than repeat Page 01?
- Are both definitions concise and properly qualified?
- Are the five context elements understandable to a beginner?
- Are the three misconceptions corrected accurately?
- Is the information-theory note small and non-distracting?
- Is Metadata introduced without attempting to teach its full entry?
- Does the closing sentence accurately capture the central idea?

---

### 14.4 Cross-page consistency rules

- Use the same `TXN-1042` record and exact values on both pages.
- The ₹20,000 threshold appears only as an illustrative review rule; it is not a fraud rule.
- Page 01 demonstrates the central idea; Page 02 explains and qualifies it. Avoid repeating the three question branches in full on Page 02.
- Page 01 should be visually dominant and immediately understandable. Page 02 should be intellectually deeper, not merely another summary infographic.
- Use consistent terms: recorded data, context, question/purpose, interpretation, evidence, metadata.
- Distinguish field-level metadata from wider business context.
- The next concept is Metadata (`FND-06`).

### 14.5 Research and editorial guardrails

The source register and manuscript in Section 12 remain the research basis. Preserve these qualifications:

- Data are not necessarily raw, meaningless or context-free.
- Information is not merely “processed data”; processing alone does not guarantee usefulness.
- The data/information distinction is functional and context-dependent, not an absolute separation.
- Information does not guarantee truth, completeness or certainty.
- DIKW is an influential model, not a universal law; omit the pyramid from these two pages.
- Shannon's mathematical information theory is not the same as semantic/business meaning.
- A report can be information to a person and data to a downstream system.
- A review threshold does not prove fraud.

### 14.6 Blueprint review record

- Blueprint version: `v0.1`
- Status: `DRAFT — AWAITING HUMAN REVIEW`
- Blueprint score: not yet assessed
- Human approval: not yet granted
- Image generation: **HOLD**
- Required next action: review both page specifications together; record requested changes or explicit approval.

---

## 14.7. Concept 01 — Data vs Information: textual page blueprint v0.2

**Status: DRAFT — READY FOR HUMAN REVIEW; NOT APPROVED FOR IMAGE GENERATION.** This revision supersedes v0.1 for production planning. Version 0.1 remains the review baseline above. Both pages are specified and assessed together as one learning experience.

**Spread ID:** `FND-SP-01`  
**Blueprint version:** `v0.2`  
**Concept IDs:** `FND-04` Data; `FND-05` Information  
**Canvas:** two separate 16:9 landscape PNG images for the digital pilot; physical trim remains open.  
**Page roles:** Page 01 = demonstrate the idea; Page 02 = explain and qualify the idea.  
**Recurring example:** Transaction `TXN-1042`, associated with customer `C-208`.  
**Central idea:** Data are recorded representations of values, observations, events or states. Information is data interpreted in context to address a question or purpose. This is a practical data-management framing, not a universal definition across all disciplines.

### 14.7.1. Spread-level learning objectives

By the end of the two-page experience, the reader should be able to:

1. Explain the practical distinction between recorded data and information interpreted for a purpose.
2. Understand why the same record can support different questions and different levels of interpretation.
3. Identify the roles of field meaning, definitions, time, comparison, purpose and evidence.
4. Distinguish a recorded value, a rule-based review result, an unresolved anomaly question and a fraud conclusion.
5. Explain why information is not automatically complete, correct or certain.
6. Explain how metadata helps interpret fields without being the same as all wider context.

**Core memory statement:** “Data is what we record. Information is what we understand from it in a particular context.”

**Teaching contract:** Page 01 must make the idea understandable at a glance through one unchanged record and three questions. Page 02 must deepen understanding through definitions, contextual clues and qualifications; it must not repeat the three branches or become a miniature glossary page.

---

### 14.7.2. Page 01 — Visual Concept Board

**Page ID:** `FND-SP-01-P01`  
**Page title:** *Same data. Different questions. Different information.*  
**Supporting line:** One recorded transaction. Three questions. Different evidence needs.

**Learning objective:** Show that the same unchanged record can be examined for different purposes, and that each answer is limited by the context and evidence available.

**Core message:** The record stays the same; the question determines what we examine and what we can responsibly conclude.

#### Exact approved content

**Small opening cue:** `DATA → CONTEXT → QUESTION → INFORMATION`

This is a compact orientation label, not the main diagram and not a claim that information is produced by a mandatory linear pipeline.

**Transaction record — TXN-1042**

| Field | Value |
|---|---|
| Transaction ID | TXN-1042 |
| Customer ID | C-208 |
| Amount | ₹25,000 |
| Currency | INR |
| City | Delhi |
| Time | 10:35 AM |
| Status | Completed |

Use these values exactly. The transaction is illustrative. Do not invent a date, customer profile, historical transactions, risk score or investigation outcome.

**Question 1 — Does this transaction cross the review threshold?**

- Context: Illustrative configured review threshold = ₹20,000.
- Interpretation: **Yes. ₹25,000 is ₹5,000 above the review threshold.**
- Meaning: This is a rule-based review condition, not a finding of suspicious activity or fraud.

**Question 2 — Is this transaction unusual for customer C-208?**

- Context required: Comparable transaction history for C-208 and a relevant comparison period/baseline.
- Interpretation: **Cannot determine from this record alone.**
- Meaning: A single transaction record does not establish what is normal for this customer.

**Question 3 — Is this transaction fraudulent?**

- Context required: Additional evidence, relevant risk indicators and an investigation.
- Interpretation: **This record alone cannot establish fraud.**
- Meaning: A threshold crossing or unusual pattern may prompt review; neither by itself proves fraud.

**Closing takeaway:** *The record stays the same. The question changes what we can learn—and the evidence limits what we can conclude.*

#### Visual composition and reading order

Use a clear left-to-right composition with four visual stages:

1. **Anchor — transaction slip (left, visually dominant):** Show the complete seven-field record. The amount ₹25,000 should be the most visible value; TXN-1042 and C-208 should remain legible identifiers.
2. **Question branches (centre/right):** Three clearly separated branches, each with a question, the context needed and the exact interpretation above. Keep the transaction slip visually connected to all three branches to reinforce that the record is unchanged.
3. **Evidence distinction:** Make the three outcomes visually distinct:
   - Rule met: a clear “Above threshold” result.
   - Insufficient history: “Cannot determine”.
   - Insufficient evidence for a fraud conclusion: “Not established”.
   Do not use a red warning symbol or alarm imagery that implies the customer is suspicious or guilty.
4. **Takeaway (bottom):** One memorable sentence as the closing anchor. It must not compete with the transaction slip.

The opening sequence is a small label near the title. It must not become a second large visual path.

#### Context cues — distinguish their types

If small annotations are used, label their nature explicitly:

- **Field metadata:** What do Amount and Completed mean?
- **Business rule:** What review threshold is being applied?
- **Historical context:** What is typical for C-208 over a comparable period?
- **Investigative evidence:** What other facts support or contradict a fraud hypothesis?

These are different forms of context and must not be drawn as interchangeable decorative icons.

#### Must show / must not imply

- Must show exactly the same transaction record feeding all three questions.
- Must show that C-208 is the customer associated with TXN-1042.
- Must show that the threshold is illustrative and configured, not a real bank policy.
- Must distinguish a rule-based review condition from an anomaly finding and a fraud conclusion.
- Must show where historical data or additional evidence is required.
- Must not equate “above threshold” with “large”, “unusual”, “suspicious” or “fraudulent”.
- Must not invent C-208's historical behaviour or investigation results.
- Must not depict a one-way “raw data becomes truth” pipeline.
- Must not imply that the record itself changes when the question changes.

#### Page 01 quality checks

- Can a beginner identify the one unchanged record and the three different questions within a few seconds?
- Is the customer association explicit?
- Does the first answer state only that the configured threshold is crossed?
- Are “cannot determine” and “not established” clearly different from a negative finding?
- Is the need for historical context and investigation visible?
- Are all values and labels identical to the companion page?
- Is the visual hierarchy still clear when viewed at phone-screen size?

---

### 14.7.3. Page 02 — Companion Explanation

**Page ID:** `FND-SP-01-P02`  
**Page title:** *What changes when we add context?*  
**Supporting line:** Data and information are closely related, but they emphasise different things.

**Learning objective:** Explain the terms and the role of context, clarify what metadata contributes, and prevent the reader from treating information as certainty.

**Core message:** Data provides recorded representations; context and purpose help us interpret those records as information. Metadata explains fields, but it does not supply every kind of context or evidence.

#### Zone A — Understand the terms

**DATA**  
Recorded representations of values, observations, events or states.

**Examples:** `25000`, `Delhi`, `10:35 AM`, `Completed`.

**INFORMATION**  
Data interpreted in context to address a particular question or purpose.

**Example question:** What transaction was recorded as completed in Delhi?  
**Example information statement:** “A transaction of ₹25,000 INR was recorded as completed in Delhi.”

Editorial qualification: This is a practical data-management distinction. Information science and information theory use broader or different definitions.

Do not imply that the information statement is automatically useful for every purpose or that it proves anything about fraud, customer behaviour or business significance.

#### Zone B — Five contextual clues

Use the same TXN-1042 record as the visual anchor. Show five concise annotations. Keep the distinctions explicit:

| Context element | Exact explanatory prompt |
|---|---|
| Meaning | What does the field represent? |
| Definition | What exactly does the value or status mean under the applicable rules? |
| Time | When was it recorded, and what time period matters to the question? |
| Comparison | Compared with what baseline, group or threshold? |
| Purpose | What question are we trying to answer? |

**Exact explanatory sentence:** “A number by itself may be difficult to interpret. Its meaning becomes clearer when we know what it measures, when it was recorded, what it relates to and why we are examining it.”

Meaning and Definition must not be illustrated as duplicates: “Amount” identifies the measured field; its business definition explains what the amount represents. “Completed” is a status value whose precise operational meaning depends on its definition.

#### Zone C — Three misconceptions, compact treatment

Present these as a small “Do not assume” strip, not three large text panels:

1. **Data ≠ meaningless raw material.** Data may already be structured, labelled, validated or transformed.
2. **Processing ≠ useful information automatically.** Processing can change data without answering a meaningful question.
3. **Information ≠ guaranteed truth.** An interpretation, alert or prediction may be useful while remaining incomplete or uncertain.

Keep the short bold statements visually prominent and the explanations brief.

#### Zone D — Metadata connection

**Purpose:** Introduce the next concept without suggesting that metadata transforms data into information.

Show these as related descriptions of one record, not as a compulsory processing pipeline:

- **RECORDED VALUE:** `25000`
- **FIELD METADATA:** Field = Amount; Currency = INR; Meaning = Transaction value.
- **OTHER RECORD CONTEXT:** Status = Completed; City = Delhi; Time = 10:35 AM.
- **INFORMATION STATEMENT:** “A transaction of ₹25,000 INR was recorded as completed in Delhi.”

**Caption:** “Metadata helps explain what a field means. Wider context and a question help us interpret the record.”

**Bridge to next concept:** “How do systems and people know what a field means? That is where Metadata comes in.”

Do not draw arrows that imply Metadata alone converts the value into the information statement. If arrows are used, use a brace, annotation or relationship line to show descriptive association rather than a transformation step.

#### Zone E — A different lens (small optional note)

“Information” has different meanings in different disciplines. In everyday data management, we often describe information as data interpreted in context. In information theory, information is treated mathematically in relation to uncertainty across possible messages; Shannon's theory deliberately abstracts away from semantic meaning.

Keep this as a small “A different lens” note. No equations, entropy lesson or DIKW pyramid on this spread.

#### Zone F — Remember it this way

**Data is what we record.**  
**Information is what we understand from it.**

Qualification: “Understanding depends on context, purpose and the evidence available.”

#### Visual composition and reading order

Use four principal visual zones, with a clear hierarchy:

1. **Top — definitions:** Two concise, side-by-side Data and Information definitions. These introduce the vocabulary, not a large competing illustration.
2. **Centre — context in action:** The recurring transaction slip surrounded by five compact contextual annotations. This is the main teaching visual and should occupy the greatest visual area.
3. **Lower band — qualifications:** The three “Do not assume” misconceptions in a compact strip. The Metadata connection sits alongside or immediately below this band, but must remain visually distinct.
4. **Footer — memory and bridge:** The closing memory statement, a small “A different lens” note if space permits, and the next-concept Metadata bridge. The Shannon note must never displace the core memory statement.

The page has multiple content components, but only one dominant visual anchor: TXN-1042. Do not render six equally weighted panels.

Retain the same transaction slip, character (if used), palette, paper texture, line quality and visual symbols from Page 01. Use blue for Data, green for Information and purple for Context/Metadata. Labels, shapes and text must carry meaning independently of colour.

#### Must show / must not imply

- Must show that data may already be structured, labelled or meaningful.
- Must show that information is interpreted in relation to a question or purpose.
- Must show that metadata explains fields but is not identical to wider business, historical or investigative context.
- Must show that information may be incomplete, misleading or uncertain.
- Must not depict Data and Information as permanently separate substances.
- Must not depict Metadata as a mandatory transformation stage between Data and Information.
- Must not present DIKW as a universal hierarchy; the DIKW pyramid is deliberately omitted.
- Must not conflate semantic information with Shannon's mathematical treatment.
- Must not imply that the descriptive transaction statement establishes unusual behaviour or fraud.

#### Page 02 quality checks

- Does the page deepen Page 01 rather than repeat its three question branches?
- Can a beginner explain the distinction between a recorded value and an interpreted statement?
- Are Meaning and Definition clearly differentiated?
- Are all five context prompts understandable and useful?
- Are the three misconceptions concise and accurate?
- Is the metadata relationship descriptive rather than transformational?
- Is the Shannon note clearly secondary?
- Does the page have one dominant visual anchor and enough whitespace?

---

### 14.7.4. Two-page teaching experience and spread-level review

The two pages must be judged together, not as independent posters.

**Intended learning journey:**

1. **Page 01 creates the question:** The reader sees one transaction and discovers that different questions require different context and evidence.
2. **Page 02 explains the mechanism:** The reader learns what Data and Information mean in this practical framing and sees five ways context supports interpretation.
3. **Page 02 qualifies the lesson:** The reader learns not to confuse recorded data with meaningless raw material, processing with understanding, or information with certainty.
4. **Page 02 opens the next door:** Metadata is introduced as a way to describe fields, not as a magic conversion step.

**Cross-page consistency rules:**

- Use the same `TXN-1042` record, customer `C-208` and exact values on both pages.
- The illustrative ₹20,000 threshold appears only on Page 01 and only as a configured review rule.
- Page 01 demonstrates different questions and evidence limits; Page 02 explains the conceptual reasons.
- Do not repeat the full three-branch example on Page 02.
- Use consistent terms: recorded data, context, question/purpose, interpretation, evidence and metadata.
- Distinguish field metadata from wider business, historical and investigative context.
- Retain the same character and visual identity across both pages if a character is used.
- The next concept is Metadata (`FND-06`).

**Spread-level acceptance questions:**

- Can a reader explain the central distinction after viewing both pages without reading every small note?
- Does Page 01 create curiosity that Page 02 resolves?
- Does Page 02 add explanatory depth rather than merely restating Page 01?
- Is the transaction record a coherent thread rather than a distracting banking example?
- Does the spread avoid suggesting that context or metadata guarantees truth?
- Is the amount of text appropriate for two landscape pages and readable at intended display size?

### 14.7.5. Research and editorial guardrails

Preserve these qualifications:

- Data are not necessarily raw, meaningless or context-free.
- Information is not merely “processed data”; processing alone does not guarantee usefulness.
- The data/information distinction is functional and context-dependent, not an absolute separation.
- Information does not guarantee truth, completeness or certainty.
- Metadata helps explain fields; it is not a substitute for business context, historical baselines or investigative evidence.
- DIKW is an influential model, not a universal law; omit the pyramid from these two pages.
- Shannon's mathematical information theory is not the same as semantic/business meaning.
- A report can be information to a person and data to a downstream system.
- A review threshold does not prove fraud.

The source register and manuscript in Section 12 remain the research basis. Any substantive change to claims must be checked against those sources before approval.

### 14.7.6. Blueprint v0.2 review record

- Blueprint version: `v0.2`
- Supersedes for production planning: `v0.1`
- Status: `DRAFT — READY FOR HUMAN REVIEW`
- Provisional blueprint score: **91/100**
- Technical accuracy: 24/25
- Clarity: 18/20
- Visual teaching effectiveness: 17/20
- Conceptual completeness: 14/15
- Practical relevance: 9/10
- Writing quality: 4/5
- Cross-reference consistency: 5/5
- Human approval: **NOT YET GRANTED**
- Image generation: **HOLD**
- Required next action: human review of both pages as one teaching experience; request changes or explicitly approve v0.2.

**Why the score is provisional:** The specification is materially clearer and more visually disciplined than v0.1, but the score cannot validate actual handwriting legibility, page density, visual hierarchy or reader comprehension. Those require a rendered prototype and reader test after approval. A score is not an approval.


---

## 14.7. Concept 01 — Data vs Information: textual page blueprint v0.2

**Status: DRAFT — READY FOR HUMAN REVIEW; NOT APPROVED FOR IMAGE GENERATION.** This revision supersedes v0.1 for production planning. Version 0.1 remains the review baseline above. Both pages are specified and assessed together as one learning experience.

**Spread ID:** `FND-SP-01`  
**Blueprint version:** `v0.2`  
**Concept IDs:** `FND-04` Data; `FND-05` Information  
**Canvas:** two separate 16:9 landscape PNG images for the digital pilot; physical trim remains open.  
**Page roles:** Page 01 = demonstrate the idea; Page 02 = explain and qualify the idea.  
**Recurring example:** Transaction `TXN-1042`, associated with customer `C-208`.  
**Central idea:** Data are recorded representations of values, observations, events or states. Information is data interpreted in context to address a question or purpose. This is a practical data-management framing, not a universal definition across all disciplines.

### 14.7.1. Spread-level learning objectives

By the end of the two-page experience, the reader should be able to:

1. Explain the practical distinction between recorded data and information interpreted for a purpose.
2. Understand why the same record can support different questions and different levels of interpretation.
3. Identify the roles of field meaning, definitions, time, comparison, purpose and evidence.
4. Distinguish a recorded value, a rule-based review result, an unresolved anomaly question and a fraud conclusion.
5. Explain why information is not automatically complete, correct or certain.
6. Explain how metadata helps interpret fields without being the same as all wider context.

**Core memory statement:** “Data is what we record. Information is what we understand from it in a particular context.”

**Teaching contract:** Page 01 must make the idea understandable at a glance through one unchanged record and three questions. Page 02 must deepen understanding through definitions, contextual clues and qualifications; it must not repeat the three branches or become a miniature glossary page.

---

### 14.7.2. Page 01 — Visual Concept Board

**Page ID:** `FND-SP-01-P01`  
**Page title:** *Same data. Different questions. Different information.*  
**Supporting line:** One recorded transaction. Three questions. Different evidence needs.

**Learning objective:** Show that the same unchanged record can be examined for different purposes, and that each answer is limited by the context and evidence available.

**Core message:** The record stays the same; the question determines what we examine and what we can responsibly conclude.

#### Exact approved content

**Small opening cue:** `DATA → CONTEXT → QUESTION → INFORMATION`

This is a compact orientation label, not the main diagram and not a claim that information is produced by a mandatory linear pipeline.

**Transaction record — TXN-1042**

| Field | Value |
|---|---|
| Transaction ID | TXN-1042 |
| Customer ID | C-208 |
| Amount | ₹25,000 |
| Currency | INR |
| City | Delhi |
| Time | 10:35 AM |
| Status | Completed |

Use these values exactly. The transaction is illustrative. Do not invent a date, customer profile, historical transactions, risk score or investigation outcome.

**Question 1 — Does this transaction cross the review threshold?**

- Context: Illustrative configured review threshold = ₹20,000.
- Interpretation: **Yes. ₹25,000 is ₹5,000 above the review threshold.**
- Meaning: This is a rule-based review condition, not a finding of suspicious activity or fraud.

**Question 2 — Is this transaction unusual for customer C-208?**

- Context required: Comparable transaction history for C-208 and a relevant comparison period/baseline.
- Interpretation: **Cannot determine from this record alone.**
- Meaning: A single transaction record does not establish what is normal for this customer.

**Question 3 — Is this transaction fraudulent?**

- Context required: Additional evidence, relevant risk indicators and an investigation.
- Interpretation: **This record alone cannot establish fraud.**
- Meaning: A threshold crossing or unusual pattern may prompt review; neither by itself proves fraud.

**Closing takeaway:** *The record stays the same. The question changes what we can learn—and the evidence limits what we can conclude.*

#### Visual composition and reading order

Use a clear left-to-right composition with four visual stages:

1. **Anchor — transaction slip (left, visually dominant):** Show the complete seven-field record. The amount ₹25,000 should be the most visible value; TXN-1042 and C-208 should remain legible identifiers.
2. **Question branches (centre/right):** Three clearly separated branches, each with a question, the context needed and the exact interpretation above. Keep the transaction slip visually connected to all three branches to reinforce that the record is unchanged.
3. **Evidence distinction:** Make the three outcomes visually distinct:
   - Rule met: a clear “Above threshold” result.
   - Insufficient history: “Cannot determine”.
   - Insufficient evidence for a fraud conclusion: “Not established”.
   Do not use a red warning symbol or alarm imagery that implies the customer is suspicious or guilty.
4. **Takeaway (bottom):** One memorable sentence as the closing anchor. It must not compete with the transaction slip.

The opening sequence is a small label near the title. It must not become a second large visual path.

#### Context cues — distinguish their types

If small annotations are used, label their nature explicitly:

- **Field metadata:** What do Amount and Completed mean?
- **Business rule:** What review threshold is being applied?
- **Historical context:** What is typical for C-208 over a comparable period?
- **Investigative evidence:** What other facts support or contradict a fraud hypothesis?

These are different forms of context and must not be drawn as interchangeable decorative icons.

#### Must show / must not imply

- Must show exactly the same transaction record feeding all three questions.
- Must show that C-208 is the customer associated with TXN-1042.
- Must show that the threshold is illustrative and configured, not a real bank policy.
- Must distinguish a rule-based review condition from an anomaly finding and a fraud conclusion.
- Must show where historical data or additional evidence is required.
- Must not equate “above threshold” with “large”, “unusual”, “suspicious” or “fraudulent”.
- Must not invent C-208's historical behaviour or investigation results.
- Must not depict a one-way “raw data becomes truth” pipeline.
- Must not imply that the record itself changes when the question changes.

#### Page 01 quality checks

- Can a beginner identify the one unchanged record and the three different questions within a few seconds?
- Is the customer association explicit?
- Does the first answer state only that the configured threshold is crossed?
- Are “cannot determine” and “not established” clearly different from a negative finding?
- Is the need for historical context and investigation visible?
- Are all values and labels identical to the companion page?
- Is the visual hierarchy still clear when viewed at phone-screen size?

---

### 14.7.3. Page 02 — Companion Explanation

**Page ID:** `FND-SP-01-P02`  
**Page title:** *What changes when we add context?*  
**Supporting line:** Data and information are closely related, but they emphasise different things.

**Learning objective:** Explain the terms and the role of context, clarify what metadata contributes, and prevent the reader from treating information as certainty.

**Core message:** Data provides recorded representations; context and purpose help us interpret those records as information. Metadata explains fields, but it does not supply every kind of context or evidence.

#### Zone A — Understand the terms

**DATA**  
Recorded representations of values, observations, events or states.

**Examples:** `25000`, `Delhi`, `10:35 AM`, `Completed`.

**INFORMATION**  
Data interpreted in context to address a particular question or purpose.

**Example question:** What transaction was recorded as completed in Delhi?  
**Example information statement:** “A transaction of ₹25,000 INR was recorded as completed in Delhi.”

Editorial qualification: This is a practical data-management distinction. Information science and information theory use broader or different definitions.

Do not imply that the information statement is automatically useful for every purpose or that it proves anything about fraud, customer behaviour or business significance.

#### Zone B — Five contextual clues

Use the same TXN-1042 record as the visual anchor. Show five concise annotations. Keep the distinctions explicit:

| Context element | Exact explanatory prompt |
|---|---|
| Meaning | What does the field represent? |
| Definition | What exactly does the value or status mean under the applicable rules? |
| Time | When was it recorded, and what time period matters to the question? |
| Comparison | Compared with what baseline, group or threshold? |
| Purpose | What question are we trying to answer? |

**Exact explanatory sentence:** “A number by itself may be difficult to interpret. Its meaning becomes clearer when we know what it measures, when it was recorded, what it relates to and why we are examining it.”

Meaning and Definition must not be illustrated as duplicates: “Amount” identifies the measured field; its business definition explains what the amount represents. “Completed” is a status value whose precise operational meaning depends on its definition.

#### Zone C — Three misconceptions, compact treatment

Present these as a small “Do not assume” strip, not three large text panels:

1. **Data ≠ meaningless raw material.** Data may already be structured, labelled, validated or transformed.
2. **Processing ≠ useful information automatically.** Processing can change data without answering a meaningful question.
3. **Information ≠ guaranteed truth.** An interpretation, alert or prediction may be useful while remaining incomplete or uncertain.

Keep the short bold statements visually prominent and the explanations brief.

#### Zone D — Metadata connection

**Purpose:** Introduce the next concept without suggesting that metadata transforms data into information.

Show these as related descriptions of one record, not as a compulsory processing pipeline:

- **RECORDED VALUE:** `25000`
- **FIELD METADATA:** Field = Amount; Currency = INR; Meaning = Transaction value.
- **OTHER RECORD CONTEXT:** Status = Completed; City = Delhi; Time = 10:35 AM.
- **INFORMATION STATEMENT:** “A transaction of ₹25,000 INR was recorded as completed in Delhi.”

**Caption:** “Metadata helps explain what a field means. Wider context and a question help us interpret the record.”

**Bridge to next concept:** “How do systems and people know what a field means? That is where Metadata comes in.”

Do not draw arrows that imply Metadata alone converts the value into the information statement. If arrows are used, use a brace, annotation or relationship line to show descriptive association rather than a transformation step.

#### Zone E — A different lens (small optional note)

“Information” has different meanings in different disciplines. In everyday data management, we often describe information as data interpreted in context. In information theory, information is treated mathematically in relation to uncertainty across possible messages; Shannon's theory deliberately abstracts away from semantic meaning.

Keep this as a small “A different lens” note. No equations, entropy lesson or DIKW pyramid on this spread.

#### Zone F — Remember it this way

**Data is what we record.**  
**Information is what we understand from it.**

Qualification: “Understanding depends on context, purpose and the evidence available.”

#### Visual composition and reading order

Use four principal visual zones, with a clear hierarchy:

1. **Top — definitions:** Two concise, side-by-side Data and Information definitions. These introduce the vocabulary, not a large competing illustration.
2. **Centre — context in action:** The recurring transaction slip surrounded by five compact contextual annotations. This is the main teaching visual and should occupy the greatest visual area.
3. **Lower band — qualifications:** The three “Do not assume” misconceptions in a compact strip. The Metadata connection sits alongside or immediately below this band, but must remain visually distinct.
4. **Footer — memory and bridge:** The closing memory statement, a small “A different lens” note if space permits, and the next-concept Metadata bridge. The Shannon note must never displace the core memory statement.

The page has multiple content components, but only one dominant visual anchor: TXN-1042. Do not render six equally weighted panels.

Retain the same transaction slip, character (if used), palette, paper texture, line quality and visual symbols from Page 01. Use blue for Data, green for Information and purple for Context/Metadata. Labels, shapes and text must carry meaning independently of colour.

#### Must show / must not imply

- Must show that data may already be structured, labelled or meaningful.
- Must show that information is interpreted in relation to a question or purpose.
- Must show that metadata explains fields but is not identical to wider business, historical or investigative context.
- Must show that information may be incomplete, misleading or uncertain.
- Must not depict Data and Information as permanently separate substances.
- Must not depict Metadata as a mandatory transformation stage between Data and Information.
- Must not present DIKW as a universal hierarchy; the DIKW pyramid is deliberately omitted.
- Must not conflate semantic information with Shannon's mathematical treatment.
- Must not imply that the descriptive transaction statement establishes unusual behaviour or fraud.

#### Page 02 quality checks

- Does the page deepen Page 01 rather than repeat its three question branches?
- Can a beginner explain the distinction between a recorded value and an interpreted statement?
- Are Meaning and Definition clearly differentiated?
- Are all five context prompts understandable and useful?
- Are the three misconceptions concise and accurate?
- Is the metadata relationship descriptive rather than transformational?
- Is the Shannon note clearly secondary?
- Does the page have one dominant visual anchor and enough whitespace?

---

### 14.7.4. Two-page teaching experience and spread-level review

The two pages must be judged together, not as independent posters.

**Intended learning journey:**

1. **Page 01 creates the question:** The reader sees one transaction and discovers that different questions require different context and evidence.
2. **Page 02 explains the mechanism:** The reader learns what Data and Information mean in this practical framing and sees five ways context supports interpretation.
3. **Page 02 qualifies the lesson:** The reader learns not to confuse recorded data with meaningless raw material, processing with understanding, or information with certainty.
4. **Page 02 opens the next door:** Metadata is introduced as a way to describe fields, not as a magic conversion step.

**Cross-page consistency rules:**

- Use the same `TXN-1042` record, customer `C-208` and exact values on both pages.
- The illustrative ₹20,000 threshold appears only on Page 01 and only as a configured review rule.
- Page 01 demonstrates different questions and evidence limits; Page 02 explains the conceptual reasons.
- Do not repeat the full three-branch example on Page 02.
- Use consistent terms: recorded data, context, question/purpose, interpretation, evidence and metadata.
- Distinguish field metadata from wider business, historical and investigative context.
- Retain the same character and visual identity across both pages if a character is used.
- The next concept is Metadata (`FND-06`).

**Spread-level acceptance questions:**

- Can a reader explain the central distinction after viewing both pages without reading every small note?
- Does Page 01 create curiosity that Page 02 resolves?
- Does Page 02 add explanatory depth rather than merely restating Page 01?
- Is the transaction record a coherent thread rather than a distracting banking example?
- Does the spread avoid suggesting that context or metadata guarantees truth?
- Is the amount of text appropriate for two landscape pages and readable at intended display size?

### 14.7.5. Research and editorial guardrails

Preserve these qualifications:

- Data are not necessarily raw, meaningless or context-free.
- Information is not merely “processed data”; processing alone does not guarantee usefulness.
- The data/information distinction is functional and context-dependent, not an absolute separation.
- Information does not guarantee truth, completeness or certainty.
- Metadata helps explain fields; it is not a substitute for business context, historical baselines or investigative evidence.
- DIKW is an influential model, not a universal law; omit the pyramid from these two pages.
- Shannon's mathematical information theory is not the same as semantic/business meaning.
- A report can be information to a person and data to a downstream system.
- A review threshold does not prove fraud.

The source register and manuscript in Section 12 remain the research basis. Any substantive change to claims must be checked against those sources before approval.

### 14.7.6. Blueprint v0.2 review record

- Blueprint version: `v0.2`
- Supersedes for production planning: `v0.1`
- Status: `DRAFT — READY FOR HUMAN REVIEW`
- Provisional blueprint score: **91/100**
- Technical accuracy: 24/25
- Clarity: 18/20
- Visual teaching effectiveness: 17/20
- Conceptual completeness: 14/15
- Practical relevance: 9/10
- Writing quality: 4/5
- Cross-reference consistency: 5/5
- Human approval: **NOT YET GRANTED**
- Image generation: **HOLD**
- Required next action: human review of both pages as one teaching experience; request changes or explicitly approve v0.2.

**Why the score is provisional:** The specification is materially clearer and more visually disciplined than v0.1, but the score cannot validate actual handwriting legibility, page density, visual hierarchy or reader comprehension. Those require a rendered prototype and reader test after approval. A score is not an approval.


---

## 14.8. Operating-system application review — 24 December 2026

**Review scope:** Apply the model-agnostic operating model, concept dependency rules, first-principles teaching test, visual-production contract and human approval gates to the existing v0.2 spread. This is an editorial audit, not a blueprint approval.

### A. Dependency and knowledge-architecture review

The canonical graph defines the arrow direction as prerequisite → concept being learned.

| Concept | Graph dependency | How this spread handles it | Review |
|---|---|---|---|
| `FND-04` Data | No essential prerequisite; `FND-02`, `FND-03`, `FND-07` are helpful | Introduces data through one transaction record and its fields | Appropriate entry point; do not expand into measurement, entity modelling or encoding lessons |
| `FND-05` Information | Essential: `FND-04` and `FND-09` Context and Meaning | Teaches Data and Information together; Page 02's five contextual clues introduce the context-and-meaning foundation | Conceptually covered, but the `FND-09` link should be made explicit in the topic's cross-reference/annotation |
| `FND-06` Metadata | Essential: `FND-04`; helpful: `FND-08` Schema and `FND-09` Context and Meaning | Page 02 gives a short metadata connection and bridge to the next spread | Correct scope; do not teach metadata fully here |
| `DQ-01` Data Quality | Essential: `FND-04` and `FND-09` | The spread establishes the language and context needed by the later Data Quality entry | Valid downstream connection; do not add a Data Quality mini-lesson |

**Dependency decision:** No graph-edge change is required. Treat `FND-09` as a foundation introduced within this spread, not as a prerequisite the reader is assumed to know already. Add an explicit cross-reference to `FND-09 Context and Meaning` in the topic record and the Page 02 context treatment. The spread remains a two-concept editorial unit (`FND-04` and `FND-05`); `FND-06` is only previewed.

### B. First-principles teaching audit

| Test | Where it appears in v0.2 | Assessment |
|---|---|---|
| Reality / problem | One transaction record contains values that cannot answer every business question by themselves | Clear and concrete |
| Need | Different questions require different definitions, baselines or evidence | Clear on Page 01; can be stated more explicitly in the Page 02 context explanation |
| Core mental model | Same record + relevant context + question/purpose → interpretation | Strong; keep it as an orientation cue, not a literal universal pipeline |
| Mechanism | Five context prompts: meaning, definition, time, comparison and purpose | Good beginner mechanism; make the `FND-09` connection explicit |
| Worked example | TXN-1042, used consistently across both pages | Strong, memorable and bounded |
| Boundary / uncertainty | Threshold crossing is not fraud; unusual behaviour cannot be determined without history; information is not guaranteed truth | Strong and unusually careful |
| Alternatives / competing lenses | Functional rather than absolute distinction; small Shannon note; DIKW deliberately omitted | Well scoped; keep Shannon note optional and secondary |
| Language / terminology | Data, Information, Context, Metadata and field definitions | Appropriate progression from concept to jargon |
| Connections | Metadata bridge; context/schema and later quality relationships | Add explicit `FND-09` link; keep other links compact |

### C. Independent review findings

These are proposed refinements for a v0.3 draft. They do not change v0.2 or its approval status.

| Priority | Finding | Proposed treatment |
|---|---|---|
| P1 — precision | Page 01 title says “Different information”, while two branches intentionally communicate that the available record cannot determine or establish the requested conclusion | Consider “Same data. Different questions. Different answers.” This describes all three outcomes more precisely; retain the supporting line about different evidence needs |
| P1 — dependency visibility | `FND-09 Context and Meaning` is essential to `FND-05` in the graph but is not named by ID in the page cross-reference | Explicitly label the Page 02 context treatment as the introduction to Context and Meaning (`FND-09`); do not add a separate panel |
| P1 — evidence distinction | Page 01 distinguishes context needed from investigative evidence, but Page 02's five clues could leave context and evidence sounding interchangeable | Add one concise distinction: “Context helps us interpret a record; evidence supports or weakens a claim.” Keep the five context clues intact |
| P2 — wording | “A transaction of ₹25,000 INR…” repeats the currency because the rupee symbol already denotes INR | Use “A transaction of ₹25,000 was recorded as completed in Delhi.” |
| P2 — density | The Shannon note is useful but non-essential to the central learning objective | Keep it explicitly optional; omit it from the rendered page if it compromises legibility or whitespace |
| P2 — memory statement | “Data is what we record” is a mnemonic, not the full definition of data | Retain only if the fuller definition remains prominent nearby; do not let the mnemonic replace the definition |

**No critical technical defect was identified in the core transaction logic.** The illustrative threshold arithmetic is correct; the three outcomes remain appropriately qualified; the metadata relationship is descriptive rather than transformational. The main improvement opportunity is to make the dependency and context-versus-evidence distinction more explicit without increasing page density.

### D. Readiness and approval gates

| Stage | Current state | Exit condition / blocker |
|---|---|---|
| Research dossier | First-draft dossier present; source register recorded | Recheck any claims changed during revision; this audit did not re-run external source verification |
| First-principles explanation | Present in the manuscript and v0.2 page pair | Author confirms the teaching framing and boundary conditions |
| Textual blueprint | v0.2 drafted; provisional 91/100 | Incorporate or reject the proposed refinements, then review the resulting version as a pair |
| Human blueprint approval | **NOT GRANTED** | Explicit approval of the exact active version |
| Image generation | **HOLD** | Remains blocked until human approval |
| Page visual QA / spread release | Not started | Separate page images, page-level review and paired review |

### E. Compact decision packet for the author

The spread is structurally sound. The limited refinements proposed in this audit have been drafted as v0.3 in Section 14.9. The author should review the revised Page 01 title, explicit `FND-09 Context and Meaning` reference, context-versus-evidence caption and currency wording. The Shannon note remains optional. **Recommended next production action:** review both v0.3 pages together and record approval or requested changes. Versions v0.1 and v0.2 remain preserved as history. Do not generate images before explicit approval.

**Audit outcome:** `v0.2 REVIEWED — MINOR REFINEMENTS RECOMMENDED — HUMAN APPROVAL STILL PENDING`. Provisional score 91/100 remains attached to v0.2 only; it is not transferred to a future version and is not an approval.


## 14.9. Concept 01 — Data vs Information: textual page blueprint v0.3

**Status: DRAFT — READY FOR HUMAN REVIEW; NOT APPROVED FOR IMAGE GENERATION.** This revision supersedes v0.1 for production planning. Version 0.1 remains the review baseline above. Both pages are specified and assessed together as one learning experience.

**Spread ID:** `FND-SP-01`  
**Blueprint version:** `v0.3`  
**Concept IDs:** `FND-04` Data; `FND-05` Information  
**Canvas:** two separate 16:9 landscape PNG images for the digital pilot; physical trim remains open.  
**Page roles:** Page 01 = demonstrate the idea; Page 02 = explain and qualify the idea.  
**Recurring example:** Transaction `TXN-1042`, associated with customer `C-208`.  
**Central idea:** Data are recorded representations of values, observations, events or states. Information is data interpreted in context to address a question or purpose. This is a practical data-management framing, not a universal definition across all disciplines.

### 14.7.1. Spread-level learning objectives

By the end of the two-page experience, the reader should be able to:

1. Explain the practical distinction between recorded data and information interpreted for a purpose.
2. Understand why the same record can support different questions and different levels of interpretation.
3. Identify the roles of field meaning, definitions, time, comparison, purpose and evidence.
4. Distinguish a recorded value, a rule-based review result, an unresolved anomaly question and a fraud conclusion.
5. Explain why information is not automatically complete, correct or certain.
6. Explain how metadata helps interpret fields without being the same as all wider context.

**Core memory statement:** “Data is what we record. Information is what we understand from it in a particular context.”

**Teaching contract:** Page 01 must make the idea understandable at a glance through one unchanged record and three questions. Page 02 must deepen understanding through definitions, contextual clues and qualifications; it must not repeat the three branches or become a miniature glossary page.

---

### 14.7.2. Page 01 — Visual Concept Board

**Page ID:** `FND-SP-01-P01`  
**Page title:** *Same data. Different questions. Different answers.*  
**Supporting line:** One recorded transaction. Three questions. Different evidence needs.

**Learning objective:** Show that the same unchanged record can be examined for different purposes, and that each answer is limited by the context and evidence available.

**Core message:** The record stays the same; the question determines what we examine and what we can responsibly conclude. The three branches show an answer, an inability to determine and a conclusion that is not established.

#### Exact approved content

**Small opening cue:** `DATA → CONTEXT → QUESTION → INFORMATION`

This is a compact orientation label, not the main diagram and not a claim that information is produced by a mandatory linear pipeline.

**Transaction record — TXN-1042**

| Field | Value |
|---|---|
| Transaction ID | TXN-1042 |
| Customer ID | C-208 |
| Amount | ₹25,000 |
| Currency | INR |
| City | Delhi |
| Time | 10:35 AM |
| Status | Completed |

Use these values exactly. The transaction is illustrative. Do not invent a date, customer profile, historical transactions, risk score or investigation outcome.

**Question 1 — Does this transaction cross the review threshold?**

- Context: Illustrative configured review threshold = ₹20,000.
- Interpretation: **Yes. ₹25,000 is ₹5,000 above the review threshold.**
- Meaning: This is a rule-based review condition, not a finding of suspicious activity or fraud.

**Question 2 — Is this transaction unusual for customer C-208?**

- Context required: Comparable transaction history for C-208 and a relevant comparison period/baseline.
- Interpretation: **Cannot determine from this record alone.**
- Meaning: A single transaction record does not establish what is normal for this customer.

**Question 3 — Is this transaction fraudulent?**

- Context required: Additional evidence, relevant risk indicators and an investigation.
- Interpretation: **This record alone cannot establish fraud.**
- Meaning: A threshold crossing or unusual pattern may prompt review; neither by itself proves fraud.

**Closing takeaway:** *The record stays the same. The question changes what we can learn—and the evidence limits what we can conclude.*

#### Visual composition and reading order

Use a clear left-to-right composition with four visual stages:

1. **Anchor — transaction slip (left, visually dominant):** Show the complete seven-field record. The amount ₹25,000 should be the most visible value; TXN-1042 and C-208 should remain legible identifiers.
2. **Question branches (centre/right):** Three clearly separated branches, each with a question, the context needed and the exact interpretation above. Keep the transaction slip visually connected to all three branches to reinforce that the record is unchanged.
3. **Evidence distinction:** Make the three outcomes visually distinct:
   - Rule met: a clear “Above threshold” result.
   - Insufficient history: “Cannot determine”.
   - Insufficient evidence for a fraud conclusion: “Not established”.
   Do not use a red warning symbol or alarm imagery that implies the customer is suspicious or guilty.
4. **Takeaway (bottom):** One memorable sentence as the closing anchor. It must not compete with the transaction slip.

The opening sequence is a small label near the title. It must not become a second large visual path.

#### Context cues — distinguish their types

If small annotations are used, label their nature explicitly:

- **Field metadata:** What do Amount and Completed mean?
- **Business rule:** What review threshold is being applied?
- **Historical context:** What is typical for C-208 over a comparable period?
- **Investigative evidence:** What other facts support or contradict a fraud hypothesis?

These are different forms of context and must not be drawn as interchangeable decorative icons.

#### Must show / must not imply

- Must show exactly the same transaction record feeding all three questions.
- Must show that C-208 is the customer associated with TXN-1042.
- Must show that the threshold is illustrative and configured, not a real bank policy.
- Must distinguish a rule-based review condition from an anomaly finding and a fraud conclusion.
- Must show where historical data or additional evidence is required.
- Must not equate “above threshold” with “large”, “unusual”, “suspicious” or “fraudulent”.
- Must not invent C-208's historical behaviour or investigation results.
- Must not depict a one-way “raw data becomes truth” pipeline.
- Must not imply that the record itself changes when the question changes.

#### Page 01 quality checks

- Can a beginner identify the one unchanged record and the three different questions within a few seconds?
- Is the customer association explicit?
- Does the first answer state only that the configured threshold is crossed?
- Are “cannot determine” and “not established” clearly different from a negative finding?
- Is the need for historical context and investigation visible?
- Are all values and labels identical to the companion page?
- Is the visual hierarchy still clear when viewed at phone-screen size?

---

### 14.7.3. Page 02 — Companion Explanation

**Page ID:** `FND-SP-01-P02`  
**Page title:** *What changes when we add context?*  
**Supporting line:** Data and information are closely related, but they emphasise different things.

**Learning objective:** Explain the terms and the role of context, clarify what metadata contributes, and prevent the reader from treating information as certainty.

**Core message:** Data provides recorded representations; context and purpose help us interpret those records as information. Metadata explains fields, but it does not supply every kind of context or evidence. This page introduces Context and Meaning (`FND-09`), an essential foundation for the Information concept in the knowledge graph.

#### Zone A — Understand the terms

**DATA**  
Recorded representations of values, observations, events or states.

**Examples:** `25000`, `Delhi`, `10:35 AM`, `Completed`.

**INFORMATION**  
Data interpreted in context to address a particular question or purpose.

**Example question:** What transaction was recorded as completed in Delhi?  
**Example information statement:** “A transaction of ₹25,000 was recorded as completed in Delhi.”

Editorial qualification: This is a practical data-management distinction. Information science and information theory use broader or different definitions.

Do not imply that the information statement is automatically useful for every purpose or that it proves anything about fraud, customer behaviour or business significance.

#### Zone B — Five contextual clues

Use the same TXN-1042 record as the visual anchor. Show five concise annotations. Keep the distinctions explicit:

| Context element | Exact explanatory prompt |
|---|---|
| Meaning | What does the field represent? |
| Definition | What exactly does the value or status mean under the applicable rules? |
| Time | When was it recorded, and what time period matters to the question? |
| Comparison | Compared with what baseline, group or threshold? |
| Purpose | What question are we trying to answer? |

**Exact explanatory sentence:** “A number by itself may be difficult to interpret. Its meaning becomes clearer when we know what it measures, when it was recorded, what it relates to and why we are examining it.”

**Context and evidence distinction:** “Context helps us interpret a record; evidence supports or weakens a claim.” Keep this as a short caption, not a sixth context panel. It connects Page 02 to Page 01's careful distinction between a review condition, an unknown customer pattern and an unestablished fraud conclusion.

Meaning and Definition must not be illustrated as duplicates: “Amount” identifies the measured field; its business definition explains what the amount represents. “Completed” is a status value whose precise operational meaning depends on its definition.

#### Zone C — Three misconceptions, compact treatment

Present these as a small “Do not assume” strip, not three large text panels:

1. **Data ≠ meaningless raw material.** Data may already be structured, labelled, validated or transformed.
2. **Processing ≠ useful information automatically.** Processing can change data without answering a meaningful question.
3. **Information ≠ guaranteed truth.** An interpretation, alert or prediction may be useful while remaining incomplete or uncertain.

Keep the short bold statements visually prominent and the explanations brief.

#### Zone D — Metadata connection

**Purpose:** Introduce the next concept without suggesting that metadata transforms data into information.

Show these as related descriptions of one record, not as a compulsory processing pipeline:

- **RECORDED VALUE:** `25000`
- **FIELD METADATA:** Field = Amount; Currency = INR; Meaning = Transaction value.
- **OTHER RECORD CONTEXT:** Status = Completed; City = Delhi; Time = 10:35 AM.
- **INFORMATION STATEMENT:** “A transaction of ₹25,000 was recorded as completed in Delhi.”

**Caption:** “Metadata helps explain what a field means. Wider context and a question help us interpret the record.”

**Bridge to next concept:** “How do systems and people know what a field means? That is where Metadata comes in.”

Do not draw arrows that imply Metadata alone converts the value into the information statement. If arrows are used, use a brace, annotation or relationship line to show descriptive association rather than a transformation step.

#### Zone E — A different lens (small optional note)

“Information” has different meanings in different disciplines. In everyday data management, we often describe information as data interpreted in context. In information theory, information is treated mathematically in relation to uncertainty across possible messages; Shannon's theory deliberately abstracts away from semantic meaning.

Keep this as a small “A different lens” note. No equations, entropy lesson or DIKW pyramid on this spread.

#### Zone F — Remember it this way

**Data is what we record.**  
**Information is what we understand from it.**

Qualification: “Understanding depends on context, purpose and the evidence available.”

#### Visual composition and reading order

Use four principal visual zones, with a clear hierarchy:

1. **Top — definitions:** Two concise, side-by-side Data and Information definitions. These introduce the vocabulary, not a large competing illustration.
2. **Centre — context in action:** The recurring transaction slip surrounded by five compact contextual annotations. This is the main teaching visual and should occupy the greatest visual area.
3. **Lower band — qualifications:** The three “Do not assume” misconceptions in a compact strip. The Metadata connection sits alongside or immediately below this band, but must remain visually distinct.
4. **Footer — memory and bridge:** The closing memory statement, a small “A different lens” note if space permits, and the next-concept Metadata bridge. The Shannon note must never displace the core memory statement.

The page has multiple content components, but only one dominant visual anchor: TXN-1042. Do not render six equally weighted panels.

Retain the same transaction slip, character (if used), palette, paper texture, line quality and visual symbols from Page 01. Use blue for Data, green for Information and purple for Context/Metadata. Labels, shapes and text must carry meaning independently of colour.

#### Must show / must not imply

- Must show that data may already be structured, labelled or meaningful.
- Must show that information is interpreted in relation to a question or purpose.
- Must show that metadata explains fields but is not identical to wider business, historical or investigative context.
- Must show that information may be incomplete, misleading or uncertain.
- Must not depict Data and Information as permanently separate substances.
- Must not depict Metadata as a mandatory transformation stage between Data and Information.
- Must not present DIKW as a universal hierarchy; the DIKW pyramid is deliberately omitted.
- Must not conflate semantic information with Shannon's mathematical treatment.
- Must not imply that the descriptive transaction statement establishes unusual behaviour or fraud.

#### Page 02 quality checks

- Does the page deepen Page 01 rather than repeat its three question branches?
- Can a beginner explain the distinction between a recorded value and an interpreted statement?
- Are Meaning and Definition clearly differentiated?
- Are all five context prompts understandable and useful?
- Are the three misconceptions concise and accurate?
- Is the metadata relationship descriptive rather than transformational?
- Is the Shannon note clearly secondary?
- Does the page have one dominant visual anchor and enough whitespace?

---

### 14.7.4. Two-page teaching experience and spread-level review

The two pages must be judged together, not as independent posters.

**Intended learning journey:**

1. **Page 01 creates the question:** The reader sees one transaction and discovers that different questions require different context and evidence.
2. **Page 02 explains the mechanism:** The reader learns what Data and Information mean in this practical framing and sees five ways context supports interpretation.
3. **Page 02 qualifies the lesson:** The reader learns not to confuse recorded data with meaningless raw material, processing with understanding, or information with certainty.
4. **Page 02 opens the next door:** Metadata is introduced as a way to describe fields, not as a magic conversion step.

**Cross-page consistency rules:**

- Use the same `TXN-1042` record, customer `C-208` and exact values on both pages.
- The illustrative ₹20,000 threshold appears only on Page 01 and only as a configured review rule.
- Page 01 demonstrates different questions and evidence limits; Page 02 explains the conceptual reasons.
- Do not repeat the full three-branch example on Page 02.
- Use consistent terms: recorded data, context, question/purpose, interpretation, evidence and metadata.
- Distinguish field metadata from wider business, historical and investigative context.
- Retain the same character and visual identity across both pages if a character is used.
- The next concept is Metadata (`FND-06`). Context and Meaning (`FND-09`) is introduced here as a supporting foundation, not a separate spread in this unit.

**Spread-level acceptance questions:**

- Can a reader explain the central distinction after viewing both pages without reading every small note?
- Does Page 01 create curiosity that Page 02 resolves?
- Does Page 02 add explanatory depth rather than merely restating Page 01?
- Is the transaction record a coherent thread rather than a distracting banking example?
- Does the spread avoid suggesting that context or metadata guarantees truth?
- Is the amount of text appropriate for two landscape pages and readable at intended display size?

### 14.7.5. Research and editorial guardrails

Preserve these qualifications:

- Data are not necessarily raw, meaningless or context-free.
- Information is not merely “processed data”; processing alone does not guarantee usefulness.
- The data/information distinction is functional and context-dependent, not an absolute separation.
- Information does not guarantee truth, completeness or certainty.
- Metadata helps explain fields; it is not a substitute for business context, historical baselines or investigative evidence.
- DIKW is an influential model, not a universal law; omit the pyramid from these two pages.
- Shannon's mathematical information theory is not the same as semantic/business meaning.
- A report can be information to a person and data to a downstream system.
- A review threshold does not prove fraud.

The source register and manuscript in Section 12 remain the research basis. Any substantive change to claims must be checked against those sources before approval.

### 14.7.6. Blueprint v0.2 review record

- Blueprint version: `v0.2`
- Supersedes for production planning: `v0.1`
- Status: `DRAFT — READY FOR HUMAN REVIEW`
- Provisional blueprint score: **91/100**
- Technical accuracy: 24/25
- Clarity: 18/20
- Visual teaching effectiveness: 17/20
- Conceptual completeness: 14/15
- Practical relevance: 9/10
- Writing quality: 4/5
- Cross-reference consistency: 5/5
- Human approval: **NOT YET GRANTED**
- Image generation: **HOLD**
- Required next action: human review of both pages as one teaching experience; request changes or explicitly approve v0.2.

**Why the score is provisional:** The specification is materially clearer and more visually disciplined than v0.1, but the score cannot validate actual handwriting legibility, page density, visual hierarchy or reader comprehension. Those require a rendered prototype and reader test after approval. A score is not an approval.


---

#### 14.9.7. v0.3 review and approval record

- Revision basis: operating-system audit dated 24 December 2026.
- Changes from v0.2: more precise Page 01 title; explicit introduction/cross-reference to `FND-09 Context and Meaning`; one concise context-versus-evidence distinction; removal of redundant currency wording.
- Shannon note remains optional and may be omitted if it harms legibility or whitespace.
- Blueprint score: **NOT YET ASSESSED**. The v0.2 score of 91/100 is not carried forward.
- Human approval: **APPROVED by the author on 24 December 2026** for the exact v0.3 two-page teaching experience.
- Approval scope: Page 01 (`FND-SP-01-P01`) and Page 02 (`FND-SP-01-P02`) textual blueprints, including their cross-page consistency rules and stated optional Shannon note.
- Image generation: **AUTHORISED** for two separate 16:9 landscape PNG prototypes.
- Blueprint score: remains **NOT YET ASSESSED**; visual quality will be evaluated against rendered-page and spread-level gates.
- Next action: generate each page separately, then assess fidelity, legibility, hierarchy, conceptual accuracy and cross-page coherence before accepting either image.


---

## 14.10. Concept-first page blueprint v0.4 — Production System v2.0

**Status:** DRAFT — AWAITING AUTHOR REVIEW.  
**Blueprint version:** v0.4  
**Reason for revision:** Apply one canonical concept per page and mandatory hand-drawn visual identity. This changes teaching allocation, not the knowledge graph. v0.4 supersedes v0.3 only if approved. The v0.3 approval remains historical.

### 14.10.1. Concept and page allocation

| Canonical concept | Concept ID | Page ID | Page title |
|---|---|---|---|
| Data | FND-04 | FND-SP-01-P01 | What do we mean by Data? |
| Information | FND-05 | FND-SP-01-P02 | When does Data become Information? |

Each page has one primary concept and one learning outcome. FND-09 Context and Meaning remains an essential foundation for Information and is introduced only as supporting context. FND-06 Metadata is a forward reference only. Do not add a Data Quality mini-lesson. TXN-1042 / C-208 remains an illustrative example, but the former three-question threshold/fraud composition is no longer the dominant design.

### 14.10.2. Page 01 — Data (FND-04)

**Page ID:** FND-SP-01-P01  
**Title:** What do we mean by Data?  
**Supporting line:** Data are recorded representations of things we observe, measure or describe.  
**Learning outcome:** The reader can explain what data are and recognise values, observations, events and states as kinds of recorded representation.  
**Core memory statement:** Data are recorded representations of values, observations, events or states.

**Teaching content**
- Definition: Data are recorded representations of values, observations, events or states.
- Show four forms with concrete examples: a measured value (₹25,000); an observation (a recorded temperature or location); an event (a transaction occurred); a state (Status = Completed).
- Use the transaction slip as one example, not the whole concept.
- Make clear that data need not be meaningless, unstructured, raw or context-free. Data may already be labelled, organised, validated or transformed.
- A small everyday-life illustration may show a measurement, written observation, event record and status.
- Do not explain Information as a second lesson. A small footer bridge may say: “A recorded value can help answer a question when we interpret it in context. Next: Information.”

**Visual composition**
- One dominant hand-drawn visual: an illustrated field notebook / observation desk / collection of recorded representations, with the transaction slip as one supporting example.
- Show real-world things being observed and recorded, without implying that all data originate from sensors or that recording is always linear.
- Use hand-drawn objects and examples, not a stack of uniform cards.
- Organic but intentional composition, hand-drawn arrows, circles, labels and marginal sketches. Concise callouts; do not turn the page into a catalogue of every data type.

**Must show / must not imply**
- Show values, observations, events and states as forms of recorded representation.
- Show that recorded data can already be structured or meaningful.
- Do not define data as inherently raw, meaningless or unprocessed.
- Do not make Information the page's second focal lesson.
- Do not invent transaction fields or alter the agreed illustrative values.

**Page QA**
Can a beginner define Data in their own words? Can they identify at least three forms of recorded representation? Is there one clear visual anchor? Does it look hand-drawn rather than like a slide or corporate infographic? Are examples clearly distinguished from the canonical definition?

### 14.10.3. Page 02 — Information (FND-05)

**Page ID:** FND-SP-01-P02  
**Title:** When does Data become Information?  
**Supporting line:** Context and purpose help us interpret what recorded data tells us.  
**Learning outcome:** The reader can explain Information as data interpreted in context to address a particular question or purpose, and recognise the limits of an interpretation.  
**Core memory statement:** Information is data interpreted in context to address a question or purpose.

**Teaching content**
- Use this practical data-management framing; note that disciplines use broader or different definitions.
- Recorded values: ₹25,000, Delhi, 10:35 AM, Completed. Question: “What transaction was recorded as completed in Delhi?” Interpretation: “A transaction of ₹25,000 was recorded as completed in Delhi.”
- Introduce only the contextual prompts needed: what does the field mean; when was it recorded; what comparison or definition matters; what question are we trying to answer?
- Distinguish context from evidence: “Context helps us interpret a record; evidence supports or weakens a claim.”
- Information is not automatically complete, useful for every purpose or guaranteed to be true.
- A compact misconception note may say: processing alone does not guarantee useful information.
- Metadata is a small forward reference only. Do not teach Metadata here.
- Omit the Shannon information-theory note from this first prototype; reconsider only if it earns space in a later technical treatment.

**Visual composition**
- One dominant hand-drawn visual: the same transaction slip being examined through a question lens / magnifying glass / contextual annotations.
- Connect the question to the interpretation. Context is an interpretive aid, not a mechanical transformation pipeline.
- Use no more than three or four concise contextual annotations.
- It must feel like a hand-drawn educator's notebook page, not a three-branch fraud decision infographic.
- Keep threshold/fraud claims out of the main composition.

**Must show / must not imply**
- Show that recorded values can be interpreted to address a question or purpose.
- Show context and field meaning.
- Distinguish interpretation from proof or certainty.
- Do not imply Metadata alone transforms data into information.
- Do not equate an interpretation, alert or prediction with truth.
- Do not make the page a second Data definition page.

**Page QA**
Can a beginner explain how context and purpose help interpret data? Does the example connect recorded values, a question and an interpretation? Is context distinguished from evidence? Is the page focused on Information alone? Is the hand-drawn identity unmistakable and text readable?

### 14.10.4. Cross-page sequence review
Page 01 answers “What is Data?” Page 02 answers “How can Data be interpreted as Information?” Page 02 builds on Page 01 through FND-09 Context and Meaning. Share visual motifs and the recurring example where useful, but do not duplicate the main teaching content. Each page must work independently and the sequence must reward reading both. No graph nodes or edges change.

### 14.10.5. External visual collaborator prompt contract
Read PROJECT_BIBLE.md Section 16 and this blueprint before generating. Required direction: “Create an original, adult-oriented, genuinely hand-drawn educational sketch-note page on warm off-white paper, like a knowledgeable educator's illustrated field notebook. Use visible organic pencil/fineliner/marker linework, hand-drawn explanatory illustrations, hand-lettered headings and short annotations, restrained pastel accents, dark ink outlines and generous breathing room. Use one dominant visual metaphor or illustration and an organic, intentional reading path. It must look drawn and annotated by a human educator—not like a corporate infographic, dashboard, PowerPoint slide, UI, worksheet template or grid of rounded cards. Do not use repeated rectangular panels as the dominant structure. Do not add unrelated concepts or invent content. Preserve the approved concept focus and exact technical facts. If exact text cannot be rendered reliably, leave clean editable space for typesetting rather than generating pseudo-text.”

Use the page-specific title, learning outcome, teaching content, visual anchor and must-not-imply rules above. Generate only one page per request.

### 14.10.6. Review and approval
- v0.4 status: APPROVED by the author on 25 December 2026.
- Score: NOT YET ASSESSED; visual quality and reader comprehension require rendered-page testing.
- Human approval: APPROVED.
- Image generation: AUTHORISED for Page 01 (Data) only as the first visual prototype.
- Page 02 (Information): wait until Page 01 establishes an accepted visual direction.
- Earlier v0.3 approval dated 24 December 2026 remains preserved as historical approval.
- Next action: generate one candidate image for FND-SP-01-P01 (Data) from the second ChatGPT account and submit the image and exact prompt for review.


## First generated visual candidate — FND-SP-01-P01 Data

- **Candidate status:** GENERATED — AWAITING AUTHOR REVIEW. Not yet an accepted book asset.
- **Concept:** Data (`FND-04`).
- **Canvas:** 1672 × 941 px, landscape, approximately 16:9.
- **Visual direction:** hand-drawn coloured-pencil / marker sketchnote on warm paper; handwritten title and annotations; organic arrows and illustrations; one page teaching Data.
- **Proposed repository path after approval:** `assets/pages/FND-04-data-v01.png`.
- **Image generation:** created in ChatGPT on 25 December 2026.
- **Exact prompt brief:** “Create one 16:9 landscape, high-resolution, full-colour, genuinely hand-drawn handwritten visual-note page titled ‘What do we mean by Data?’ on warm off-white paper. Use organic coloured-pencil and fineliner strokes, hand-lettered headings, explanatory doodles, natural arrows and generous whitespace. Explain the definition ‘Data are recorded representations of values, observations, events or states’; illustrate value (32°C), observation (sky is cloudy), event (purchase made) and state (Status: Completed), noting that these are common illustrative forms and may overlap. Include the exact illustrative transaction record TXN-1042, customer C-208, amount ₹25,000, currency INR, city Delhi, time 10:35 AM, status Completed. Explain why data are recorded and correct the misconception that data must be raw, meaningless or unstructured. End with ‘Data are what we record about the world’ and a small bridge to Information. Teach Data only; do not teach Information or Metadata. Avoid corporate infographic, PowerPoint, dashboard and card-grid styling. Keep all wording accurate and legible.”
- **Initial review note:** The candidate has a clear hand-drawn notebook feel, a readable definition, distinct illustrative examples, a concrete transaction record and a useful clarification that the four forms may overlap. It is a promising prototype, not yet approved. Check the transaction slip labels and all text at normal viewing size, and judge whether the page gives sufficient holistic understanding without overcrowding.
- **Next action:** author reviews the generated image. If accepted, commit it at the proposed path and add a direct image link to the FND-04 entry in the visual contents. If revisions are needed, generate v02; do not overwrite v01.


---

## Text-first production review — Page 02 Information (FND-05)

**Review method:** Text-only concept, teaching, cross-page, storyboard and prompt review completed before image generation. No exploratory image variants.  
**Basis:** Author-approved v0.4 blueprint, existing research dossier and Page 01 content specification. This review does not change the canonical concept graph or redefine the approved concept.

### 1. Concept and dependency review — PASS

- **Canonical scope:** Information (FND-05), practical data-management framing.
- **Essential foundations:** Data (FND-04), taught on Page 01; Context and Meaning (FND-09), introduced here only to the extent needed.
- **Forward connection:** Metadata (FND-06), one brief pointer only; no Metadata lesson.
- **No new concept IDs or graph edges.**
- **No second Data lesson:** Page 02 uses the transaction record as an input to interpretation, not as a fresh explanation of what Data are.

### 2. Teaching/content review — PASS

**Definition:** Information is data interpreted in context to address a question or purpose.

**Teaching sequence:**
1. Reuse a few recorded values from the existing illustrative transaction: ₹25,000; Delhi; 10:35 AM; Completed.
2. Ask one bounded question: “What transaction was recorded as completed in Delhi?”
3. Give the interpretation: “A transaction of ₹25,000 was recorded as completed in Delhi.”
4. Make the contextual prompts visible: What does each field mean? When was it recorded? What definition or comparison matters? What question are we answering?
5. State the boundary: “Context helps us interpret a record; evidence supports or weakens a claim.”
6. Correct the misconception: processing alone does not guarantee useful information; an interpretation is not automatically complete or certain.
7. Briefly point to Metadata as one way systems describe fields and their meaning.

**Accuracy guardrails:**
- This is a practical data-management distinction, not a universal definition across every discipline.
- Do not imply that context is a mechanical transformation step or that all data must be processed.
- Do not imply that the interpretation proves anything about fraud, unusual behaviour or customer intent.
- Do not imply that Metadata alone creates Information.
- Do not repeat Page 01's four forms of Data or its full transaction record.

### 3. Cross-page review — PASS

- Page 01 answers: “What do we mean by Data?”
- Page 02 answers: “When does Data become Information?”
- The shared transaction example provides continuity, but Page 02 adds the question, interpretation and limits.
- Page 02 does not reteach the Data definition, data forms or the misconception that data must be raw.
- Context and Meaning is introduced before it is relied upon.
- Evidence is distinguished from context rather than treated as a synonym.

### 4. Textual storyboard — READY

**Canvas:** one 16:9 landscape page.  
**Title:** “When does Data become Information?”  
**Supporting line:** “Context and purpose help us interpret what recorded data tells us.”  
**Dominant visual:** the same hand-drawn transaction slip from Page 01, now being examined through a question lens / magnifying glass. The record stays unchanged; the question and contextual annotations make the interpretation understandable.

**Natural reading path:**
1. Top: title and a compact definition.
2. Centre-left: recurring transaction slip with only the relevant recorded values: ₹25,000, Delhi, 10:35 AM, Completed.
3. Centre: a hand-drawn question lens: “What transaction was recorded as completed in Delhi?”
4. Centre-right: the interpretation, clearly labelled as an interpretation rather than proof.
5. Around the lens: no more than four short contextual prompts — field meaning; time; relevant definition/comparison; purpose/question.
6. Lower margin: context-versus-evidence distinction and a short caution that interpretation is not certainty.
7. Small footer: Metadata helps describe fields and their meaning; next concept: Metadata.

**Visual continuity:** warm off-white paper, organic pencil/fineliner/marker strokes, hand-lettered title, dark ink outlines, restrained pastel accents and generous whitespace. Retain the visual language and recurring transaction motif of Page 01 where possible, but do not copy its layout or turn this into a corporate slide.

**Space discipline:** one dominant illustration; avoid six equal panels, a radial mind map, three fraud branches or a dense technical sidebar. The Shannon note is omitted from this beginner prototype.

### 5. Exact image prompt — approved for this one-generation test

“Create one 16:9 landscape, high-resolution, full-colour, genuinely hand-drawn educational sketch-note page titled ‘When does Data become Information?’ on warm off-white paper. It should look like a knowledgeable human educator’s illustrated field notebook, with visible organic coloured-pencil and fineliner strokes, hand-lettered headings, explanatory doodles, natural arrows and generous breathing room. Use one dominant visual story: the same illustrative transaction slip from the companion Data page is being examined through a question lens or magnifying glass. Keep the recorded values unchanged and show only these relevant fields clearly: Amount ₹25,000; City Delhi; Time 10:35 AM; Status Completed. Connect the question ‘What transaction was recorded as completed in Delhi?’ to the interpretation ‘A transaction of ₹25,000 was recorded as completed in Delhi.’ Around the central illustration add no more than four concise contextual prompts: ‘What does the field mean?’, ‘When was it recorded?’, ‘Which definition or comparison matters?’, and ‘What question are we answering?’ Include the exact distinction ‘Context helps us interpret a record; evidence supports or weakens a claim.’ Add a small caution that an interpretation is not automatically complete or certain, and a brief forward link: ‘Metadata helps describe fields and their meaning.’ Teach Information only; do not reteach the definition or forms of Data, and do not teach Metadata. Do not imply fraud, unusual behaviour, customer intent, certainty, or a mechanical data-processing pipeline. Do not add a fraud threshold or invent facts. Use one organic reading path and one dominant illustration; avoid corporate infographic, dashboard, PowerPoint, worksheet, card-grid or multi-panel styling. Keep all wording accurate and legible. If exact wording cannot be rendered reliably, leave clean uncluttered space for editable typesetting rather than generating pseudo-text.”

### 6. Pre-generation decision

- Concept/dependency review: **PASS**
- Teaching/content review: **PASS**
- Cross-page review: **PASS**
- Storyboard/composition review: **PASS**
- Prompt/factual consistency review: **PASS**
- Author instruction: **one Information candidate requested**
- Generation policy: **one attempt only by default; no exploratory variants**

### 7. Candidate record — to complete after rendering

- Candidate: pending.
- Intended path after author acceptance: assets/pages/FND-05-information-v01.png
- Visual QA: pending actual rendered image.
- Author acceptance: pending.

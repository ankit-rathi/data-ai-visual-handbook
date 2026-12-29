# DNAI-055 — Master Data and Reference Data

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-055 — Master Data and Reference Data
- **Part / position:** Part 4; twelfth concept.
- **Slug:** master-and-reference-data
- **Required visual header label:** Part 4 series label not yet confirmed in PROJECT_BIBLE.md. Do not invent.
- **Prerequisites:** DNAI-003 Entities, Attributes and Relationships; DNAI-029 Data Modelling; DNAI-030 Relational Data, Tables, Keys and Constraints; DNAI-045 Data Domains and Ownership.
- **Previous and next concepts:** DNAI-054 → DNAI-055 → DNAI-056 Data Lifecycle, Retention and Archival.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / foundational.
- **Why this concept needs its own page:** Different systems often represent the same important business entities and classification values. Readers need to understand how shared records and controlled code sets reduce inconsistency.
- **One-sentence central idea:** Master data represents important shared business entities, while reference data provides controlled values or classifications used to describe and organise other data.
- **Beginner-friendly explanation / canonical definition:** Master data describes the core entities an organisation needs to recognise consistently across processes, such as customers, products, suppliers, accounts or locations. Reference data consists of agreed values used to classify or interpret other data, such as country codes, currency codes, status values or product categories. Master data answers “which important thing are we talking about?”; reference data often answers “which agreed category, code or allowed value applies?” Both require clear definitions, maintenance and appropriate sharing. Master data may contain or refer to reference values.
- **Why it matters:** If systems create conflicting versions of customers, products or status codes, processes and reports can disagree. Shared master and reference data support consistency across applications and domains.
- **One useful example:** A retailer maintains a shared product record with a stable product identifier, name and category (master data). The category uses a controlled category-code list and the sales transaction uses an agreed currency code (reference data).
- **Essential limits or common confusion:** Master data is not every large or important table, and reference data is not the same as transactional data. A single universal “golden record” is not always practical or correct. Different contexts may require multiple valid views, matching rules and explicit survivorship decisions.
- **What the reader should remember:** Master data identifies shared business entities; reference data supplies agreed codes and classifications.

### Conceptual completeness check
- Understand: distinguish master records from controlled reference values.
- Connect: relate entities, identifiers, domains and shared definitions.
- See it work: separate a product record from its category and currency codes.
- Why it matters: explain cross-system consistency and reliable integration.
- Know its limits: recognise that shared data needs context, matching and maintenance.

## 3. Boundaries and coherence
- **This page teaches:** Common master-data entities; reference code sets and classifications; identifiers; consistency across systems; matching and the idea of a trusted shared view at a high level.
- **It does not teach:** Full Master Data Management (MDM) programme design; entity resolution algorithms; detailed data modelling; all reference-data distribution patterns.
- **Earlier ideas it relies on:** Entities, modelling, keys and domains.
- **Later ideas it prepares for:** Retention/lifecycle decisions and stewardship/governance.
- **Related topics and distinction:** DNAI-003 introduces entities and attributes; DNAI-055 explains why selected entities and controlled values are managed consistently across systems. DNAI-056 concerns what happens to data over time; DNAI-057 concerns accountable practices and controls.
- **Sequence hand-off:** Once readers understand shared data, they need to consider how long it should exist, how it changes status and what happens at end of life.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** Master data describes a shared business entity; reference data supplies controlled values used to classify or interpret it.
- **Main visual or example:** Product master record linked to a category reference list and a transaction carrying an agreed currency code.
- **Natural reading path:** Business entity → master record and identifier → reference code/category → consistent use across systems.
- **Essential labels:** MASTER DATA; PRODUCT; SHARED IDENTIFIER; REFERENCE DATA; CATEGORY CODE; CURRENCY CODE.
- **Takeaway:** Shared entities and shared code lists help different systems speak consistently.
- **What must be shown:** Clear distinction between the entity record and the allowed values used to classify it.
- **What must not be implied:** All data is master data; one record always captures every truth; reference values never change.
- **What to omit:** MDM vendor architecture, matching algorithms and elaborate golden-record workflows.
- **Density intention:** One entity record and a compact controlled-value list, connected to two systems.

## 5. Companion reader page
Explain master versus transactional versus reference data, stable identifiers, code-set maintenance, duplicates and conflicting records, matching and the limits of a single golden record. Link DNAI-003, DNAI-029, DNAI-030, DNAI-045, DNAI-056 and DNAI-057.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

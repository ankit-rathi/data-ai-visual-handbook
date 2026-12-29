# DNAI-051 — Data Catalogues and Business Glossaries

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-051 — Data Catalogues and Business Glossaries
- **Part / position:** Part 4 — Organising and Managing Data; eighth concept.
- **Slug:** data-catalogues-and-business-glossaries
- **Required visual header label:** Part 4 series label not yet confirmed in PROJECT_BIBLE.md. Do not invent.
- **Prerequisites:** DNAI-011 Metadata; DNAI-012 Schemas, Semantics and Vocabularies; DNAI-046 Data Products.
- **Previous and next concepts:** DNAI-050 → DNAI-051 → DNAI-052 Data Lineage and Provenance.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Data may exist and be technically accessible while people cannot find it or understand what it means. Catalogues and glossaries address discovery and shared business language.
- **One-sentence central idea:** A data catalogue helps people discover and assess data assets, while a business glossary defines important business terms so people interpret data consistently.
- **Beginner-friendly explanation / canonical definition:** A data catalogue is an organised, searchable inventory of data assets and related information. An entry may describe what an asset contains, where it is located, who owns it, how it can be accessed, how fresh it is, its quality signals, lineage and permitted use. A business glossary is a managed collection of agreed business terms and definitions—for example, what the organisation means by an active customer, a settled payment or net revenue. A catalogue can link assets to glossary terms, but the two solve different problems: one helps people find and assess assets; the other helps them understand shared meaning.
- **Why it matters:** Without discovery and shared language, teams recreate datasets, misinterpret fields, use unsuitable sources or make decisions from apparently similar metrics that mean different things.
- **One useful example:** An analyst searches a catalogue for payment data, finds the supported Payments product, checks its owner, freshness, access conditions and lineage, then follows a glossary definition of “settled payment” to understand exactly which transactions are included.
- **Essential limits or common confusion:** A catalogue is not the data itself and does not guarantee that an asset is useful, current or correct. A glossary does not replace detailed schemas or technical metadata. Entries and definitions need ownership and maintenance; an outdated catalogue can create false confidence.
- **What the reader should remember:** Catalogues help people find and assess data; glossaries help them agree what business terms mean.

### Conceptual completeness check
- **Understand:** Distinguish asset discovery from shared business definitions.
- **Connect:** Relate metadata, data products, ownership and contracts.
- **See it work:** Follow an analyst from search to a correctly interpreted data product.
- **Why it matters:** Understand how discoverability and consistent language reduce duplication and misunderstanding.
- **Know its limits:** Recognise that documentation must be maintained and does not prove quality.

## 3. Boundaries and coherence
- **This page teaches:** Catalogue purpose and entries; technical/business metadata at a useful level; search and discovery; glossary terms, definitions and relationships; stewardship of catalogue content.
- **It does not teach:** Metadata architecture in depth; data lineage methods; quality measurement; detailed ontology or knowledge-graph engineering; a vendor catalogue product.
- **Earlier ideas it relies on:** Metadata, schemas/semantics, data products and ownership.
- **Later ideas it prepares for:** Lineage/provenance, quality, observability and governance.
- **Related topics and distinction:** DNAI-011 explains metadata as descriptive data; DNAI-051 explains how metadata is organised for discovery. DNAI-012 covers schemas and semantics as concepts; the glossary records agreed business language. DNAI-048 Data Fabric may use catalogue capabilities but is not a catalogue.
- **Sequence hand-off:** Once an asset is found and understood, readers need to know where it came from and how it was transformed.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** The catalogue answers “What data is available, where is it, and can I use it?”; the glossary answers “What does this business term mean?”
- **Main visual or example:** Analyst searches for a Payments data product in a catalogue, then follows the term “settled payment” to its shared definition.
- **Natural reading path:** Question → catalogue search/result → asset details and owner → glossary term → confident interpretation.
- **Essential labels:** DATA CATALOGUE; DATA ASSET; OWNER; ACCESS; FRESHNESS; BUSINESS GLOSSARY; SHARED DEFINITION.
- **Takeaway:** Find the asset; understand the language used to describe it.
- **What must be shown:** The catalogue and glossary are connected but distinct.
- **What must not be implied:** A catalogue stores all the data; a glossary defines every technical field; discovery guarantees fitness for purpose.
- **What to omit:** Product screenshots, exhaustive metadata taxonomies and ontology notation.
- **Density intention:** One search journey with two clearly distinguished capabilities; avoid a catalogue feature checklist.

## 5. Companion reader page
Explain catalogue entries, search and discovery, business versus technical metadata, glossary ownership, term relationships and how catalogue records link to data products, contracts and lineage. Emphasise freshness and accountable maintenance. Link DNAI-011, DNAI-012, DNAI-046, DNAI-050, DNAI-052 and DNAI-057.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

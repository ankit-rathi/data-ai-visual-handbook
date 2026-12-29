# DNAI-046 — Data Products

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-046 — Data Products
- **Part / position:** Part 4; third concept.
- **Slug:** data-products
- **Required visual header label:** Pending Part 4 series-label confirmation.
- **Prerequisites:** DNAI-033 Data Ingestion; DNAI-038 Data Pipelines and Orchestration; DNAI-044 Data Architecture; DNAI-045 Data Domains and Ownership.
- **Previous and next concepts:** DNAI-045 → DNAI-046 → DNAI-047 Data Mesh.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** A dataset or pipeline is not automatically useful to another team. Readers need a consumer-centred way to understand data as a dependable, supported offering with a purpose and clear expectations.
- **One-sentence central idea:** A data product is a deliberately managed data offering designed to help identified consumers achieve a useful outcome, with clear ownership, quality expectations, access, documentation and support.
- **Beginner-friendly explanation / canonical definition:** A data product combines data with the context and capabilities needed to use it responsibly. It starts with a consumer problem or decision, not merely with data that happens to exist. A useful data product has a defined purpose and consumers, an accountable producer, understandable meaning, appropriate access, documented expectations, quality suitable for its intended use, and a way to discover, use and get support for it. It may be a dataset, data service, API or another usable data interface; its form alone does not make it a product.
- **Why it matters:** Data can be technically available yet difficult to find, interpret, trust or use. Product thinking makes usefulness, usability and consumer outcomes explicit and creates a basis for feedback and improvement.
- **One useful example:** A payments domain publishes a daily payments data product for fraud analysts. It describes fields and definitions, refresh timing, permitted use, quality expectations, access process, owner and support route. Analysts can decide whether it fits their investigation needs and report issues.
- **Essential limits or common confusion:** A data product is not simply a table, dashboard, pipeline, catalogue entry or branded dataset. Not every dataset needs product treatment. Product status does not guarantee quality or adoption; claims must be supported by evidence and ongoing operation.
- **What the reader should remember:** A data product is data made useful and dependable for a defined consumer and purpose.

### Conceptual completeness check
- Understand: explain why data product means more than a dataset.
- Connect: connect domain ownership to consumer outcomes and dependable delivery.
- See it work: assess the payments example from a consumer's perspective.
- Why it matters: explain discoverability, usability, trust, adoption and feedback.
- Know its limits: product framing is not a guarantee of quality and should not be applied as a label to every data asset.

## 3. Boundaries and coherence
- **This page teaches:** Consumer problem and intended outcome; producer and consumer; product purpose and interface; discoverability, usability, documentation, access, ownership, quality expectations, support, feedback and lifecycle improvement.
- **It does not teach:** Generic product-management methods; detailed data-quality testing; contract syntax; catalogue implementation; observability tooling; Data Mesh as a whole.
- **Earlier ideas it relies on:** Architecture and domain ownership.
- **Later ideas it prepares for:** Data Mesh, Data Fabric, self-service platforms, contracts, catalogues, quality and observability.
- **Related topics and distinction:** DNAI-045 explains who is accountable; DNAI-046 explains what useful data offering is delivered to consumers. DNAI-050 formalises producer-consumer expectations. DNAI-051 supports discovery and shared vocabulary. DNAI-053 validates quality; DNAI-054 detects and investigates operational changes. These should connect without being retaught here.
- **Required Pass 4 integration:** Begin with consumer problem and outcome; include usefulness, fitness for purpose, discoverability, usability, trust, adoption and feedback alongside publisher responsibilities.
- **Sequence hand-off:** After defining the product, introduce an organisational approach that treats domains as accountable producers and data as a product.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** A data product connects a producer's accountable offering to a consumer's real task, supported by meaning, access, quality expectations and support.
- **Main visual or example:** A consumer using a payments data product to investigate a question; product package sits between domain producer and analyst.
- **Natural reading path:** Consumer need → domain producer → usable data product (meaning, access, quality, support) → outcome and feedback.
- **Essential labels:** CONSUMER NEED; DOMAIN / OWNER; DATA PRODUCT; MEANING; ACCESS; QUALITY EXPECTATIONS; SUPPORT; FEEDBACK.
- **Takeaway:** A data product is defined by the value and dependable use it enables—not by the data file alone.
- **What must be shown:** Consumer and intended outcome, plus product responsibilities.
- **What must not be implied:** Any dataset becomes a product by naming it; quality is perfect; every consumer has the same needs.
- **What to omit:** Product-management lifecycle frameworks, detailed schemas, contract code, dashboards of metrics and catalogue screenshots.
- **Density intention:** One producer-consumer story and a compact product boundary; use a few product attributes as supporting annotations, not a feature checklist wall.

## 5. Companion reader page
Explain product purpose, consumer fit, interfaces, documentation, access, service expectations, feedback and evolution. Include questions a consumer should ask before relying on a product and questions a producer should answer. Discuss adoption as evidence of usefulness but not as the only measure of value. Link DNAI-045, DNAI-047, DNAI-050–54 and DNAI-057.

## 6. Review and approval
- Teaching text: Draft
- Architecture and boundary review: Reviewed — Pass 4 consumer integration included
- Visual brief: Draft
- Image: Not generated
- Reader page: Not created
- Author review date: Pending

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

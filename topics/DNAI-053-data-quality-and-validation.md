# DNAI-053 — Data Quality and Validation

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-053 — Data Quality and Validation
- **Part / position:** Part 4; tenth concept.
- **Slug:** data-quality-and-validation
- **Required visual header label:** Part 4 series label not yet confirmed in PROJECT_BIBLE.md. Do not invent.
- **Prerequisites:** DNAI-008 Data Types, Values and Units; DNAI-012 Schemas, Semantics and Vocabularies; DNAI-030 Relational Data, Tables, Keys and Constraints; DNAI-046 Data Products; DNAI-050 Data Contracts and Interoperability.
- **Previous and next concepts:** DNAI-052 → DNAI-053 → DNAI-054 Data Observability.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Data being present and accessible does not make it suitable for a particular task. Readers need a practical understanding of quality dimensions, fitness for purpose and validation.
- **One-sentence central idea:** Data quality is the degree to which data is fit for a defined use, and validation checks whether data meets stated expectations.
- **Beginner-friendly explanation / canonical definition:** Data quality is not an abstract score that is identical for every situation. It depends on what someone needs the data to do. Common dimensions include accuracy, completeness, consistency, timeliness, validity, uniqueness and fitness for purpose. Validation applies checks against rules or expectations—for example, required values, allowed ranges, valid formats, unique identifiers, relationships between fields or reconciliation totals. A check can detect a problem, but passing a check does not prove every aspect of quality. Quality must be considered in context and managed across the data lifecycle.
- **Why it matters:** Poor-quality data can lead to incorrect reports, failed processes, unfair outcomes or unsafe decisions. Explicit expectations and validation help identify defects before they cause harm.
- **One useful example:** A payments product requires a transaction identifier, amount, currency and settlement status. Validation checks that identifiers are present and unique, amounts are valid for the currency, statuses are allowed and required fields are populated. A separate comparison with the source helps assess whether the values are accurate and complete.
- **Essential limits or common confusion:** Quality is not perfection, and no finite set of tests proves data is universally correct. Validity is not accuracy: a syntactically valid amount can still be wrong. Completeness depends on the task; missing values are not always defects. Quality thresholds and tolerances should reflect risk and use.
- **What the reader should remember:** Quality is fitness for purpose; validation checks data against explicit expectations.

### Conceptual completeness check
- Understand: explain fitness for purpose and name useful quality dimensions.
- Connect: relate quality expectations to contracts, products and downstream decisions.
- See it work: identify checks and what they can and cannot establish.
- Why it matters: understand consequences of poor quality and early detection.
- Know its limits: distinguish passing a check from being universally correct.

## 3. Boundaries and coherence
- **This page teaches:** Quality dimensions; fitness for purpose; rules and constraints; validation checks; thresholds, tolerances and issue handling at a conceptual level.
- **It does not teach:** Detailed statistical profiling; data observability platforms; a complete data-quality operating model; model fairness; ML data leakage or drift.
- **Earlier ideas it relies on:** Types, schemas, constraints, products and contracts.
- **Later ideas it prepares for:** Observability and stewardship/governance.
- **Related topics and distinction:** DNAI-042 tests data systems; DNAI-053 defines and checks the quality of data. DNAI-054 observes ongoing data-system behaviour and signals such as freshness, volume and schema changes; it may surface quality incidents but is not the same as validation. DNAI-087 and DNAI-086 cover specific ML risks, not general data quality.
- **Sequence hand-off:** Individual checks tell us whether data meets expectations; observability helps notice when the behaviour of data flows and products changes over time.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** Intended use sets quality expectations; validation checks selected expectations but cannot prove universal correctness.
- **Main visual or example:** A payments record passing through a small set of validation checks, with one valid-looking but inaccurate value highlighted as a limitation.
- **Natural reading path:** Intended use → quality expectations → validation checks → results and remaining uncertainty.
- **Essential labels:** INTENDED USE; QUALITY EXPECTATIONS; COMPLETENESS; VALIDITY; UNIQUENESS; ACCURACY; CHECK RESULT.
- **Takeaway:** Passing checks is evidence—not a guarantee of perfect data.
- **What must be shown:** Quality dimensions are context-dependent and validation tests explicit rules.
- **What must not be implied:** One score captures all quality; valid means accurate; missing always means wrong.
- **What to omit:** Long dimension catalogues, complex statistical tests, vendor dashboards and code.
- **Density intention:** One realistic record and a few contrasting checks; use the limitation to prevent a misleading “green tick = truth” mental model.

## 5. Companion reader page
Explain dimensions with short examples, how to select checks from intended use and risk, validation layers, thresholds, exceptions and remediation. Discuss why accuracy may require comparison with an authoritative source and why quality is continuous. Link DNAI-042, DNAI-046, DNAI-050, DNAI-054, DNAI-057, DNAI-086 and DNAI-087.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

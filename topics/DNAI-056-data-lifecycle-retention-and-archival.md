# DNAI-056 — Data Lifecycle, Retention and Archival

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-056 — Data Lifecycle, Retention and Archival
- **Part / position:** Part 4; thirteenth concept.
- **Slug:** data-lifecycle-retention-and-archival
- **Required visual header label:** Part 4 series label not yet confirmed in PROJECT_BIBLE.md. Do not invent.
- **Prerequisites:** DNAI-027 Files and Object Storage; DNAI-039 Warehouses, Data Lakes and Lakehouses; DNAI-045 Data Domains and Ownership; DNAI-055 Master Data and Reference Data.
- **Previous and next concepts:** DNAI-055 → DNAI-056 → DNAI-057 Data Stewardship and Governance.

## 2. Teaching responsibility
- **Teaching shape:** Process / lifecycle.
- **Why this concept needs its own page:** Data is not meant to be kept forever by default. Readers need a lifecycle view that connects purpose, active use, retention, archival and defensible disposal.
- **One-sentence central idea:** Data lifecycle management defines how data is created or acquired, used, maintained, retained, archived and ultimately disposed of according to its purpose, value, risk and obligations.
- **Beginner-friendly explanation / canonical definition:** Data moves through stages from creation or collection to active use, maintenance, retention, possible archival and eventual deletion or other approved disposal. Retention rules determine how long data must or should be kept for business, legal, regulatory or operational reasons. Archival moves data that is no longer used routinely into a preserved state for an identified purpose; archived data may still need protection, integrity, discoverability and controlled retrieval. Disposal removes data when it is no longer required, subject to applicable holds and obligations. Lifecycle decisions should consider copies, backups, replicas, derived data and metadata—not just the primary table.
- **Why it matters:** Keeping data indefinitely increases cost, exposure and complexity; deleting it too early can break operations or violate obligations. Clear lifecycle decisions balance usefulness, accountability, privacy, risk and cost.
- **One useful example:** A completed order record remains readily available while customer support and returns are active. Later it may move to lower-cost archival storage for a defined retention period, then be securely disposed of when the retention period ends and no legal hold applies.
- **Essential limits or common confusion:** Archival is not deletion, and moving data to cheaper storage does not automatically satisfy retention or privacy requirements. Retention periods depend on purpose and jurisdiction; do not invent universal periods. Deletion can be complicated by backups, replicas and derived datasets.
- **What the reader should remember:** Decide why data is kept, for how long, how it is protected and when it should be disposed of.

### Conceptual completeness check
- Understand: describe the lifecycle and distinguish retention, archival and disposal.
- Connect: relate purpose, ownership, storage, risk and governance.
- See it work: follow an order record from active use to archive and disposal.
- Why it matters: understand cost, exposure and obligation trade-offs.
- Know its limits: recognise holds, jurisdictional variation and copies/backup complexity.

## 3. Boundaries and coherence
- **This page teaches:** Lifecycle stages; retention purpose and triggers; archival; legal/operational holds at a conceptual level; disposal; copies, backups and derived data.
- **It does not teach:** Jurisdiction-specific retention schedules; detailed backup engineering; records-management law; cryptographic erasure implementation; privacy law in depth.
- **Earlier ideas it relies on:** Storage, architecture, ownership and shared data.
- **Later ideas it prepares for:** Stewardship and governance.
- **Related topics and distinction:** DNAI-027/DNAI-039 explain storage systems; DNAI-056 explains lifecycle decisions about data over time. DNAI-124 later covers privacy, consent and minimisation; this page includes purpose limitation and responsible disposal only as lifecycle concerns, not a full privacy lesson.
- **Sequence hand-off:** Lifecycle decisions require accountable roles, policies and oversight; the final concept brings these responsibilities together.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **What the image must make clear:** Data moves through an intentional lifecycle, and retention, archival and disposal are distinct decisions.
- **Main visual or example:** One order record progressing from active use to retained state, archive and eventual disposal, with a legal-hold branch that pauses disposal.
- **Natural reading path:** Create/collect → active use → retain → archive if needed → dispose when authorised.
- **Essential labels:** CREATE / COLLECT; USE; RETAIN; ARCHIVE; DISPOSE; HOLD / EXCEPTION.
- **Takeaway:** Keep data for a reason and a defined period—not forever by default.
- **What must be shown:** Archival preserves data; disposal removes it; holds can change the planned path.
- **What must not be implied:** Every dataset follows identical timing; archival means deletion; all backups vanish automatically.
- **What to omit:** Legal schedules, jurisdiction-specific durations, storage product names and technical erasure steps.
- **Density intention:** One clear lifecycle path with one exception branch; avoid a complex policy matrix.

## 5. Companion reader page
Explain how retention triggers are defined, how purpose and obligations influence schedules, the difference between archive and backup, how legal holds affect disposal and why copies/derived data matter. Avoid legal advice or universal retention periods. Link DNAI-027, DNAI-039, DNAI-045, DNAI-055, DNAI-057 and DNAI-124.

## 6. Review and approval
- Teaching text: Author-approved
- Architecture and boundary review: Reviewed — no architecture change proposed
- Visual brief: Author-approved
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Not started. Part 4 series label must be confirmed before visual production.

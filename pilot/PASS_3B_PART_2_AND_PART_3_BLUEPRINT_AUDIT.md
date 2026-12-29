# Pass 3B — Topic blueprint audit: DNAI-019 to DNAI-043

**Date:** 27 December 2026  
**Status:** Complete for this topic range  
**Scope:** Part 2 and Part 3 topic blueprints; teaching responsibility, prerequisites, sequence, boundaries, approval metadata, visual-brief status, image/page state and consistency with the completed Pass 7 and Pass 8 decisions.

## 1. Overall assessment

**The 25-topic sequence DNAI-019–43 remains coherent and requires no architecture change.**

The blueprints have a clear progression:
- DNAI-019–26 complete the computer/software foundation and close Part 2 with identity and access.
- DNAI-027–31 introduce file/object storage, databases, modelling and relational/non-relational data models.
- DNAI-032–38 move through SQL, ingestion, transformation, ETL/ELT, batch/streaming and orchestration.
- DNAI-039–41 distinguish analytical storage patterns, data layout and execution.
- DNAI-042–43 establish testing, deployment and ongoing operation.

The teaching responsibilities and boundary decisions recorded in Pass 7 and Pass 8 are reflected in the corresponding blueprints. No new concept, removal, split, merge or reordering is recommended.

## 2. Pass 7 — Part 2 DNAI-019–26

The integrated review record confirms that DNAI-019–26 teaching texts and visual briefs were author-approved, with DNAI-025's artwork and reader page already published. The current blueprints for DNAI-019–24 contradicted that approval state:

- Their opening status said the teaching and visual brief were still drafts and not approved.
- Their visual-brief heading still said “draft”.
- Their later Pass 7 review sections correctly recorded approval for isolated evaluation pilots.

DNAI-026 had the same stale “Visual brief — draft” heading despite its approved status.

**Correction made:** DNAI-019–24 opening status and visual-brief headings now reflect Pass 7 approval and isolated evaluation-pilot eligibility. DNAI-026's visual-brief heading is also reconciled. The wording preserves the distinction between topic-level approval and the still-pending book-wide production release.

### Teaching and boundary assessment

The Part 2 topics retain their approved responsibilities:
- Data structures complement algorithms by explaining how data is organised for operations.
- Software, applications and services distinguish task-oriented applications from capabilities exposed to other software or users.
- Networks/protocols, APIs/interfaces and distributed systems/failure remain separate concepts.
- Cloud computing is a resource-delivery model, not a synonym for the internet or distributed systems.
- Containers and serverless compare different abstractions and are not presented as mutually exclusive.
- Identity, identification, authentication, authorisation and least privilege are kept distinct.

DNAI-025 remains published with its author-approved v01 image and reader page. DNAI-026 remains approved for an isolated evaluation pilot, with no image or reader page yet.

## 3. Pass 8 — Part 3 DNAI-027–43

The Pass 8 record and the current blueprints support the same 17-topic progression. The principal distinctions remain explicit:

- DNAI-027 files/object storage vs DNAI-028 databases/DBMS.
- DNAI-029 domain modelling vs DNAI-030 relational implementation vs DNAI-031 non-relational models.
- DNAI-033 ingestion vs DNAI-034 transformation vs DNAI-035 ETL/ELT.
- DNAI-036 bounded batch processing vs DNAI-037 streaming/events/CDC.
- DNAI-038 pipeline tasks and orchestration vs DNAI-043 production deployment and operations.
- DNAI-039 analytical storage patterns vs DNAI-040 representation/layout vs DNAI-041 execution.
- DNAI-042 tests of explicit expectations vs DNAI-043 live system operation.

The cross-part hand-offs are sound:
- DNAI-026 → DNAI-027 moves from identity/access foundations to access over stored content.
- DNAI-043 → DNAI-044 moves from operating data systems to the broader organisation and architecture of data capabilities.

### Existing published artwork and pages

- DNAI-028 retains its author-approved v01 image and reader page.
- DNAI-037 retains its author-approved v01 image and reader page.

Both remain selected and no image or page changes were made.

### Evaluation-pilot eligibility

DNAI-027, DNAI-029–36 and DNAI-038–43 remain eligible for isolated evaluation-pilot generation under the approvals recorded in Pass 8. This is not book-wide production release. No candidate image should be added to `assets/` until the author uploads and approves it.

## 4. Corrections made

- Reconciled DNAI-019–24 opening approval status with the later integrated Pass 7 approval record.
- Changed DNAI-019–24 visual-brief headings from draft to approved evaluation-pilot briefs.
- Changed the DNAI-026 visual-brief heading to reflect its existing approval.
- Preserved all approved teaching decisions, topic IDs, prerequisites, image assets and reader pages.

## 5. Files changed

- `topics/DNAI-019-data-structures.md`
- `topics/DNAI-020-software-applications-and-services.md`
- `topics/DNAI-021-networks-the-internet-and-protocols.md`
- `topics/DNAI-022-apis-and-interfaces.md`
- `topics/DNAI-023-distributed-systems-and-failure.md`
- `topics/DNAI-024-cloud-computing.md`
- `topics/DNAI-026-identity-authentication-and-authorisation.md`
- `pilot/PASS_3B_PART_2_AND_PART_3_BLUEPRINT_AUDIT.md` (this record)

No approved visual note or published reader page was changed.

## 6. Pass outcome

**Pass 3B is complete.** Part 2 and Part 3 topic approval states now agree with the completed Pass 7/8 decisions. The existing teaching sequence and topic boundaries remain accepted. DNAI-025, DNAI-028 and DNAI-037 published artwork/pages are preserved; the remaining topics retain their approved evaluation-pilot eligibility.

This pass does not complete the full topic-blueprint audit. DNAI-111/112 remain for Pass 3C, and future topics must be authored against the strengthened boundary contracts in `KNOWLEDGE_ARCHITECTURE.md`.

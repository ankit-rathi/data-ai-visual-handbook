# Pass 3B — Topic blueprint audit: FND-19 to FND-43

**Date:** 27 December 2026  
**Status:** Complete for this topic range  
**Scope:** Part 2 and Part 3 topic blueprints; teaching responsibility, prerequisites, sequence, boundaries, approval metadata, visual-brief status, image/page state and consistency with the completed Pass 7 and Pass 8 decisions.

## 1. Overall assessment

**The 25-topic sequence FND-19–43 remains coherent and requires no architecture change.**

The blueprints have a clear progression:
- FND-19–26 complete the computer/software foundation and close Part 2 with identity and access.
- FND-27–31 introduce file/object storage, databases, modelling and relational/non-relational data models.
- FND-32–38 move through SQL, ingestion, transformation, ETL/ELT, batch/streaming and orchestration.
- FND-39–41 distinguish analytical storage patterns, data layout and execution.
- FND-42–43 establish testing, deployment and ongoing operation.

The teaching responsibilities and boundary decisions recorded in Pass 7 and Pass 8 are reflected in the corresponding blueprints. No new concept, removal, split, merge or reordering is recommended.

## 2. Pass 7 — Part 2 FND-19–26

The integrated review record confirms that FND-19–26 teaching texts and visual briefs were author-approved, with FND-25's artwork and reader page already published. The current blueprints for FND-19–24 contradicted that approval state:

- Their opening status said the teaching and visual brief were still drafts and not approved.
- Their visual-brief heading still said “draft”.
- Their later Pass 7 review sections correctly recorded approval for isolated evaluation pilots.

FND-26 had the same stale “Visual brief — draft” heading despite its approved status.

**Correction made:** FND-19–24 opening status and visual-brief headings now reflect Pass 7 approval and isolated evaluation-pilot eligibility. FND-26's visual-brief heading is also reconciled. The wording preserves the distinction between topic-level approval and the still-pending book-wide production release.

### Teaching and boundary assessment

The Part 2 topics retain their approved responsibilities:
- Data structures complement algorithms by explaining how data is organised for operations.
- Software, applications and services distinguish task-oriented applications from capabilities exposed to other software or users.
- Networks/protocols, APIs/interfaces and distributed systems/failure remain separate concepts.
- Cloud computing is a resource-delivery model, not a synonym for the internet or distributed systems.
- Containers and serverless compare different abstractions and are not presented as mutually exclusive.
- Identity, identification, authentication, authorisation and least privilege are kept distinct.

FND-25 remains published with its author-approved v01 image and reader page. FND-26 remains approved for an isolated evaluation pilot, with no image or reader page yet.

## 3. Pass 8 — Part 3 FND-27–43

The Pass 8 record and the current blueprints support the same 17-topic progression. The principal distinctions remain explicit:

- FND-27 files/object storage vs FND-28 databases/DBMS.
- FND-29 domain modelling vs FND-30 relational implementation vs FND-31 non-relational models.
- FND-33 ingestion vs FND-34 transformation vs FND-35 ETL/ELT.
- FND-36 bounded batch processing vs FND-37 streaming/events/CDC.
- FND-38 pipeline tasks and orchestration vs FND-43 production deployment and operations.
- FND-39 analytical storage patterns vs FND-40 representation/layout vs FND-41 execution.
- FND-42 tests of explicit expectations vs FND-43 live system operation.

The cross-part hand-offs are sound:
- FND-26 → FND-27 moves from identity/access foundations to access over stored content.
- FND-43 → FND-44 moves from operating data systems to the broader organisation and architecture of data capabilities.

### Existing published artwork and pages

- FND-28 retains its author-approved v01 image and reader page.
- FND-37 retains its author-approved v01 image and reader page.

Both remain selected and no image or page changes were made.

### Evaluation-pilot eligibility

FND-27, FND-29–36 and FND-38–43 remain eligible for isolated evaluation-pilot generation under the approvals recorded in Pass 8. This is not book-wide production release. No candidate image should be added to `assets/` until the author uploads and approves it.

## 4. Corrections made

- Reconciled FND-19–24 opening approval status with the later integrated Pass 7 approval record.
- Changed FND-19–24 visual-brief headings from draft to approved evaluation-pilot briefs.
- Changed the FND-26 visual-brief heading to reflect its existing approval.
- Preserved all approved teaching decisions, topic IDs, prerequisites, image assets and reader pages.

## 5. Files changed

- `topics/FND-19-data-structures.md`
- `topics/FND-20-software-applications-and-services.md`
- `topics/FND-21-networks-the-internet-and-protocols.md`
- `topics/FND-22-apis-and-interfaces.md`
- `topics/FND-23-distributed-systems-and-failure.md`
- `topics/FND-24-cloud-computing.md`
- `topics/FND-26-identity-authentication-and-authorisation.md`
- `pilot/PASS_3B_PART_2_AND_PART_3_BLUEPRINT_AUDIT.md` (this record)

No approved visual note or published reader page was changed.

## 6. Pass outcome

**Pass 3B is complete.** Part 2 and Part 3 topic approval states now agree with the completed Pass 7/8 decisions. The existing teaching sequence and topic boundaries remain accepted. FND-25, FND-28 and FND-37 published artwork/pages are preserved; the remaining topics retain their approved evaluation-pilot eligibility.

This pass does not complete the full topic-blueprint audit. FND-111/112 remain for Pass 3C, and future topics must be authored against the strengthened boundary contracts in `KNOWLEDGE_ARCHITECTURE.md`.

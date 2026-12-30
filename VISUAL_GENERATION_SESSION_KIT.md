# Cross-account Visual Generation Session Kit

**Project:** The Visual Handbook of Data & AI  
**Brand:** FROM DATA TO DECISIONS  
**Status:** Operational — Pass 3 complete  
**Reference lock:** VISUAL-REFERENCE-LOCK v1.1  
**Primary master:** DNAI-002 — Observation and Measurement  
**Asset:** `assets/observation-and-measurement-v02.png`  
**Immutable master commit:** `a2ad8facc687ca5826ad94e05d26596d68bfe69a`

## Purpose

Use this kit at the beginning of every image-generation session, including a new account, model, image-generation product or conversation. It is independent of chat memory.

## 1. Read the governing sources

Before generation, open the current repository versions of:

1. [Project Bible](PROJECT_BIBLE.md) — book vision, teaching and identity rules.
2. [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md) — canonical concept order and neighbours.
3. [Visual Reference Standard](VISUAL_REFERENCE_STANDARD.md) — master register and reference policy.
4. [Reusable Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md) — generation instructions.
5. The complete target topic blueprint, immediately previous and next topic blueprints, and relevant related topics named in the blueprint.
6. The target reader page, if present.

The blueprint governs teaching content. DNAI-002 governs shared visual identity. Neighbouring images support sequence continuity. The concept-specific brief governs composition. Do not blend these authorities.

## 2. Download and attach actual PNG references

**Do not proceed until the actual PNG files have been attached to the image-generation session as image inputs.** A URL, filename, prompt text or description is not an image attachment.

### Primary master — always required

[Download DNAI-002 — Observation and Measurement](https://raw.githubusercontent.com/ankit-rathi/data-ai-visual-handbook/a2ad8facc687ca5826ad94e05d26596d68bfe69a/assets/observation-and-measurement-v02.png)

Use this as the single style authority for paper, lettering, linework, palette, illustration character, brand treatment, whitespace and educator's-notebook feel. Do not copy its subject, labels, diagram or composition.

### Immediate previous and next images — required when approved artwork exists

1. Determine the target's immediate previous and next concepts from the canonical reading order in `KNOWLEDGE_ARCHITECTURE.md`.
2. Find each neighbour's currently selected approved image in `assets/README.md`.
3. Confirm its exact path/version against the topic blueprint and reader page. Do not use an archived version, evaluation candidate, rejected draft or wrong-topic image.
4. Download and attach each approved neighbour. If no approved image exists for a neighbour, record **not available — no approved artwork**; never invent a substitute.
5. Use an immutable raw URL for each file:
   `https://raw.githubusercontent.com/ankit-rathi/data-ai-visual-handbook/<COMMIT_SHA>/<ASSET_PATH>`
   Verify that the commit contains the exact selected path/version. Use a commit SHA, not `main`. If you cannot establish an immutable commit for a selected neighbour, stop and resolve the register.
6. If the target is DNAI-002 itself, do not attach the master twice; attach its approved neighbours for continuity.

### Optional secondary exemplar

At most one additional image from the [Foundational Reference Set v1.0](assets/FOUNDATIONAL_REFERENCE_SET.md) may be attached, only when it demonstrates a specific quality not sufficiently represented by the master and neighbours. State the reason. Do not attach all seven by default.

## 3. Attachment manifest

Complete this before prompting:

| Role | Concept / asset path | Version | Actually attached? |
|---|---|---|---|
| Primary master | DNAI-002 — `assets/observation-and-measurement-v02.png` | v02 | YES / NO |
| Previous continuity | [DNAI key, title, selected path] | [vNN / N/A] | YES / NO / N/A |
| Next continuity | [DNAI key, title, selected path] | [vNN / N/A] | YES / NO / N/A |
| Optional exemplar | [reason and path / none] | [vNN / N/A] | YES / NO / N/A |

Inspect the attachments in the target session and confirm they are the intended files. An upload attempt or pasted URL is not proof. If the interface cannot accept image references, stop and use an interface that can.

## 4. Copy/paste session declaration

Fill the bracketed fields and paste this into the generation session:

> We are producing one concept page for **The Visual Handbook of Data & AI**, brand **FROM DATA TO DECISIONS**.
>
> Target: **[DNAI-NNN — exact concept title]**  
> Production type: **[new topic / revision / evaluation pilot]**  
> Candidate filename: **[descriptive-topic-slug-evaluation-vNN.png or descriptive-topic-slug-vNN.png]**  
> Identity: **VISUAL-IDENTITY v1.1**  
> Prompt: **VISUAL-PROMPT v1.2**  
> Reference lock: **VISUAL-REFERENCE-LOCK v1.1**
>
> Attached references:
> - **Primary style master:** DNAI-002 — Observation and Measurement. This is the authority for the shared educator's-notebook identity.
> - **Previous / next continuity:** [identify each actual attached file and role, or state unavailable].
> - **Optional secondary exemplar:** [identify its specific purpose, or none].
>
> First confirm that you can actually see and use the attached PNGs. If any required file is missing, unreadable or unavailable as an image reference, stop and identify it. Do not generate from links or written descriptions alone.
>
> The master controls shared style, not page composition. Do not copy its subject, diagram, labels or layout. Neighbours support continuity, not content authority. Follow the approved target blueprint for teaching content and the current reusable prompt for execution. Render the exact brand **FROM DATA TO DECISIONS** and exact concept title. Do not render DNAI IDs, Part labels or page numbers. Do not introduce content assigned to another concept.
>
> Confirm the target, attachment roles and reference visibility; then review the blueprint and propose a concept-specific composition. Do not generate until the teaching brief is approved and the applicable production release gate is satisfied.

## 5. Stop conditions

Do not generate if:

- The primary master PNG is not actually attached and visible to the model.
- An approved immediate previous or next image exists but has not been supplied.
- A neighbour's selected path/version is ambiguous, wrong-topic or not verifiably immutable.
- The target blueprint, exact title or visual brief is missing or materially unresolved.
- The topic is not released under the production plan.
- The interface cannot accept required image references.
- Technical relationships, values, labels or qualifications would have to be guessed.

Report the missing item and wait. Do not lower the gate to keep production moving.

## 6. Candidate handling and evidence

Use the [Visual Acceptance and Drift-Control Rubric](VISUAL_ACCEPTANCE_RUBRIC.md) for the complete review method, blocking gates, weighted score, outcome thresholds and reusable review record. Actual images must be inspected side by side at full resolution, normal intended page size and thumbnail.

- Keep candidates outside `assets/` until author approval.
- Evaluation candidates use `<topic-slug>-evaluation-vNN.png`; they do not consume a production version number.
- Never overwrite or delete approved artwork. An approved revision receives a new version.
- Record target concept, candidate filename, date, identity/prompt/reference-lock versions, immutable master commit, neighbour paths/versions, model/interface if known, and whether each PNG was actually supplied to the model.
- Distinguish **attached and supplied** from **linked, named or described**.
- Review the actual candidate against master and neighbours at full resolution, normal page size and thumbnail. Check teaching semantics, exact wording, legibility, shared identity, concept-specific composition and sequence continuity. Prompt compliance alone is not acceptance.

## 7. Quick checklist

- [ ] Read current Project Bible, Knowledge Architecture, reference standard and prompt.
- [ ] Read target and immediate previous/next blueprints.
- [ ] Confirm target release and author-approved visual brief.
- [ ] Download the exact master from its immutable URL.
- [ ] Download selected approved previous/next images where available.
- [ ] Verify paths, versions and concept content.
- [ ] Attach actual PNGs and confirm model visibility.
- [ ] Declare the role of every attachment.
- [ ] Keep candidate outside `assets/` pending approval.
- [ ] Stop if required evidence is missing.

## Change control

DNAI-002 is the locked master. Do not silently replace it or reinterpret the educator's-notebook identity. A change requires explicit author approval, a new reference-lock version, rationale and impact review. Preserve the seven-image foundational set and use secondary exemplars selectively.

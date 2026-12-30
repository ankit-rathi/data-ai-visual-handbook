# Cross-account Visual Generation Session Kit

**Project:** The Visual Handbook of Data & AI  
**Brand:** FROM DATA TO DECISIONS  
**Status:** Operational — reference-input policy updated  
**Reference lock:** VISUAL-REFERENCE-LOCK v1.2  
**Primary master:** DNAI-002 — Observation and Measurement  
**Asset:** `assets/observation-and-measurement-v02.png`  
**Immutable master commit:** `a2ad8facc687ca5826ad94e05d26596d68bfe69a`

## Purpose

Use this kit at the beginning of every image-generation session, including a new account, model, image-generation product or conversation. It is independent of chat memory.

**Simple rule: attach the DNAI-002 master. Neighbouring PNGs are optional.** The written production system supplies the concept sequence, boundaries and teaching context; the master supplies the shared visual identity.

## 1. Read the governing sources

Before generation, open the current repository versions of:

1. [Project Bible](PROJECT_BIBLE.md) — book vision, teaching and identity rules.
2. [Knowledge Architecture](KNOWLEDGE_ARCHITECTURE.md) — canonical concept order and sequence.
3. [Visual Reference Standard](VISUAL_REFERENCE_STANDARD.md) — master register and reference policy.
4. [Reusable Visual Note Prompt](templates/VISUAL_NOTE_PROMPT.md) — generation instructions.
5. The complete target topic blueprint, relevant previous/next topic blueprints and related topics named in the target blueprint.
6. The target reader page, if present.

The target blueprint governs teaching content. DNAI-002 governs shared visual identity. Written neighbouring briefs provide sequence context. The concept-specific brief governs composition. Do not blend these authorities.

## 2. Attach the actual master PNG — mandatory

[Download DNAI-002 — Observation and Measurement](https://raw.githubusercontent.com/ankit-rathi/data-ai-visual-handbook/a2ad8facc687ca5826ad94e05d26596d68bfe69a/assets/observation-and-measurement-v02.png)

Attach this actual PNG to the image-generation session and confirm that the model can see it. It is the style authority for paper, lettering, linework, palette, illustration character, brand treatment, whitespace and educator's-notebook feel.

A URL, filename, prompt text or written description is not a substitute for attaching the actual master image. If the master cannot be supplied as an image input, stop and use an interface that supports image references.

Do not copy the master's subject, labels, diagram or composition. The master establishes visual language, not a fixed page layout.

## 3. Neighbouring images — optional, selective

Previous and next approved concept PNGs are **not routine prerequisites**, even when those images exist. Do not delay generation because an adjacent image has not been uploaded, selected or created.

Use an optional neighbour only when it materially helps with a specific purpose, such as:
- an intentionally continued illustration or visual metaphor;
- a shared diagram spanning more than one concept;
- a deliberately recurring object or character whose visual appearance must match;
- a specific continuity issue that cannot be resolved from the written blueprints.

For ordinary concept pages, the target blueprint, related written briefs and canonical learning order provide sufficient sequence context. If optional images are not attached, state that they were not supplied; do not invent or claim to have inspected their appearance.

If an explicit cross-page visual dependency exists, first check whether the approved written brief specifies it clearly enough. If yes, follow the written specification without requiring another PNG. If not, resolve the specific ambiguity before generation; request the relevant image only if it is genuinely needed. This is a concept-specific clarification, not a blanket neighbour-image gate.

When an optional image is used, verify its selected version in `assets/README.md` and topic blueprint, use an immutable commit-pinned URL, attach the actual PNG and declare its role. Never use an archived version, evaluation candidate, rejected draft or wrong-topic image.

An additional exemplar from the [Foundational Reference Set v1.0](assets/FOUNDATIONAL_REFERENCE_SET.md) is also optional. Use at most one, only to clarify a specific visual characteristic not sufficiently represented by DNAI-002.

## 4. Attachment manifest

Keep this lightweight:

| Role | Concept / asset | Required? | Supplied? |
|---|---|---|---|
| Primary style master | DNAI-002 — `assets/observation-and-measurement-v02.png` | **Yes** | YES / NO |
| Previous concept | [DNAI key, selected path, or not used] | No | YES / NO / N/A |
| Next concept | [DNAI key, selected path, or not used] | No | YES / NO / N/A |
| Additional exemplar | [specific purpose and path, or none] | No | YES / NO / N/A |

Confirm that the attached master is visible to the model. Optional images should be identified by role if supplied. Do not create a missing-reference blocker for optional images.

## 5. Copy/paste session declaration

Fill the bracketed fields and paste this into the generation session:

> We are producing one concept page for **The Visual Handbook of Data & AI**, brand **FROM DATA TO DECISIONS**.
>
> Target: **[DNAI-NNN — exact concept title]**  
> Production type: **[new topic / revision / evaluation pilot]**  
> Candidate filename: **[descriptive-topic-slug-evaluation-vNN.png or descriptive-topic-slug-vNN.png]**  
> Identity: **VISUAL-IDENTITY v1.1**  
> Prompt: **VISUAL-PROMPT v1.3**  
> Reference lock: **VISUAL-REFERENCE-LOCK v1.2**
>
> Attached references:
> - **Mandatory primary style master:** DNAI-002 — Observation and Measurement.
> - **Optional previous/next continuity images:** [identify actual attachments, or state not supplied].
> - **Optional secondary exemplar:** [identify its purpose, or none].
>
> First confirm that you can actually see the DNAI-002 master PNG. If the master is missing, unreadable or unavailable as an image reference, stop. Do not claim that a URL or written description is equivalent.
>
> Neighbouring images are optional. Do not ask for them as a routine prerequisite. Use the approved target and related written blueprints to understand sequence and avoid overlap. If a specific visual dependency genuinely cannot be resolved from those written materials, identify that exact ambiguity rather than requesting all adjacent images.
>
> The master controls shared style, not page composition. Do not copy its subject, diagram, labels or layout. Follow the approved target blueprint for teaching content and the current reusable prompt for execution. Render the exact brand **FROM DATA TO DECISIONS** and exact concept title. Do not render DNAI IDs, Part labels or page numbers. Do not introduce content assigned to another concept.
>
> Confirm the target, teaching brief and visibility of the master; then propose a concept-specific composition. Do not generate until the teaching brief is approved and the applicable production release gate is satisfied.

## 6. Stop conditions

Do not generate if:

- The mandatory DNAI-002 master PNG is not actually attached and visible to the model.
- The target blueprint, exact title or visual brief is missing or materially unresolved.
- The topic is not released under the production plan.
- A specific cross-page visual dependency is explicitly required but remains ambiguous after reviewing the written briefs.
- Technical relationships, values, labels or qualifications would have to be guessed.

**Do not stop merely because a previous or next concept PNG is missing.** Record it as not supplied and proceed from the written production context unless a specific unresolved dependency makes clarification necessary.

## 7. Candidate handling and evidence

Use the [Visual Acceptance and Drift-Control Rubric](VISUAL_ACCEPTANCE_RUBRIC.md) for the complete review method, blocking gates, weighted score, outcome thresholds and reusable review record.

- Keep candidates outside `assets/` until author approval.
- Evaluation candidates use `<topic-slug>-evaluation-vNN.png`; they do not consume a production version number.
- Never overwrite or delete approved artwork. An approved revision receives a new version.
- Record target concept, candidate filename, date, identity/prompt/reference-lock versions, immutable master commit, model/interface if known, and whether the master was actually supplied.
- Record optional neighbour/exemplar paths and whether they were supplied; write **not supplied** where applicable.
- Compare the candidate with the master at full resolution, normal intended page size and thumbnail. If optional neighbours were supplied, use them as additional continuity evidence. Also check teaching semantics, exact wording, legibility, concept-specific composition and sequence coherence against the written blueprints.
- Prompt compliance alone is not acceptance.

## 8. Quick checklist

- [ ] Read the current Project Bible, Knowledge Architecture, reference standard and prompt.
- [ ] Read the target blueprint and relevant written neighbouring/related briefs.
- [ ] Confirm target release and author-approved visual brief.
- [ ] Download and attach the exact DNAI-002 master PNG.
- [ ] Confirm that the master is visible to the image model.
- [ ] Decide whether an optional neighbour or exemplar would add concrete value.
- [ ] Record optional references as supplied or not supplied.
- [ ] Keep candidate outside `assets/` pending author approval.
- [ ] Review candidate against the master and approved teaching brief.

## Change control

DNAI-002 is the locked master. Do not silently replace it or reinterpret the educator's-notebook identity. A master change requires explicit author approval, a new reference-lock version, rationale and impact review. This policy change does not alter the master, approved artwork, teaching standards, candidate acceptance thresholds or book-wide production release gates.

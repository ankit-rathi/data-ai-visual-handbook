# Pass 02 — Companion Narration Editorial Standard and Writing Rules

**Project:** The Visual Handbook of Data & AI — From Data To Decisions  
**Scope:** Companion narration for concept reader pages; initial rollout DNAI-001–DNAI-012  
**Branch:** `main`  
**Pass outcome:** COMPLETE — reusable editorial standard established  
**Date:** 2 January 2027

## 1. Objective

Establish a practical, reusable writing standard for the short companion narration that sits with each approved visual note in its existing reader page. The aim is a complete beginner learning experience without turning the page into a conventional text-heavy chapter or duplicating the artwork in prose.

## 2. Repository evidence and alignment

Reviewed the live README, Project Bible, Book Development Roadmap, Context Handoff, Book Page Production System, Visual Acceptance Rubric, Pass 01 scope audit and representative published pages DNAI-001, DNAI-005, DNAI-006, DNAI-011 and DNAI-012.

The standard is aligned with existing governing principles:
- The artwork establishes the central mental model and primary example.
- The companion page carries fuller explanation, qualifications, secondary examples, exceptions and context.
- Concept blueprints and the canonical architecture govern meaning and boundaries.
- Each concept has one canonical reader-facing explanation; historical drafts do not create a second approved copy.
- The current page architecture and visual assets are preserved.
- Conceptual completeness matters more than equal page lengths or word counts.

## 3. Decisions established

### 3.1 Editorial promise

**The artwork makes the concept visible; the narration makes the concept understandable.**

The narration should explain what a beginner cannot safely infer from the image: reasoning, interpretation, context, qualifications, implications, exceptions and useful connections. It must deepen rather than mechanically describe the visual.

### 3.2 Audience and voice

Write for an intelligent, curious beginner with no assumed technical or professional background. Use plain, natural, adult-friendly English; explain necessary terms at first use; prefer concrete examples and direct sentences; avoid unexplained jargon, acronym clusters, promotional language and patronising simplification.

### 3.3 Length guidance

There is no fixed word count. Approximately **120–200 words** is a planning range for a typical concept, not a quota. Around 80–250 words may be appropriate depending on conceptual need. Word count is a diagnostic: it must never override accuracy, completeness, readability or complementarity. Do not pad a simple idea or remove a necessary qualification to meet a number.

### 3.4 Teaching responsibilities

The standard defines six adaptable responsibilities: orient, explain, make concrete, establish significance, qualify and connect. These are questions for the editor, not mandatory headings or a fixed page sequence. The topic blueprint determines which are essential.

### 3.5 Complementarity rules

The standard distinguishes visual-first, narration-first and intentionally shared content. It prohibits mechanical description of visible labels/arrows, silent prose repair of a misleading diagram, unsupported claims and unnecessary repetition. It also requires actual artwork inspection for a true image-to-text alignment judgement; filenames or approval metadata are not visual evidence.

### 3.6 Technical authority and boundaries

The standard formalises the authority order:
1. Canonical learning architecture for sequence, prerequisites and concept boundaries.
2. Topic blueprint for meaning, scope, examples and exclusions.
3. Verified evidence/source requirements for claims needing factual support.
4. Approved artwork as the visual communication of the selected model, not an override of technical correctness.
5. This standard for narration craft and pairing.

Meaning-changing, scope-changing or factual edits must be flagged and approved rather than silently introduced.

### 3.7 Structure and formatting

The existing reader-page Markdown structure remains canonical. Use the lightest useful combination of paragraphs, selective subheadings, bullets or numbered steps. A closing “Remember” line is optional, not compulsory. No fixed template, paragraph count or identical headings are imposed across concepts.

### 3.8 Workflow and approval

The standard explicitly separates draft, reviewed, author-approved and integrated states. The historical Part 1 Pass 06 narration package remains draft evidence and does not automatically replace existing published reader-page copy. The final page must contain one canonical explanation per concept, not two complete narrations placed together.

## 4. Canonical deliverable

Created [`COMPANION_NARRATION_STANDARD.md`](../COMPANION_NARRATION_STANDARD.md) at the repository root. This is the single reusable operational standard for companion narration. The Project Bible remains the higher-level source for enduring teaching principles; it points to this document for detailed writing rules. The README links to it as a project guide.

No separate narration folder, parallel page files, duplicate drafts or new publishing structure was created.

## 5. Quality-control checklist established

The standard includes checks across:
- Teaching responsibility and technical accuracy.
- Beginner comprehension and necessary prerequisite explanation.
- Example clarity, realism and consistency.
- Important limitations and misconception prevention.
- Artwork–narration complementarity.
- Sentence economy and proportional length.
- Sequence, neighbouring concept boundaries and transitions.
- Preservation of reader-page metadata, image paths and navigation.
- Explicit author approval for meaning-changing edits.

## 6. Pass completion and boundaries

**Completed:** a versioned, reusable editorial standard is in the repository; it is discoverable from the README; the Project Bible points to it without duplicating its rules; the Roadmap and Context Handoff record the new programme and next action.

**Not done by design:** no concept narration was rewritten or approved; no artwork was generated, changed or newly visually certified; no reader page or publication status was changed; no page layout, trim, facing-page spread or print specification was decided.

## 7. Handoff

**Next:** Pass 03 — Representative Narration Prototypes.

Select two contrasting concepts from DNAI-001–DNAI-012. Compare the existing published page copy with the historical Pass 06 draft and canonical topic blueprint, inspect the selected artwork if directly viewable, then produce prototype alternatives or a recommended synthesis under this standard. Test beginner comprehension, distinct contribution beyond the artwork, voice, proportional length and concept boundaries. Do not integrate the prototypes into published pages or claim author approval before the author accepts them.

**Pass 02 exit criteria:** standard documented; length guidance explicitly non-binding; visual/narration responsibilities separated; source-of-truth hierarchy established; page structure and approval states defined; no duplicate narration architecture introduced; canonical guide discoverable; roadmap and handoff updated. All criteria are met.

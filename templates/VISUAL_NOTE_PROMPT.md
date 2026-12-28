# Reusable prompt: create one aligned visual sketch note\n\n**Prompt version:** VISUAL-PROMPT v1.0  \n**Required identity standard:** VISUAL-IDENTITY v1.0 (author-accepted 28 December 2026)

Create one finished visual sketch-note page for **The Visual Handbook of Data & AI**.

**Repository:** https://github.com/ankit-rathi/data-ai-visual-handbook  
**Concept/topic:** [EXACT TOPIC ID AND TITLE]  
**Production type:** [NEW TOPIC / REVISION]  
**Execution mode:** [EVALUATION PILOT / PRODUCTION]\n**Identity standard:** VISUAL-IDENTITY v1.0\n**Prompt version:** VISUAL-PROMPT v1.0
**Output filename:** [PILOT CANDIDATE NAME OR EXACT APPROVED PRODUCTION FILENAME]  
**Required part/series label:** [EXACT LABEL FROM APPROVED BLUEPRINT]

## Read before creating

Read the latest:
1. `PROJECT_BIBLE.md` and `KNOWLEDGE_ARCHITECTURE.md`
2. The complete topic blueprint, including its visual brief and current approval status
3. The immediately previous and next topic blueprints; also check related topics named in the blueprint
4. The companion reader page, if present
5. Existing approved visual notes supplied as style and sequence references

The topic blueprint is the authority for teaching content. Do not invent or expand it. Distinguish approved material from drafts when reading neighbouring topics. A neighbouring draft may be used to understand sequence and avoid premature teaching; it is not authority for adding content to the image.

## Choose the correct execution mode

This prompt supports two modes. The mode must be stated explicitly at the top. Never silently change modes.

### EVALUATION PILOT — test the illustration workflow

Use this mode to test whether an approved blueprint can be translated into a visual note before the book-wide production standard is frozen.

Required gates:
1. The selected topic's teaching text is author-approved.
2. The selected topic's visual brief is author-approved.
3. Its exact series label and topic ID are confirmed.
4. The complete released VISUAL-IDENTITY v1.0 standard in PROJECT_BIBLE.md is followed.
5. Previous/next and related topics are inspected for sequence and boundaries, even if those neighbouring topics are still drafts.

An evaluation pilot does **not** require the complete book-wide audit, frozen palette/lettering/print parameters, a previously passed pilot, or a production-batch release. Those are the things the pilot is intended to help validate.

Pilot safeguards:
- Generate only from the selected topic's approved teaching text and visual brief.
- Treat unresolved visual-identity parameters as provisional; do not invent permanent book-wide rules.
- Return the image as an **evaluation candidate**, not as approved book artwork.
- Do not upload it to `assets/`, do not update the topic's production status, and do not imply that the image is publishable.
- Use an evaluation-only filename, such as `algorithms-pilot-v01.png`; do not consume or reserve the production asset version number.
- Report any visual-identity decisions the image appears to require, but do not unilaterally change the Project Bible or prompt.

If the selected topic's teaching text, visual brief or series label is not approved/confirmed, stop. An evaluation pilot is not permission to test an unapproved concept.

### PRODUCTION — create a production candidate

Use this mode only after the book-wide production release has been granted.

Before generating, verify:
1. The teaching text and topic-specific visual brief are author-approved.
2. The exact series label is confirmed in the Project Bible and topic blueprint.
3. The book-wide editorial and visual-brief audit is complete for the current production release.
4. The author-accepted VISUAL-IDENTITY v1.0 and matching VISUAL-PROMPT v1.0 are used.
5. The representative pilot has passed and the author has released the relevant production batch.
6. The requested image records the identity-guide and prompt versions used.

If any production gate is incomplete, stop before generation and report the missing gate. Do not treat topic-level approval or an evaluation pilot as a production release.

## For a new topic or a revision

- **New topic:** create the first candidate using only the approved blueprint and visual brief. Do not introduce material merely because it appears elsewhere in the book.
- **Revision:** use the specified previous approved image as the composition reference. Preserve what already works; make only the changes authorised by the revised brief. Do not redesign the page from scratch unless the brief explicitly calls for it.
- **EVALUATION PILOT:** use an evaluation-only filename and do not consume or reserve a production asset version number.
- **PRODUCTION revision:** use the exact next approved version number supplied above. Never overwrite or delete an earlier approved image.

## Page identity

- Use the exact series/part label and zero-padded topic ID from the approved blueprint.
- Display the full, exact topic title prominently as the main heading. Do not abbreviate, paraphrase, replace “and” with “&”, or hide the title in a diagram.
- Include one concise approved takeaway near the natural end of the reading path.
- Do not invent a subtitle.

## Teach the central idea — no more, no less

The image should make the topic's central idea understandable at a glance. Use the main visual to explain the idea, not decorate it. Preserve every fact, distinction, value and qualification that is essential to conceptual accuracy.

Do not try to fit the entire blueprint onto the image. Supporting explanation, secondary examples, nuance and exceptions belong on the companion reader page when the image remains accurate without them. Do not remove a qualification if doing so would make the image misleading.

## Preserve the meaning of visual relationships

Before drawing, check that the visual form preserves the meaning in the approved blueprint and brief. Arrows, direction, signs, axes, boundaries, grouping, containment, sequence, feedback and spatial placement are not decoration; they can make claims.

Pay particular attention to:
- **Direction and polarity:** an arrow must point in the mathematically or logically correct direction; do not confuse a gradient with its opposite descent direction.
- **Role and category:** distinguish an operational measurement/signal from metadata or context used to investigate it.
- **Structure and behaviour:** distinguish a linear sequence from an interconnected system with feedback.
- **Evidence and causation:** a comparison, alert or association must not be drawn or worded as proof of cause.

Do not resolve a meaning-changing ambiguity by guessing. Flag it for clarification in the blueprint or visual brief before generation.

## Composition and simplicity

- Use one dominant visual or visual story and one natural reading path.
- Include only labels and supporting details that help the reader understand that visual.
- Let the concept determine the composition; do not force a fixed grid, number of panels or recurring layout.
- Prefer short, precise wording. Avoid paragraphs, repeated definitions and duplicate diagrams.
- Keep the page balanced: whitespace should separate ideas; every included element should earn its place.
- If crowded, remove secondary content before shrinking text. If sparse, strengthen or enlarge the main visual before adding anything.
- Do not add examples, icons, decorations or labels just to fill space.
- Do not repeat an earlier concept or teach a later concept prematurely.
- The 40–70 meaningful-word range and two-to-four supporting annotations are optional guides, not targets.

**Final simplicity test:** If removing an element does not reduce understanding or accuracy, remove it. Do not simplify so far that the concept becomes vague, false or incomplete.

## Shared book style

Create an original, genuinely hand-drawn educator's-notebook page:
- Warm off-white paper; natural pencil and fineliner strokes.
- Consistent, readable hand-lettering.
- Restrained, harmonious pastel colours.
- Meaningful illustrations, diagrams and organic arrows.
- Adult-friendly, approachable and technically accurate.
- Consistent paper, palette, line quality, title/ID hierarchy and takeaway treatment across the book.

Avoid corporate infographics, PowerPoint layouts, rigid card grids, dashboards, stock icons, childish clip art, decorative filler and irrelevant props. Visual consistency does not mean identical composition.

## Output and inspection

Create one high-resolution PNG, landscape, exactly 16:9, applying VISUAL-IDENTITY v1.0 and keeping all important content inside a visible safe inset. Generate one final candidate, not exploratory variations.

Before presenting it, check:
- [ ] Exact filename, part label, ID and full title.
- [ ] Central idea is immediately understandable to a beginner.
- [ ] Main visual teaches the concept rather than decorating it.
- [ ] All wording, examples, values and claims match the approved brief.
- [ ] Arrows, directions, signs, axes, groupings and relationships preserve the intended meaning.
- [ ] Essential qualifications remain; no unsupported claims are added.
- [ ] No unnecessary detail, repeated teaching or premature content.
- [ ] Clear reading path, balanced whitespace and legible text.
- [ ] No spelling errors, pseudo-text or malformed labels.
- [ ] VISUAL-IDENTITY v1.0 is followed: cream paper, charcoal/navy linework, restrained pastel family, upper-left series-label treatment, exact full title, dominant visual and takeaway.\n- [ ] Shared visual identity is consistent without forcing a repeated layout.\n- [ ] Identity version VISUAL-IDENTITY v1.0 and prompt version VISUAL-PROMPT v1.0 are recorded.
- [ ] Image is exactly 16:9 landscape.

Inspect at full resolution, normal page size and thumbnail. Compare it beside the previous and next concepts and check the companion reader page. Report any wording that needs precise editable typesetting. Do not upload the image to `assets/` until the author approves it. A correctly named manual upload to `assets/` is author approval.

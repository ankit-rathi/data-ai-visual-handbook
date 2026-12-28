# How to Make the Book

## Purpose
Create **The Visual Handbook of Data & AI**, under **From Data To Decisions**: a clear, beautiful journey from first principles to modern AI.

## The rule
**One worthwhile concept = one complete hand-drawn sketch note = one page.**

Each page should make the reader understand the idea, why it matters, how it works and where it is useful. Include an example and important limits where they help. Do not force every concept into the same diagram or composition.

## Shared visual identity
Every page must look like part of the same book, even when its illustration and layout differ.

### Required page identity
Use this exact hierarchy on every visual note:
1. **Series/part label:** use the confirmed label for the concept's part, preserving the exact topic ID from `KNOWLEDGE_ARCHITECTURE.md` (for example, `FND-18` or `FND-111`). Do not add or remove zeroes from the topic ID.

Confirmed series labels:

| Part | Series label |
|---|---|
| Part 1 — Foundations | `FOUNDATIONS • FND-XX` |
| Part 2 — Understanding computers and software | `COMPUTERS & SOFTWARE • FND-XX` |
| Part 3 — Working with data | `WORKING WITH DATA • FND-XX` |
| Part 4 — Organising data | `ORGANISING DATA • FND-XX` |
| Part 5 — Learning from data | `LEARNING FROM DATA • FND-XX` |
| Part 6 — Machine learning | `MACHINE LEARNING • FND-XX` |
| Part 7 — Generative AI | `GENERATIVE AI • FND-XX` |
| Part 8 — Agents and AI Applications | `AGENTS & AI APPLICATIONS • FND-XX` |

Use the exact topic identifier after the separator, such as `COMPUTERS & SOFTWARE • FND-18`. These labels establish a shared visual identity; they do not change topic titles, IDs or architecture.

The series labels for Parts 4, 5 and 6 are author-confirmed and listed above. Part 9 remains unconfirmed; do not invent its label in topic briefs or images. Confirm it centrally in this Project Bible before approving its visual briefs or generating its images.
2. **Concept title:** the full, exact topic title from the blueprint, clearly the largest text on the page.
3. **Teaching visual:** the main illustration or diagram that explains the concept.
4. **Supporting labels:** concise annotations placed close to what they explain.
5. **Takeaway:** one short, clearly distinguished sentence near the bottom or natural end of the reading path.

The concept title is mandatory and must never be omitted, abbreviated to a generic word, hidden inside a small callout, or treated as an ordinary label. For example, FND-05 must visibly carry **Information** as its page title, not merely as a word inside a box. Do not invent subtitles. A short subtitle is optional only when the blueprint supplies one and it genuinely clarifies the concept.

### Consistent, not templated
- Keep the same paper feel, line quality, restrained pastel palette, hand-lettering character, title hierarchy, ID treatment, annotation style and takeaway treatment across pages.
- Vary the composition to suit the concept. Do not force identical panels, columns, boxes, arrows or a fixed number of illustrations onto every page.
- Use one dominant visual idea and a clear reading path. Supporting elements must explain that idea, not compete with it.
- Use recurring examples or characters only where the topic blueprint calls for them. Do not add a garden, character or prop simply to fill space.

### Visual density and legibility
Aim for a balanced, purposeful page—not the fullest page and not the emptiest page.
- The main visual should occupy enough space to teach at a glance; whitespace should separate ideas and make the page breathe.
- As a practical content budget, prefer one dominant visual, around two to four supporting annotations or small elements, and one takeaway. Use fewer when the idea is simple; use more only when the blueprint genuinely requires them.
- Avoid large unused areas that make a page feel unfinished. Add meaningful explanation or enlarge the main visual; never add decoration or unrelated facts just to fill space.
- Avoid dense clusters, long paragraphs, tiny handwriting, repeated definitions, decorative labels and multiple competing focal points. Simplify before shrinking text.
- Keep all text comfortably readable at normal page view, with clear contrast and safe margins.

## Consolidated visual identity baseline

**Released standard:** VISUAL-IDENTITY v1.0  
**Author acceptance:** 28 December 2026, following Readiness Pass 4.

This is the canonical shared identity. It defines recognisable book-wide invariants, not a fixed page template. The concept and approved visual brief determine composition and teaching density.

### Required identity

- **Canvas:** landscape, exactly 16:9 for every new final PNG. Keep all essential content within a visible safe inset; exact print-trim margins remain subject to the physical prototype.
- **Paper:** warm off-white/cream with subtle, natural paper texture. Texture must never interfere with text, symbols or fine diagram lines.
- **Linework:** dark charcoal/navy pencil and fineliner character; organic but controlled. Use clear visual-weight hierarchy between primary structures and secondary annotations.
- **Palette:** restrained pastel blue, green, warm yellow/orange and violet. Red is reserved for a genuine warning, contrast or negative branch when the concept calls for it. Colours have no universal fixed semantic meanings; do not force a colour legend.
- **Header zone:** one small, consistently treated series-label capsule or band, anchored in the upper-left header zone. It must contain the exact confirmed series label and exact zero-padded FND identifier. Do not invent or abbreviate labels.
- **Title:** full exact concept title, largest text on the page, dark and clearly legible hand-lettering. It sits directly below or alongside the header zone. No invented subtitle.
- **Teaching visual:** one dominant concept-led visual or visual story with a natural reading path. It must teach the central mental model, not decorate the page.
- **Annotations:** concise, legible hand-lettered labels placed close to the elements they explain. Use all-caps selectively for short technical labels, not whole sentences.
- **Takeaway:** one concise, approved takeaway near the natural end of the reading path. Use a recognisable treatment family (restrained highlight, ribbon or bordered strip); exact shape and placement may vary with composition.
- **Whitespace:** provide breathing room between ideas and around the page edge. Simplify secondary content before reducing text size. Do not fill empty space with decoration.
- **Tone:** adult, approachable, technically accurate educator's notebook—not a corporate infographic, dashboard, generic slide or childish worksheet.

### Flexible by design

The following remain concept-led: composition, reading direction, diagram type, number of panels, callouts, examples and annotations, relative use of palette colours, visual metaphor, character use and exact takeaway shape. There is no fixed word count, panel count, annotation count, text/artwork ratio or density quota.

### Legibility and technical fidelity

- Proofread exact wording, spelling, values, units, symbols and labels.
- Inspect at full resolution, normal page size and thumbnail.
- Keep text comfortably readable at normal page size; if generated lettering is unreliable, correct it with editable typesetting/overlay rather than accepting pseudo-text.
- Check that arrows, direction, signs, axes, grouping, boundaries, containment, sequence, feedback and spatial relationships preserve the approved teaching. These visual relationships make claims.
- Never trade conceptual accuracy for style, visual neatness or brevity.
- Do not imply that exact print margins or minimum type sizes have been validated before the physical print prototype.

### Identity version control

The Project Bible is the canonical identity source. The reusable prompt operationalises it and must carry a matching version reference; it must not create competing policy. A global identity change requires a new identity version and matching prompt revision, plus an impact review of affected briefs and existing assets. A local concept correction does not change the global version.

## The visual note and its companion page

The two formats have complementary responsibilities:
- **Visual note:** establish the central mental model, show the primary example and communicate the essential distinction or relationship quickly.
- **Companion reader page:** carry fuller explanations, qualifications, secondary examples, exceptions, useful context and further reading.

Do not cram every blueprint detail into the image. Do not remove a qualification that is essential to prevent a misleading interpretation. Move supporting nuance to the companion page when the central visual remains accurate without it. The image must stand on its own as a clear introduction; the reader page must deepen it rather than merely repeat it.

A useful first test is whether a beginner can identify the page's central idea within a few seconds. This is a test of hierarchy and comprehension, not a demand for superficial simplification.

## Look and feel
- Original hand-drawn educator's notebook.
- Warm paper, pencil and fineliner strokes, hand lettering and restrained colour.
- Useful diagrams and illustrations; generous whitespace.
- Adult, approachable, technically accurate and easy to read.
- Not a corporate infographic, dashboard or PowerPoint slide.
- One 16:9 landscape image per page.

## Teaching rules
1. Follow the order in KNOWLEDGE_ARCHITECTURE.md.
2. Treat the relevant topic blueprint as the source of truth for meaning, facts, examples and boundaries.
3. Explain prerequisites before relying on them.
4. Give every concept one home; do not repeat lessons assigned to other pages.
5. Use simple examples before technical complexity.
6. Be accurate about uncertainty, limitations and competing definitions.
7. Add a concept only when it genuinely improves the reader's understanding.
8. Do not sacrifice conceptual accuracy to fit a visual style or word budget.

## Conceptual completeness and learning sequence

A concept should be complete for its purpose, not exhaustive. Use these five teaching responsibilities as a depth check:

1. **Understand:** Can a beginner explain the idea in their own words?
2. **Connect:** Can they relate it to the world, an earlier idea or a wider system?
3. **See it work:** Is there a meaningful example, process or relationship?
4. **Recognise why it matters:** Is the problem it solves or the value it provides clear?
5. **Know its limits:** Are the important boundary, uncertainty or common misunderstanding clear?

These are responsibilities to satisfy, not five required sections on every page. Give each only the space the concept needs. The visual note should establish the central mental model and primary example; the companion reader page should carry necessary nuance, qualifications, secondary examples and exceptions.

Choose a teaching shape that fits the concept:
- **Foundational:** establish one idea, its meaning and a useful example or distinction.
- **Comparative / relational:** explain how connected ideas differ, relate and why the distinction matters.
- **Process / system:** show components, interactions, sequence, behaviour and relevant failure modes or limits.

These are not difficulty levels or fixed templates. A page may combine them. Do not equalise word counts, page lengths, diagram counts or visual density. Simplify the explanation, not the concept; never remove detail that is necessary for accuracy.

### Sequence and balance

- Check the concept's prerequisites and whether they have already been introduced clearly enough.
- Compare the blueprint with the previous and next concepts, and with any closely related concepts elsewhere in the book.
- Reuse an example when it creates meaningful continuity; change it when repetition obscures a new teaching responsibility.
- Refer back to earlier ideas without reteaching them. Prepare for later ideas without teaching them prematurely.
- Explain transitions between parts so the reader understands why the next stage follows.
- Judge balance by learning workload and conceptual difficulty, not by equal topic counts or identical page lengths.
- If a concept is dense, give it the explanation and visual space it needs. If it is simple, do not inflate it to match neighbouring pages.
- Split or merge topics only when the actual teaching shows a genuine overload, gap or lack of distinct mental model.

A page may be accurate in isolation and still fail as part of the book. Sequence, boundaries and hand-offs are therefore part of the teaching review, not optional polish.

## Review and approval gates

Review every image at three scales:
1. **Full resolution:** factual accuracy, spelling, exact labels, malformed text and technical details.
2. **Normal page size:** comfortable legibility, spacing and reading flow.
3. **Thumbnail:** immediate central idea, title hierarchy and dominant visual.

Also compare it with the previous and next concepts. A page can pass on its own but fail as part of the learning sequence if it repeats a lesson or introduces a later concept too early.

A page passes only when identity, teaching accuracy, composition, legibility, shared style, sequence and reader-page integration are satisfactory. A beautiful image with garbled text or a confusing reading path is not publishable.

### Semantic fidelity of diagrams and visual relationships

Check the meaning carried by the drawing, not only the words printed on it. Arrows, direction, signs, axes, boundaries, grouping, containment, sequence, feedback and spatial relationships can make factual claims. They must preserve the approved teaching text and visual brief. In particular, verify direction and polarity (for example, a gradient versus its opposite descent direction), and distinguish a measured/operational signal from supporting diagnostic context. The same applies to cause-and-effect and one-way-versus-feedback relationships.

If the brief leaves a relationship ambiguous in a way that could change the meaning, resolve it in the brief before image generation. Do not ask the image generator to infer technical semantics. Use the existing “must show” and “must not imply” lines to record only the distinctions that materially affect the concept; do not add a new mandatory form or checklist for every simple page.

The practical guidance of two to four supporting annotations and roughly 40–70 meaningful words is flexible, not a quota. Use fewer when the concept is simple; exceed the guide only when the blueprint genuinely needs it. Clarity and accuracy outrank word count.

## Production method

The project uses two deliberately separate readiness tracks: **editorial readiness** and **illustration readiness**. A topic may be fully taught, reviewed and approved without being released for image generation. Image generation is a costly production step, not a method for discovering what a concept should teach or what the book should look like.

Follow the staged, book-wide workflow in [VISUAL_PRODUCTION_PLAN.md](VISUAL_PRODUCTION_PLAN.md). Its gates apply across the project and take precedence over an individual topic's image-generation authorisation.

1. **Complete the editorial work first.** Draft and review the teaching blueprints across the learning architecture. Check each against prerequisites, neighbouring concepts, related topics, boundaries and the five teaching responsibilities. Approve teaching text before approving its visual brief.
2. **Prepare all visual briefs.** Each brief must be grounded in approved teaching, identify the central mental model, primary example, essential wording, reading path and deliberate omissions, and be checked against adjacent topics. Do not generate images to resolve an editorial uncertainty.
3. **Apply the released shared visual identity.** Use VISUAL-IDENTITY v1.0 and the matching reusable prompt revision. Reopen the identity only if a material cross-concept defect or physical-production finding justifies a new version.
4. **Run a cross-book readiness audit.** Check the complete set of teaching texts, visual briefs and labels for contradictions, terminology drift, repeated compositions, missing hand-offs and inconsistent instructions. Resolve global issues centrally and update affected briefs before generating.
5. **Validate with a small, representative pilot.** Begin with one evaluation-only image from an author-approved topic whose teaching text, visual brief and series label are confirmed. This first candidate tests the workflow and provisional identity; it does not require the pilot to have already passed. Review it, refine the provisional standards with the author, then generate two further approved concepts with different visual demands. Inspect all three at full resolution, normal page size and thumbnail, and compare them with one another and neighbouring concepts. Evaluation candidates are not production assets and must not be uploaded to `assets/`.
6. **Freeze the production standard.** After all representative pilot candidates have been reviewed and the author accepts the pilot, incorporate justified findings into the Project Bible and reusable prompt; assign explicit versions. Re-audit affected briefs. Do not begin production until the author accepts the pilot and the standard.
7. **Generate in controlled batches.** Use only the frozen identity/prompt versions and approved topic briefs. Keep batches small enough to inspect and correct before proceeding. Record the versions used for each candidate.
8. **Inspect, approve and publish.** Check accuracy, exact identity text, spelling, legibility, composition, sequence and companion-page integration. Only author-approved PNGs enter the assets folder; preserve earlier approved versions and use the next version number for revisions. Update topic status, reader page and project status without changing the canonical TOC unless a genuine learning-architecture issue is found.

Continue sequential text authoring while visual work is underway. Do not make the completion of image generation a dependency for drafting the next concept.

The operational gates, readiness definitions, pilot criteria and change-control rules are maintained in [VISUAL_PRODUCTION_PLAN.md](VISUAL_PRODUCTION_PLAN.md). Keep this plan aligned with the standards here; it does not replace the canonical learning map.

## Ownership
AI can help research, explain, challenge and illustrate. The author decides what belongs in the book and approves the final pages.

## Format and file naming
The working digital format is one 16:9 landscape PNG per page.

A manually uploaded PNG in `assets/` using the correct topic filename is treated as author-approved **when the visible content actually matches that topic**. Filename and upload convention do not override a demonstrable wrong-topic, corrupted or mismatched image. If an integrity check finds such a mismatch, preserve the original file unchanged for traceability, exclude it from the reader page, mark the affected page as publication-blocked, and record the correction needed. Do not delete or overwrite the mismatched file.

Reader-facing Markdown pages use the architecture's three-digit position followed by an underscore and a lowercase, hyphen-separated slug: `pages/NNN_slug.md`. Examples include `pages/018_algorithms.md` and `pages/112_human-centred-ai-applications-and-interaction.md`. The `topic_id` in front matter remains the exact `FND-XX` identifier. Do not use an unnumbered `pages/[slug].md` path. Do not ask for separate approval or mark a correctly named manual upload as unauthorised. If an image is present there, update the topic status and related documentation to reflect approval. Keep drafts outside `assets/`. Use this filename pattern:
`<topic-slug>-v01.png`

Use lowercase words separated by hyphens, for example `data-v01.png` and `information-v01.png`. Increase the version only when a revised image is approved.

## Part-level overview and recap pages

Every Part has two additional reader-facing learning pages, separate from the concept pages:

- **Overview:** appears before the Part's concepts. It explains why the Part matters, the questions it addresses, the route through its concepts, what the reader should be able to understand by the end, and why the next Part follows.
- **Recap:** appears after the Part's concepts. It reconstructs the Part's central mental model, connects important ideas, clarifies distinctions and limits, and identifies what the reader can now explain or do.

These pages are not additional concepts. They do not receive FND identifiers, do not change the canonical concept count, and do not require a separate concept PNG in `assets/`. They may use a small map or visual motif if it improves orientation or synthesis, but must not become decorative filler or a duplicate concept illustration.

The overview must orient without teaching every concept in advance. The recap must synthesise rather than repeat the overview or list every topic as a glossary. Both should fit one landscape book page without imposing a rigid word count or identical layout.

Store them in `parts/part-NN-overview.md` and `parts/part-NN-recap.md`. Keep them marked as editorial drafts until the relevant Part's scope and teaching content have passed review and the author approves them. Draft an overview once the Part's scope and sequence are stable; finalise its recap only after the Part's teaching content is coherent and approved.

The templates are `templates/PART_OVERVIEW_TEMPLATE.md` and `templates/PART_RECAP_TEMPLATE.md`; current status is tracked in `parts/README.md`.

## Reader-facing concept pages

- Every concept with an author-approved visual note has a published reader-facing Markdown page under `pages/`.
- A published page embeds the selected, author-approved PNG using a relative image link. Its front matter records the topic ID, exact title, publication status, visual status, selected image path and source blueprint.
- The companion explanation deepens the visual note. It should explain the central idea in clear prose, develop the primary example, add necessary qualifications and limits, and connect the concept to its place in the learning journey. It must not merely repeat the image or reproduce the entire authoring blueprint.
- Page depth is concept-led. Do not impose equal word counts, identical section headings or a fixed paragraph structure. A simple concept may need a short explanation; a complex concept may need more.
- Use consistent navigation: link to the canonical Table of Contents, the previous concept and the next concept. Link to an adjacent reader page when it exists; otherwise link to the canonical learning architecture rather than to an authoring blueprint. Never send readers from navigation into `topics/`.
- Files retained in `pages/` before they are ready for publication must be explicitly marked `page_status: editorial-placeholder` and must say that they are not yet published. Do not describe them as completed reader pages or imply that an image exists.
- Published pages use `page_status: published`; their `visual_status` is `author-approved`. Keep status metadata truthful and consistent with the actual selected image file.
- `topics/` is the authoring blueprint; `pages/` is the reading/navigation layer; `assets/` contains approved image assets.
- `KNOWLEDGE_ARCHITECTURE.md` is the single complete Table of Contents and learning map. The README is project orientation and links to the architecture and concept Markdown pages, not directly to PNGs.

Print size, paper and binding can be decided after the pilot.


## Book-wide page system

The standards in this Project Bible apply to the complete publication, not only concept visual notes. Use [BOOK_PAGE_PRODUCTION_SYSTEM.md](BOOK_PAGE_PRODUCTION_SYSTEM.md) as the governing inventory, page-type framework and universal lifecycle. Every included page—from cover, title and copyright pages through preface, book overview, TOC, Part pages, concept pages, whole-book concluding recap and back matter—must have a defined reader purpose, content blueprint, visual/layout brief, identity treatment and explicit readiness decision.

Do not force non-concept pages into the concept teaching-blueprint format. Apply the appropriate page-type brief and review criteria. The existing hand-drawn warm-paper identity is the distinctive learning-page language; the wider publication may use restrained editorial typography and layout, provided it remains recognisably coherent with the book. Optional elements must earn their place and may be deliberately omitted.

The page register is maintained in [book-pages/README.md](book-pages/README.md). The reusable non-concept page record is [templates/BOOK_PAGE_TEMPLATE.md](templates/BOOK_PAGE_TEMPLATE.md). The canonical concept sequence remains KNOWLEDGE_ARCHITECTURE.md; the publication TOC must additionally include the approved front matter, Part pages and back matter.


## Simplicity with sufficient depth

**Simplicity is the ultimate sophistication.** Prefer the clearest explanation, the smallest effective structure and the most direct visual teaching path. Remove jargon, repetition, decorative complexity and process overhead when they do not improve understanding.

Simplicity is not oversimplification. Retain every distinction, example, step, diagram, qualification and technical detail a beginner needs to form a correct mental model. Add complexity only when it earns its place by making the concept clearer or more accurate. Never shorten an explanation or strip a visual note merely to make it look simple. A simple concept should remain simple; a difficult concept must receive enough space and explanation to be understood.

Apply this principle to both halves of each learning unit:
- **Visual note:** make the central mental model quickly graspable, using one dominant teaching idea and only the supporting detail that clarifies it.
- **Companion reader page:** deepen the visual note with the necessary reasoning, example, context, qualifications and limits. Do not merely repeat the image, and do not assume the image can carry every nuance.

Apply the same discipline to the repository and production process: maintain one source of truth for each kind of information, avoid duplicate records and templates, and add governance only when it prevents a real quality or coordination failure.

## Recurring vision and coherence audit

Run a formal Vision & Coherence Audit at the checkpoints defined in [BOOK_DEVELOPMENT_ROADMAP.md](BOOK_DEVELOPMENT_ROADMAP.md). The audit checks the actual repository and book against the full vision, including first-principles teaching, simplicity with sufficient depth, concept boundaries, visual-note/companion-page complementarity, identity coherence, whole-publication completeness and truthful statuses. Record verified alignment, issues, changes, decisions left unchanged and unresolved items. The audit must not become ceremonial process overhead.

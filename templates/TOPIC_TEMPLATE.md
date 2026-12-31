# Topic Blueprint Template

> Use one blueprint for one worthwhile concept. It is the source of truth for the page's teaching content; the reader page and visual note serve different purposes.

## 1. Identity and place in the book
- Permanent book-wide concept ID: `DNAI-NNN` (three digits; stable and independent of Part, reading order and page number)
- Part membership (repository metadata; not displayed on artwork):
- Topic ID and exact title:
- Canonical reading position (mutable metadata; not encoded in the concept ID):
- Slug:
- Prerequisites:
- Previous and next concepts:

## 2. Teaching responsibility
- Teaching shape: Foundational / Comparative or relational / Process or system (choose what fits; combine if useful):
- Why this concept needs its own page:
- One-sentence central idea:
- Beginner-friendly explanation / canonical definition:
- Why it matters:
- One useful example:
- Essential limits or common confusion:
- What the reader should remember:

### Conceptual completeness check
- Understand: what should the reader be able to explain in their own words?
- Connect: what earlier idea, real-world situation or wider system does it connect to?
- See it work: what example, process or relationship makes it concrete?
- Why it matters: what problem does it solve or why is it useful?
- Know its limits: what boundary, uncertainty or misunderstanding must be clear?

These are prompts, not five mandatory page sections. Address only what is relevant, with enough depth for accuracy and understanding.

## 3. Boundaries and coherence
- This page teaches:
- It does not teach:
- Earlier ideas it relies on (do not repeat):
- Later ideas it prepares for (do not teach early):
- Related topics and how this page differs from them:
- What prerequisite understanding does this page rely on, and where was it taught?
- What should this page prepare the reader to understand next without teaching it early?
- Does the previous-to-current-to-next sequence form a coherent hand-off?
- Are examples being reused intentionally or repeated without adding learning value?
- Possible gap or overlap found in the architecture review:
- Decision: keep as-is / adjust this topic / propose an architecture change:

## 4. Visual brief
- What the image must make clear:
- Main visual or example:
- Natural reading path:
- Essential labels, values or wording:
- Takeaway:
- What must be shown:
- What must not be implied:
- What to omit:
- Density intention and why:

**Simplicity test:** If an element is removed, does the central idea become unclear or inaccurate? If not, remove it. Keep supporting detail only when it earns its place.

## 5. Companion reader page
- What needs fuller explanation:
- Useful qualifications, secondary examples or exceptions:
- Related pages to link:
- What the image should not be forced to carry:

## 6. Review and approval
- Teaching text: Draft / In review / Author-approved
- Architecture and boundary review: Not reviewed / Reviewed / Change proposed
- Visual brief: Draft / In review / Author-approved
- Image: Not generated / Evaluation candidate / Author-approved / Revision requested
- Reader page: Not created / Editorial placeholder / Draft / Published
- Author review date:

## 7. Production record (complete only when image work begins)

- Execution mode: Evaluation pilot / Production
- Identity baseline: provisional repository commit or released identity version
- Reusable prompt: repository commit or released prompt version
- Visual reference lock: `VISUAL-REFERENCE-LOCK v1.2` (or the current governing version)
- Master reference: exact asset path, version, immutable Git commit URL and SHA-256
- Master image actually supplied to generator: Yes / No (if No, generation is not compliant)
- Previous approved image reference: path/version, or unavailable with reason
- Next approved image reference: path/version, or unavailable with reason
- Additional visual reference(s), if any: path/version and reason
- Image model/interface (if known):
- Generation date:
- Evaluation candidate filename/location (keep outside `assets/` until author approval):
- Selected approved image path and version:
- Direct comparison with master and neighbours: Pass / Revise / Not performed
- Visual deviations and disposition:
- Image review / author-approval date:

Keep this section concise. Do not claim a candidate is approved before the author has accepted it and uploaded the correctly named PNG to `assets/`.

## Files
- Blueprint: `topics/DNAI-NNN-[slug].md`
- Reader page: `pages/NNN_slug.md` (for example, `pages/018_algorithms.md` or `pages/112_human-centred-ai-applications-and-interaction.md`)
- Approved image: `assets/[slug]-v01.png`

**Approval rule:** Only a correctly named PNG manually uploaded to `assets/` is treated as author-approved. Preserve earlier approved versions; use the next version number for a revision.

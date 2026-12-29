# Visual Note Root-Cause Analysis and Deferred Rework Register

**Date:** 28 December 2026  
**Scope:** Author-uploaded evaluation images for DNAI-044, DNAI-054 and DNAI-064  
**Reviewed assets:** `assets/data-architecture-v01.png`, `assets/data-observability-v01.png`, `assets/calculus-gradients-and-optimisation-v01.png`  
**Purpose:** Trace visual defects to the earliest responsible layer, make proportionate framework corrections and preserve the remaining image work for the next available image-generation window.

## 1. Executive finding

The three images do not point to one common failure. The primary issue is a weak hand-off between conceptual meaning and its visual encoding:

- **DNAI-044:** the teaching blueprint is sound. The brief mentions feedback and connected capabilities, but it does not make the feedback relationship a sufficiently explicit non-negotiable. The generated map therefore reads more like a linear pipeline than an evolving architecture. This is a limited concept-level translation issue, not a reason to redesign the page.
- **DNAI-054:** the image follows an ambiguity already present in the teaching blueprint and visual brief. Lineage/dependency information is grouped with behavioural signals such as freshness, volume, schema and distribution. Lineage is more useful here as diagnostic context for tracing upstream causes and downstream impact. The image also makes the takeaway stronger than the approved brief.
- **DNAI-064:** the teaching explanation correctly defines the gradient as the direction of steepest local increase. The visual brief then asks for a downhill arrow while listing `GRADIENT` as its label. That is a direct contradiction in the visual specification. The image exposes the contradiction; it did not originate in the teaching explanation.

The shared visual identity is a separate, expected pilot finding. The samples are recognisably hand-drawn and warm, but title, series-label and takeaway treatments vary. The Project Bible intentionally leaves some of those details provisional until the pilot is compared as a set. The right response is to validate a small number of identity invariants—not to standardise every composition.

**Overall root cause:** our gates checked the accuracy of wording and the presence of requested visual elements, but did not explicitly require the meaning of arrows, directions, groupings and diagram relationships to be checked against the source teaching. A compact semantic-fidelity check is now added to the existing framework.

## 2. Findings by image

| Topic | What is sound | Observed gap | Primary root cause | Severity / response |
|---|---|---|---|---|
| **DNAI-044 — Data Architecture** | Accurate high-level components; needs, sources, flows, platforms and consumers are easy to follow; shared controls are correctly cross-cutting; no vendor dependence. | The page reads as a mostly one-way sequence. The approved brief's feedback and evolving-decision aspect is not visible. Shared meaning/domain capability could also be more apparent, but adding it risks overloading the page. | **Visual-brief prioritisation and image execution.** The brief mentions feedback in the reading path but does not state clearly that the architecture must not be read as a one-way pipeline. No material teaching-text error found. | **Low.** Keep v01. A v02 is optional, not required: add one restrained feedback relationship only if it improves the mental model without crowding the page. Do not expand into an enterprise-architecture poster. |
| **DNAI-054 — Data Observability** | The normal-versus-unexpected behaviour sequence is clear; the late/low-volume example is concrete; freshness, volume, schema and distribution are useful primary signals. | Lineage appears beside the operational signals as though it were the same kind of measurement. It is better represented as diagnostic context for tracing upstream origins and downstream impact. The generated takeaway, “understand data issues early”, overstates what an alert or signal establishes. | **Teaching-blueprint taxonomy plus visual-brief inheritance.** The teaching explanation and brief both group lineage/dependencies under signals/labels. The brief's preferred takeaway is more careful, so there is also a candidate-level wording-fidelity defect. | **Medium.** Revise the teaching explanation and visual brief before v02. Keep behavioural signals distinct from lineage/dependency context; qualify the takeaway. |
| **DNAI-064 — Calculus, Gradients and Optimisation** | Teaching text accurately says a gradient points in the direction of steepest local increase; the curve/tangent and multi-dimensional landscape are good visual choices. | A downhill arrow is labelled `GRADIENT`. For minimisation, downhill movement is in the direction opposite the gradient. | **Visual-brief contradiction.** The brief requests a downhill arrow and labels it “GRADIENT” without stating that it must be the negative gradient. The generator followed the ambiguous instruction. | **High / correctness blocker.** Revise the visual brief before v02. Either show the gradient uphill and the opposite descent direction downhill, or show only a downhill arrow labelled “NEGATIVE GRADIENT / DESCENT DIRECTION”. Never label a downhill arrow simply “GRADIENT”. |

### Cross-image identity and technical observations

- All three use the intended warm-paper, hand-drawn and restrained-pastel direction.
- DNAI-054 and DNAI-064 share a similar centred title/takeaway composition; DNAI-044 uses a different header and takeaway treatment. This is not automatically wrong: the book requires consistency without identical composition. However, the exact series-label placement, title lettering/hierarchy and takeaway treatment remain insufficiently settled for a production freeze.
- The images are each **1672 × 941 px** (ratio approximately **1.7768**, very close to but not exactly 16:9). This is a minor production-format issue. For a future revision, use an exact 16:9 canvas (for example, 1664 × 936 px) and keep all text inside safe margins.
- No blanket style rewrite is justified from three samples. Compare the next representative candidates before fixing palette roles, title typography or line-weight values.

## 3. Why the existing quality gates did not prevent these issues

The framework already asks for:
- approved teaching text and visual briefs;
- the central mental model, primary example, reading path, essential labels, qualifications and omissions;
- exact wording and factual consistency;
- reviews at full resolution, normal page size and thumbnail;
- sequence comparison and a coherent but flexible visual identity.

The gap is narrower: these checks did not explicitly ask whether the diagram's **visual grammar** preserved the concept. A label can be spelled correctly while the arrow points in the wrong direction. A signal can be named correctly while being grouped in the wrong category. A sequence can contain the right boxes while implying a one-way system where feedback matters.

## 4. Root-cause conclusions by framework layer

1. **Teaching blueprint:** generally sound. DNAI-054 needs a local taxonomy clarification because lineage/dependencies are described alongside operational behaviour signals. DNAI-064 does not need a teaching-text correction. DNAI-044 does not need a conceptual rewrite.
2. **Visual brief:** the main correction layer. DNAI-064 contains a direction/label contradiction; DNAI-054 carries forward the signal/context ambiguity; DNAI-044 should prioritise the non-linear/feedback relationship more explicitly if it is revised.
3. **Visual identity:** provisional rather than failed. A small set of identity choices still needs to be validated across varied examples. Do not impose one fixed page layout or force identical colour treatment.
4. **Reusable prompt and inspection:** the missing control was semantic fidelity of diagram relationships. The prompt checked claims and labels, but not explicitly the meaning of polarity, direction, grouping or feedback.
5. **Production format:** near-16:9 exports are a small technical conformance issue, not a content defect.

## 5. Minimal framework improvements applied

The framework has been strengthened in three existing canonical places; no new template, form or approval stage has been introduced.

- **Project Bible:** now explicitly requires visual relationships—not just printed words—to preserve the teaching meaning. It names direction/polarity, axes, grouping, sequence/feedback and signal-versus-context distinctions.
- **Reusable visual-note prompt:** now includes a short semantic-fidelity preflight and asks the generator to flag meaning-changing ambiguity rather than guess.
- **Visual Production Plan:** now includes diagram-relationship meaning in the cross-book audit and full-resolution inspection.

The topic blueprint remains the authority. Use its existing “must show” and “must not imply” statements to record only those visual relationships that materially affect correctness. Simple pages do not need extra fields or a larger process.

## 6. Deferred rework register — resume when image generation is available

All current v01 images remain in `assets/` and retain their author-approved status. Do not overwrite, delete or silently downgrade them. Revisions use a new version and must preserve everything that already works.

| Priority | Topic / scope | Work to do before or during v02 | Acceptance check |
|---|---|---|---|
| **1 — Required** | **DNAI-064 v02** | Correct the visual brief. Show gradient as steepest local increase; show the opposite direction as negative gradient/descent. If only one arrow is retained, label it explicitly as negative gradient/descent. Consider “OBJECTIVE (e.g. LOSS)” rather than implying every objective is a loss. | A beginner cannot read the downhill arrow as the positive gradient. The curve, tangent and landscape remain legible and uncluttered. |
| **2 — Required** | **DNAI-054 v02** | Clarify the teaching blueprint's taxonomy: freshness, volume, schema and distribution are examples of behavioural/operational signals; lineage/dependency information is supporting diagnostic context used to trace upstream sources and downstream impact. Update the brief and takeaway accordingly. | The visual separates signals from investigation context; an anomaly is not presented as automatically being a defect; an alert does not claim to identify root cause. |
| **3 — Optional** | **DNAI-044 v02** | Do not regenerate by default. If a revision is worthwhile, retain the current map and add only a restrained feedback/iteration connection so architecture does not read as a one-way pipeline. Add domains/shared meaning only if the visual can carry them without losing clarity. | The image still reads simply, but makes it clear that architecture is interconnected and evolves through feedback and decisions. |
| **4 — Pilot-level** | **Shared identity comparison** | Compare DNAI-044/54/64 with the next representative candidates side by side. Decide only the durable invariants: title hierarchy, series-label treatment, lettering character, line quality, takeaway treatment and exact 16:9/safe-margin behaviour. | The pages look like one book without sharing a compulsory layout, colour code or number of panels. Record only decisions supported by the full sample set. |
| **5 — Production-level** | **Image dimensions** | For any v02 export, use exact 16:9 dimensions and inspect at normal page size. Do not alter existing v01 files just to correct the minor ratio deviation. | Exact ratio, safe margins and comfortable reading size. |

### Rework order for the next available image-generation window

1. Update the DNAI-054 teaching explanation/brief and DNAI-064 visual brief from the corrections above; check them against their existing approved teaching intent.
2. Send the revised brief, current prompt and the respective v01 image to the separate image-generation account as a **revision**, not a fresh redesign.
3. Generate DNAI-054 v02 and DNAI-064 v02 as candidates; keep them outside `assets/` until the author uploads/accepts them.
4. Review both at full resolution, normal page size, thumbnail and beside DNAI-044. Check the gradient direction and signal/context distinction explicitly.
5. Leave DNAI-044 v01 unchanged unless the side-by-side comparison shows that a feedback cue is genuinely needed.
6. Reassess shared identity only after comparing this set with the remaining representative pilot candidates.

**Deferred work does not block editorial authoring.** Track the outstanding tasks at the next suitable visual-evaluation boundary and do not mark them complete until revised images have been inspected.

## 7. Reader-page integration

- DNAI-044 v01 remains author-approved and now has a published companion page at `pages/044_data-architecture.md`.
- DNAI-054 and DNAI-064 v01 remain preserved as author-approved assets, but their companion reader pages are deliberately deferred until the targeted v02 corrections are completed and inspected. This is a page-publication safeguard, not a revocation of the uploaded v01 assets' author-approved status.
- DNAI-074 and DNAI-084 remain without generated images or reader pages.

## 8. Decisions preserved

- No existing image, blueprint approval or reader-page status is revoked by this analysis.
- DNAI-044 v01 remains an acceptable approved image; its possible v02 is optional.
- DNAI-054 and DNAI-064 v01 remain preserved as approved versions, with targeted v02 rework recorded above.
- No learning-architecture split, merge, reorder or new concept is recommended.
- The book-wide image-production release remains blocked. This record authorises no new generation by itself; it captures the rework to carry into the already-authorised evaluation workflow when the separate image-generation account is available.

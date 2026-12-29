# Visual Asset Alignment Audit 01

**Project:** The Visual Handbook of Data & AI  
**Audit scope:** All PNG files supplied in the current `assets.zip`, plus the folder's `README.md`  
**Review basis:** Project Bible / VISUAL-IDENTITY v1.0, visual-note teaching rules, semantic-fidelity requirements, and the approved visual-note briefs available in the repository  
**Audit date:** 29 December 2026  
**Status:** Visual and conceptual audit completed; final production-proof checks remain open where noted.

## 1. Executive assessment

The asset collection has a recognisable and appealing visual language: warm paper, hand-drawn pencil/fineliner treatment, restrained pastel colour, clear titles, friendly examples and a recurring takeaway treatment. Most images are recognisably part of one book.

The strongest assets do more than decorate definitions: they show a concrete example, a relationship or a process. The best examples in this collection are DNAI-004 (Data), DNAI-006 v02 (Context and Meaning), DNAI-007 v02 (Knowledge), DNAI-008 v02 (Data Types, Values and Units), DNAI-025 (Containers and Serverless Computing), DNAI-028 (Databases and DBMS), and DNAI-037 (Streaming, Events and CDC).

However, this audit found material integrity and technical issues that prevent the collection from being treated as uniformly publication-ready:

1. **Two filenames contain the opposite topic artwork.** `algorithms-v01.png` visibly contains DNAI-112 Human-Centred AI Applications and Interaction. `human-centred-ai-applications-and-interaction-v01.png` visibly contains DNAI-018 Algorithms. This is the reverse of the exception currently documented in `assets/README.md`. Both files must be preserved, but the README and any affected page references/status must be corrected.
2. **DNAI-064 v01 has a semantic direction error.** The downhill/descent direction is visually labelled as the gradient. For minimisation, the descent direction is opposite the gradient. This is a substantive teaching defect, not a stylistic preference.
3. **DNAI-054 v01 conflates operational signals and diagnostic context.** Lineage/dependencies appear alongside freshness, volume, schema and distribution as though they are the same kind of signal. Lineage is more appropriately shown as context used to investigate impact and causes.
4. **DNAI-018 and DNAI-112 are consequently not correctly represented by their filenames.** The DNAI-112 artwork is a useful human-in-the-loop story, but it must be assigned to the correct filename/topic only through a separately reviewed, correctly named revision. The DNAI-018 algorithm artwork is also useful, but its current file is misnamed.
5. **DNAI-007 v02 is materially smaller than the other page assets (1200 × 675 rather than approximately 1672 × 941).** Its aspect ratio is correct, but it has less pixel detail for print. A higher-resolution export is recommended if the final print size and print proof show any lettering softness.
6. The assets generally follow the visual identity, but this is not a final print-production certification. Pixel dimensions, legibility at actual printed size, trim/safe area, colour reproduction and fine text require a print prototype.

The collection should therefore be described as **visually coherent, with several strong approved examples, but not yet uniformly cleared for publication**.

## 2. Framework applied

The review used these criteria:

- **Identity:** exact series label and FND identifier; full title; 16:9 landscape; warm paper; controlled dark linework; restrained palette; consistent header and takeaway family; adult educator's-notebook tone.
- **Teaching:** one central mental model; beginner-accessible explanation; meaningful example; clear reason the concept matters; essential limits and boundaries; no premature teaching of neighbouring concepts.
- **Visual storytelling:** a natural reading path; dominant concept-led visual; meaningful grouping and hierarchy; visual relationships that teach rather than merely decorate.
- **Semantic fidelity:** arrows, signs, direction, axes, sequence, grouping, boundaries, containment and cause/effect must communicate the approved teaching accurately.
- **Legibility and craft:** exact wording, spelling, values, units and symbols; readable annotations; whitespace; no pseudo-text or clutter; inspection at full resolution, normal page size and thumbnail.
- **Book coherence:** appropriate series label, consistent identity without mechanical templating, and useful distinction from neighbouring concepts.
- **Integrity and publication:** filename matches visible content; selected asset and reader page references are correct; earlier versions are preserved; unresolved defects are explicitly blocked.

A thumbnail/contact-sheet review and image-dimension inspection were completed for all supplied PNGs. The semantic and composition findings below are based on the visible artwork and comparison with the relevant repository briefs. The final fine-grain proofread and physical print-size check remain required before print release.

## 3. Asset inventory and individual findings

### Foundations

| Asset | Visible concept / identity | Assessment | Required action |
|---|---|---|---|
| `reality-events-and-observations-v01.png` | DNAI-001 Reality, Events and Observations | Clear distinction between the world, happenings and what an observer notices. The outdoor scene is an effective intuitive anchor. | Preserve as an earlier version. No substantive defect identified in this visual review. |
| `reality-events-and-observations-v02.png` | DNAI-001 | Same core mental model and visual treatment as v01; adds/retains the observer-perspective distinction. | Preserve. Confirm the exact version history and whether the changes are meaningful rather than treating near-duplicates as separate teaching alternatives. |
| `reality-events-and-observations-v03.png` | DNAI-001 | Selected version per asset README. The central message remains clear and appropriately bounded: the world is larger than any one observer's observations. | Retain as selected. No substantive semantic issue identified. |
| `observation-and-measurement-v01.png` | DNAI-002 Observation and Measurement | Strong side-by-side distinction: noticing a plant is taller versus measuring it as 24 cm. The attribute/value/unit example makes measurement concrete. | Retain. During final proof, verify all tiny labels and ensure the observation example is not read as a universal measurement standard. |
| `entities-attributes-and-relationships-v01.png` | DNAI-003 Entities, Attributes and Relationships | Richer relational example with reader, book and library; shows entities, attributes and connections. Somewhat busier, but it teaches the relationship idea more explicitly. | Preserve as earlier version. |
| `entities-attributes-and-relationships-v02.png` | DNAI-003 | Cleaner and more focused reader–book–library story. The entity, attribute and relationship distinction is immediately visible. | Retain as selected. Ensure the directional wording (e.g. borrows / belongs to) is understood as relationship labels, not a claim that every relationship is inherently one-way. |
| `data-v01.png` | DNAI-004 Data | Strong foundational visual: recorded observations, a transaction record and a status example make clear that data are recorded representations, not necessarily raw or meaningful by themselves. | Retain. It is a strong candidate exemplar for foundational pages. |
| `information-v01.png` | DNAI-005 Information | Uses a transaction record and questions/context to show interpretation. The structure is useful, though the layout is more segmented and text-heavy than the selected revision. | Preserve as earlier version. |
| `information-v02.png` | DNAI-005 | Stronger focus on the question, context prompts, record and interpretation. The takeaway correctly frames information as data interpreted in context for a purpose. | Retain as selected. Check the record's date/time/currency details at full resolution for internal consistency. |
| `context-and-meaning-v01.png` | DNAI-006 Context and Meaning | Explains context versus meaning and uses the word “bank” to show ambiguity. Useful, but includes more explanatory blocks and a second supporting example, increasing density. | Preserve as earlier version. |
| `context-and-meaning-v02.png` | DNAI-006 | Excellent central contrast: the same word, two contexts, different meanings. More memorable and concept-led than v01. | Retain as selected; strong exemplar for a simple, high-clarity visual note. |
| `knowledge-v01.png` | DNAI-007 Knowledge | Contains useful evidence/experience and explicit/tacit distinctions, but the number example and multiple side panels create competing teaching threads. | Preserve as earlier version. |
| `knowledge-v02.png` | DNAI-007 | The gardener's learning story is much clearer: information, checking/evidence/experience, then conditional understanding. The reminder that conditions can change supports appropriate uncertainty. | Retain as selected. **Export/print resolution check required:** 1200 × 675 is lower than the other supplied page PNGs. |
| `data-types-values-and-units-v01.png` | DNAI-008 Data Types, Values and Units | Includes the core type/value/unit distinction and useful examples, but has a denser notebook/table treatment and more competing details. | Preserve as earlier version. |
| `data-types-values-and-units-v02.png` | DNAI-008 | Cleaner concept-led composition around 24 cm; clearly separates Number (type), 24 (value) and cm (unit), with a correct equivalent conversion and non-measurement examples. | Retain as selected. Verify tiny date and text examples at full resolution. |

### Other concepts

| Asset | Visible concept / identity | Assessment | Required action |
|---|---|---|---|
| `containers-and-serverless-computing-v01.png` | DNAI-025 Containers and Serverless Computing | Strong comparative visual. It correctly indicates that containers and serverless platforms can coexist and that serverless shifts infrastructure management rather than making servers disappear. | Retain. Strong candidate exemplar for a comparative/system concept. |
| `databases-and-database-management-systems-v01.png` | DNAI-028 Databases and Database Management Systems | Clear application–DBMS–database relationship, with the DBMS managing access and rules while organised data resides in the database. | Retain. Check that arrows do not imply the DBMS and database are separate unrelated products in every implementation. |
| `streaming-events-and-change-data-capture-v01.png` | DNAI-037 Streaming, Events and Change Data Capture | Strong two-source explanation: application events and database changes feed an event stream, which downstream consumers process. The takeaway appropriately says CDC is one way to turn database changes into events. | Retain. Ensure the visual does not imply all business events originate from CDC or that CDC and event streaming are synonymous. |
| `data-architecture-v01.png` | DNAI-044 Data Architecture | Clear system-level view from business needs and sources through flows/platforms to consumers, with shared governance and controls. Appropriate as an architecture overview. | Retain. Optional feedback/iteration loop only if it adds a genuine architectural relationship; do not add it for decoration. |
| `data-observability-v01.png` | DNAI-054 Data Observability | Useful expected-behaviour → operational signals → alert/investigation → affected dependencies flow. However, “lineage” is placed inside the operational-signals list alongside freshness, volume, schema and distribution. Lineage is generally diagnostic/dependency context, not the same kind of operational measurement. | **Do not publish as final.** Create v02 separating operational signals from lineage/dependency context. Preserve v01. |
| `calculus-gradients-and-optimisation-v01.png` | DNAI-064 Calculus, Gradients and Optimisation | The page shows a surface, gradient and downhill/descent direction, but the downhill arrow is labelled “GRADIENT”. In minimisation, the gradient points toward steepest increase; descent follows the negative-gradient direction. | **Do not publish as final.** Correct direction and label in v02; preserve v01. |
| `algorithms-v01.png` | **Actually DNAI-112 Human-Centred AI Applications and Interaction** | Visible title and header are “Human-Centred AI Applications and Interaction” / “AGENTS & AI APPLICATIONS • DNAI-112”. It shows an AI-suggested reply, human context check/edit/reject/use, then sending the reply. This is a good human-oversight interaction story. | **Filename/content mismatch.** Do not treat as DNAI-018 Algorithms. Preserve unchanged. A correctly named DNAI-112 revision must be reviewed and uploaded as `human-centred-ai-applications-and-interaction-v02.png`; verify the companion page references that file only after correction. |
| `human-centred-ai-applications-and-interaction-v01.png` | **Actually DNAI-018 Algorithms** | Visible title and header are “Algorithms” / “FOUNDATIONS • DNAI-018”. The plant-height decision loop is an intuitive step-by-step algorithm example. | **Filename/content mismatch.** Do not treat as DNAI-112. Preserve unchanged. A correctly named DNAI-018 revision should be uploaded under `algorithms-v02.png` after the filename-integrity correction is formally resolved. |
| `data-ai-handbook-cover-v01.png` | Book cover exploration, not a concept page | Attractive, recognisable cover direction with the Data → Information → Intelligence → AI progression. It has a different job from a teaching page and should not be judged against the one-concept page layout. | Keep outside the topic-image index. Review separately for cover hierarchy, title/subtitle/author treatment, spine/back cover, trim, bleed and print specifications. |

## 4. Cross-asset findings

### What is working

- **Recognisable identity:** the warm paper, hand lettering, dark linework and restrained colour are consistently present.
- **Concrete teaching anchors:** plants, a gardener, a library, a transaction and a database make abstract ideas approachable.
- **Useful takeaway treatment:** the bottom takeaway strip gives readers a natural conclusion without forcing a rigid panel layout.
- **Concept-led variety:** the collection includes comparisons, processes, system maps and single-example explanations rather than one identical diagram template.
- **Progressive simplification:** several v02 revisions (especially DNAI-003, DNAI-005, DNAI-006, DNAI-007 and DNAI-008) are more focused than v01 and better reflect “simplify the explanation, not the concept.”

### What needs stronger control

1. **Filename-to-content verification must be a release gate.** The two swapped topic images show that filename and upload convention cannot substitute for visible-content verification.
2. **Semantic direction needs explicit checking.** DNAI-064 demonstrates that a diagram can look polished while teaching the wrong relationship.
3. **Category distinctions must remain precise.** DNAI-054 shows how putting diagnostic context inside a list of operational signals can quietly distort the concept.
4. **Print-size legibility is not yet proven.** Most assets are 1672 × 941; DNAI-008 v02 is 1664 × 936; DNAI-004 is 1671 × 941; DNAI-007 v02 is 1200 × 675. These are all close to 16:9, but final print quality depends on intended physical dimensions, effective resolution, typography and proofing.
5. **Version history should tell a clear story.** Where v01 and v02 are very similar (notably DNAI-001), record why the later version was selected and avoid unnecessary regeneration.
6. **Companion-page integration remains a separate gate.** This visual audit does not certify that every page embeds the correct selected image, has correct navigation, or deepens rather than repeats the image. Those need a repository-wide page/reference audit.

## 5. Priority rework register

| Priority | Topic | Issue | Required disposition |
|---|---|---|---|
| P0 — integrity | DNAI-018 / DNAI-112 | Two PNGs are swapped relative to their filenames; README currently documents the reverse mapping. | Correct documentation and page selection/status. Preserve both v01 files. Do not silently rename or overwrite. |
| P1 — technical | DNAI-064 | Gradient is labelled on the downhill/descent direction. | v02 required; publication blocked until corrected. |
| P1 — conceptual | DNAI-054 | Lineage/dependencies conflated with operational signals. | v02 required; publication blocked until corrected. |
| P2 — production | DNAI-007 | Selected v02 export is lower resolution than the rest. | Check at intended print size; re-export at suitable resolution if needed. |
| P2 — verification | All assets | Full-resolution text proof and actual-size print legibility not yet certified by this audit. | Complete final proof at full resolution, normal page size and thumbnail; then print prototype. |
| P3 — editorial | DNAI-001 versions | Three close versions retained. | Preserve all; document selection rationale and avoid further revisions without a substantive reason. |
| Separate track | Cover v01 | Cover has distinct design/production requirements. | Run a separate cover and print-production review. |

## 6. Recommended release decisions

- **Retain selected artwork:** DNAI-001 v03, DNAI-002 v01, DNAI-003 v02, DNAI-004 v01, DNAI-005 v02, DNAI-006 v02, DNAI-007 v02 (subject to resolution check), DNAI-008 v02, DNAI-025 v01, DNAI-028 v01 and DNAI-037 v01.
- **Retain, with optional refinement only:** DNAI-044 v01.
- **Hold for mandatory correction:** DNAI-054 v01 and DNAI-064 v01.
- **Hold for filename/content integrity correction:** DNAI-018 and DNAI-112. The two existing files are useful artwork for the opposite topics, but the current names are wrong.
- **Review separately:** cover v01.
- **Preserve earlier versions:** all v01/v02 variants not selected remain unchanged for traceability.

“Retain” in this report means the artwork passed the visible conceptual/composition review at the level performed here. It is not a claim that the final print proof, all small text or every companion-page link has been certified.

## 7. Immediate next steps

1. Correct `assets/README.md` so the two swapped filenames are documented accurately; audit the DNAI-018 and DNAI-112 page references and publication statuses before any rename or new upload.
2. Prepare and review DNAI-054 v02 and DNAI-064 v02 using their targeted correction briefs.
3. Decide whether DNAI-007 v02 needs a higher-resolution export after checking intended print size.
4. Run a full-resolution text proof and normal-page-size legibility check across the selected assets.
5. Run a separate integration audit of `pages/`, `topics/`, `assets/README.md` and the roadmap to ensure selected artwork, topic IDs, filenames and publication status agree.
6. Keep cover review and physical print prototype as separate production gates.

## 8. Audit conclusion

The collection is a strong foundation and already contains several excellent teaching visuals. The most valuable quality improvements now are not a global style redesign. They are disciplined technical-semantic review, filename/content integrity, selective correction of known defects and print-scale verification.

The project should preserve its current visual identity and concept-led flexibility. Do not respond to the issues by imposing a rigid layout or adding more decoration. The world-class standard will come from making every visual relationship truthful, every page independently understandable, every word legible and every published asset traceable to the right concept.

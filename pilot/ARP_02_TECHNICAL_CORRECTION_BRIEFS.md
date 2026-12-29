# ARP-02 — Technical Correction Briefs

**Project:** The Visual Handbook of Data & AI  
**Pass:** ARP-02 (Asset Readiness Pass 2; separate from editorial Passes 1–15)  
**Date:** 29 December 2026  
**Status:** Complete — four topic-specific correction briefs recorded in their canonical blueprints. Text-only pass; no artwork touched.

## 1. Purpose and scope

ARP-02 converts the findings of ARP-01 and the approved teaching blueprints into precise, testable instructions for the next image-production cycle. It covers DNAI-018, DNAI-054, DNAI-064 and DNAI-112.

This pass does not create image prompts as a substitute for the canonical blueprints, does not reopen approved teaching scope, and does not generate, edit, rename, move, overwrite, delete or upload artwork. Existing v01 files remain unchanged. Candidates must remain outside `assets/` until independent review and explicit author acceptance.

The topic blueprint remains the authority for teaching content. The ARP-02 sections added to each blueprint are targeted correction specifications for the next visual candidate.

## 2. Summary and production disposition

| Topic | Root issue | Required next candidate | Teaching/visual brief disposition |
|---|---|---|---|
| DNAI-018 — Algorithms | The file named `algorithms-v01.png` depicts DNAI-112; actual DNAI-018 artwork is under the DNAI-112 filename. | `algorithms-v02.png` | Approved teaching and visual brief retained; correct topic artwork outstanding; page blocked. |
| DNAI-054 — Data Observability | v01 visually treats lineage/dependency context as if it were an operational signal. | `data-observability-v02.png` | Teaching scope retained; targeted semantic distinction required before reader-page publication. |
| DNAI-064 — Calculus, Gradients and Optimisation | v01 confuses the gradient direction with the downhill/descent direction. | `calculus-gradients-and-optimisation-v02.png` | Teaching scope retained; mathematical direction correction required before reader-page publication. |
| DNAI-112 — Human-Centred AI Applications and Interaction | The file named `human-centred-ai-applications-and-interaction-v01.png` depicts DNAI-018 Algorithms. | `human-centred-ai-applications-and-interaction-v02.png` | Approved teaching and visual brief retained; correct topic artwork outstanding; page blocked. |

All four original v01 files are preserved. The DNAI-018/DNAI-112 files are both mismatched and unselected; DNAI-054/DNAI-064 v01 remain author-approved evaluation assets but are not sufficient for reader-page release.

## 3. DNAI-018 — Algorithms

**Root issue:** Asset identity mismatch, not a defect in the approved teaching design. The approved DNAI-018 visual brief is still the correct production authority.

**Required teaching story:** Find the tallest plant in a set. Start by remembering the first plant; compare each next plant; update the remembered tallest only if the new plant is taller; continue until all plants have been checked; report the tallest.

**Must be unmistakable:**
- Input = plant heights; output = tallest plant.
- Each comparison has two correct branches: taller → update; not taller → keep current tallest.
- Both branches proceed to the next unchecked plant.
- Stop only when no unchecked plants remain.
- The procedure does not sort the plants.
- An explicit procedure is not automatically correct independent of assumptions and inputs.

**Identity:** `COMPUTERS & SOFTWARE • DNAI-018`; exact title `Algorithms`. Preserve the approved takeaway: “An algorithm is a clear set of steps that turns input into a result—and knows when it is done.”

**Do not add:** Code, pseudocode, Big O, complexity graphs, algorithm catalogues, processor or data-structure diagrams.

**Release gate:** Correctly identified DNAI-018 artwork, exact label/title, valid comparison loop and stopping condition, no DNAI-112 material, 16:9 and legible at intended page size. Keep page blocked until accepted.

## 4. DNAI-054 — Data Observability

**Root issue:** Category confusion between operational signals and structural diagnostic context.

**Required distinction:**
- Operational signals describe observed behaviour: freshness, volume, schema and distribution.
- Lineage/dependency maps describe relationships among data assets. They help investigators trace possible upstream sources and downstream impact; they are not operational measurements equivalent to freshness or volume.

**Required teaching story:** Establish an expected daily delivery and typical volume. Show a day with late arrival and unusually low volume. Those are observed signals that prompt an alert/investigation. Only then use lineage/dependency context to identify a possible upstream source and affected downstream consumers.

**Must be unmistakable:**
- Signals are compared with expectations/baselines.
- An anomaly prompts investigation; it is not automatically a defect.
- An alert indicates an unexpected condition; it does not diagnose root cause.
- Lineage supports investigation and impact analysis; it does not itself detect the anomaly or prove causation.
- Observability does not guarantee correctness or automatically repair data.

**Identity:** `ORGANISING DATA • DNAI-054`; exact title `Data Observability`. Preserve takeaway: “Observability helps notice what changed and where to look.”

**Do not add:** Vendor dashboards, exhaustive telemetry taxonomy, generic infrastructure metrics, detailed incident management or ML model drift.

**Release gate:** A beginner can distinguish observed operational behaviour from lineage context at a glance; baseline, anomaly, investigation and impact context have a logical reading order; no false causal claim; page remains one coherent visual story.

## 5. DNAI-064 — Calculus, Gradients and Optimisation

**Root issue:** Direction/polarity error. The gradient points toward steepest local increase; minimisation moves in the opposite direction.

**Required mathematical meaning:**
- A derivative is the instantaneous rate of change of a one-variable function and corresponds to local slope.
- For multiple inputs, the gradient collects partial derivatives and points toward steepest local increase under the usual Euclidean geometry.
- The negative gradient points in the opposite, locally downhill direction used by gradient-based minimisation.
- Gradient information is local and does not guarantee a global minimum.
- A practical descent step must be appropriately chosen; not every arbitrary step is guaranteed to reduce the objective.

**Required visual treatment:** Keep the approved curve/tangent-to-landscape progression. At the same marked point on the landscape, show two distinct opposite arrows: `GRADIENT (∇f)` toward higher objective values/uphill and `DESCENT (−∇f)` toward lower values/downhill. Show an optimisation step following the negative-gradient direction. Surface/contour shape, arrow placement, labels and lower-value region must agree.

**Identity:** `LEARNING FROM DATA • DNAI-064`; exact title `Calculus, Gradients and Optimisation`. Preserve takeaway: “Optimisation uses information about change to search for better values.”

**Do not add:** Limit proofs, integration, chain-rule derivations, backpropagation, named optimisers, training-loop diagrams or dense formula panels.

**Release gate:** At one point, gradient and negative-gradient arrows are visibly opposite; gradient is labelled steepest increase; descent is labelled opposite direction; lower values are on the descent side; local/global qualification is preserved; no contradictory sign, axis or arrow.

## 6. DNAI-112 — Human-Centred AI Applications and Interaction

**Root issue:** Asset identity mismatch, not a defect in the approved teaching design. The approved DNAI-112 visual brief remains the production authority.

**Required teaching story:** A support worker needs to prepare a customer reply. The AI offers a clearly labelled draft; relevant context can be inspected; the worker can edit, reject or use the suggestion; sending remains a deliberate human choice in this example.

**Must be unmistakable:**
- Start with the person's goal, not an AI feature.
- AI output is a suggestion/draft, not a verified fact or completed action.
- Context/evidence can support checking but does not prove correctness.
- The person has meaningful ability to inspect, edit or reject.
- The person deliberately chooses whether to send.
- Human review does not automatically make a system safe or transfer responsibility for every hidden system failure to the user.

**Identity:** `AGENTS & AI APPLICATIONS • DNAI-112`; exact title `Human-Centred AI Applications and Interaction`. Preserve the approved takeaway: “Good AI applications help people act with understanding and control—not just receive generated answers.”

**Do not add:** Agent architecture, tool calls, autonomous action sequences, multi-agent systems, generic UI component catalogues or a universal approval step for every interaction.

**Release gate:** Correct topic identity and label; visible distinction between AI draft and human decision; meaningful review/correction/control; deliberate send; no algorithm content; accessible, uncluttered reading path.

## 7. Cross-topic and production controls

- DNAI-018 and DNAI-112 are different concepts and must receive separate, correctly named artwork. Never swap, relabel or repurpose the existing files.
- DNAI-054's signal/context distinction and DNAI-064's direction/polarity distinction are semantic correctness gates, not optional stylistic preferences.
- Keep exact title, zero-padded ID and confirmed series label.
- One dominant visual story; concept-led layout; no fixed panel or word-count quota.
- Simplify by removing nonessential material before shrinking text.
- Inspect candidate at full resolution, intended page size and thumbnail, and beside relevant neighbouring concepts.
- Proofread every word, symbol, arrow, axis, grouping, direction and relationship.
- A candidate is not an approved asset merely because it was generated or uploaded. It must pass review and receive author acceptance before placement in `assets/`.
- Do not publish DNAI-018 or DNAI-112 reader pages until correct artwork is accepted. DNAI-054 and DNAI-064 reader pages remain deferred until their targeted v02 revisions pass review and are accepted.

## 8. Canonical integration

The full topic-specific briefs are now recorded in:
- `topics/DNAI-018-algorithms.md`
- `topics/DNAI-054-data-observability.md`
- `topics/DNAI-064-calculus-gradients-and-optimisation.md`
- `topics/DNAI-112-human-centred-ai-applications-and-interaction.md`

This report is the historical pass record. The topic files remain the canonical home for each concept's teaching responsibility, visual brief and production-specific correction.

## 9. Explicitly not done

- No PNG was opened, edited, regenerated, renamed, moved, overwritten, deleted or uploaded in ARP-02.
- No new visual candidate was created.
- No teaching text or concept architecture was re-authored.
- No page was released for publication.
- ARP-03 has not started.

## 10. Completion criteria

| Criterion | Result |
|---|---|
| Four affected topics have specific, technically grounded correction briefs | Complete |
| Each brief tied to its approved teaching scope and exact identity | Complete |
| Required visual meaning, prohibited implications and release gates stated | Complete |
| Existing v01 files and approvals preserved | Complete |
| DNAI-018 topic record corrected to reflect actual asset mismatch | Complete |
| Roadmap and context handoff updated | Complete |
| Artwork touched | **No** |
| Candidate generation started | **No** |

**ARP-02 is complete.** Next is ARP-03 — controlled candidate generation and review — only when explicitly authorised by the author.

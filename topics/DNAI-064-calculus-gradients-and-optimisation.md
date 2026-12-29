# DNAI-064 — Calculus, Gradients and Optimisation

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from data; seventh concept.
- **Required visual header label:** `LEARNING FROM DATA • DNAI-064`.
- **Slug:** calculus-gradients-and-optimisation

- **Prerequisites:** DNAI-061 Mathematical Thinking, Algebra and Notation; DNAI-062 Functions, Graphs and Change; DNAI-063 Vectors and Matrices.
- **Previous and next:** DNAI-063 → DNAI-064 → DNAI-065 Probability.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / process.
- **Why this concept needs its own page:** Machine learning uses gradients and optimisation, but beginners need the underlying idea of change and improving an objective before seeing training algorithms.
- **Central idea:** Calculus studies how quantities change; derivatives describe rates of change, gradients extend that idea to multiple inputs, and optimisation uses such information to seek values that improve an objective.
- **Beginner-friendly explanation:** A function describes an output that depends on one or more inputs. Calculus asks how the output changes when an input changes. The **derivative** of a one-variable function describes its instantaneous rate of change at a point; on a graph, it corresponds to the slope of the curve at that point. For a function with several inputs, the **gradient** collects the rate of change with respect to each input and indicates the direction of steepest increase locally. An **objective function** assigns a score or cost to a choice. **Optimisation** means finding input values that maximise or minimise that objective, subject to any constraints. A simple intuition is walking downhill on a landscape: the slope tells which way is downhill locally, but the terrain may contain multiple valleys and boundaries.
- **Why it matters:** Many models are trained by adjusting parameters to reduce a loss or improve an objective.
- **Example:** A delivery company adjusts staffing levels to reduce expected delay cost. A simplified model treats staffing as a continuous quantity to illustrate how an objective changes as staffing changes; a real staffing decision is discrete (whole people or shifts), so the final choice must respect those practical constraints. Optimisation searches for a lower-cost feasible choice within capacity and budget limits.
- **Limits / common confusion:** A gradient gives local information, not a guarantee of the global best solution. Objectives are simplifications; constraints and trade-offs matter. The smallest numerical loss is not automatically the best real-world outcome.
- **Remember:** Derivatives describe change; gradients describe multi-input change; optimisation uses them to improve an objective.

### Conceptual completeness check
- Explain derivative, gradient and objective intuitively.
- Connect a graph's slope to change in output.
- Understand how a gradient can guide a local adjustment.
- Explain why optimisation is useful in learning systems.
- Recognise local minima, constraints and imperfect objectives.

## 3. Boundaries and coherence
- **This page teaches:** Derivative as instantaneous rate, gradient as multi-input rate information, objective/loss intuition and optimisation.
- **It does not teach:** Formal limit proofs, integration techniques, backpropagation, specific optimisers or calculus-heavy derivations.
- **Earlier ideas:** Algebra, functions/graphs and vectors/matrices.
- **Later ideas:** Probability and distributions; ML training and optimisation in Part 6.
- **Related boundaries:** DNAI-083 Model Training and Optimisation applies gradients to model parameters; it must refer back rather than reteach calculus. DNAI-075 Decision Analysis is about choosing among actions with preferences and consequences, not numerical optimisation alone.
- **Sequence hand-off:** Mathematical foundations now support reasoning about uncertainty; probability begins by describing uncertain outcomes.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A curve has a local slope; a multi-input function has a gradient pointing toward steepest local increase; minimisation moves in the opposite direction, down the objective landscape.
- **Main visual:** One simple bowl-shaped curve with a marked point and tangent, paired with a small multi-input landscape showing both the gradient (uphill) and the opposite descent direction (downhill).
- **Reading path:** Function → local slope at a point → gradient as multi-input rate/direction information → move opposite the gradient to reduce an objective locally.
- **Essential labels:** OUTPUT; INPUT; TANGENT / LOCAL SLOPE; GRADIENT (∇f, steepest local increase); NEGATIVE GRADIENT (−∇f, descent direction); OBJECTIVE / LOSS; LOWER VALUE / IMPROVE.
- **Takeaway:** Optimisation uses information about change to search for better values.
- **Must show:** Local nature of gradient information; the gradient points toward steepest local increase; for minimisation, the negative gradient points in the local descent direction; objective context.
- **Must not imply:** The gradient itself points downhill during minimisation; every problem has one easy global minimum; following a local descent direction guarantees the global best solution or the best real-world decision.
- **Omit:** Derivation formulas, backpropagation diagrams and optimiser names.
- **Density:** One curve plus one simplified landscape; keep the conceptual progression readable.

## ARP-02 targeted v02 correction brief

**Disposition:** Preserve the author-approved v01 unchanged. A targeted v02 is required because the current visual confuses the gradient with the downhill/descent direction. The teaching text and concept scope remain approved; this is a correction of mathematical direction and visual semantics, not a request for additional calculus content.

**Non-negotiable mathematical meaning:**
- For a differentiable one-variable function, the derivative at a point is the local slope (instantaneous rate of change).
- For a function of several inputs, the gradient collects the partial derivatives and points in the direction of steepest local increase (under the usual Euclidean geometry).
- For minimisation, a gradient-based descent step moves in the opposite direction, the negative gradient. The gradient and descent direction must never share the same arrow or label.
- The direction is local. It does not guarantee a global minimum; constraints, boundaries, non-convex landscapes and the objective's limitations matter.

**Required visual treatment:** Retain the approved progression from a one-variable curve/tangent to a multi-input landscape. At a clearly marked point on the landscape, draw two distinct, clearly labelled, opposite arrows: `GRADIENT (∇f)` toward locally higher objective values / uphill, and `DESCENT (−∇f)` toward locally lower objective values / downhill. Show a small optimisation step following the descent arrow. Ensure the contour/surface geometry and arrow placement agree; do not place the arrows ambiguously at different points or imply that the gradient arrow itself performs minimisation.

**Natural reading path:** function and output → tangent/local slope → multi-input gradient (steepest increase) → opposite negative-gradient direction → local reduction in objective/loss.

**Required labels:** `LOCAL SLOPE`; `GRADIENT ∇f — STEEPEST INCREASE`; `DESCENT −∇f — OPPOSITE DIRECTION`; `OBJECTIVE / LOSS`; `LOWER VALUE`. The mathematical symbols must be legible and correctly paired with the arrows.

**Accuracy qualifications:**
- Use “local” where direction is described; do not imply global knowledge.
- A descent step reduces the objective locally only when the step is appropriately chosen; do not suggest every arbitrary step is guaranteed to reduce it.
- Optimisation may be constrained; do not imply all values are feasible.
- Do not imply the lowest numerical loss automatically corresponds to the best real-world outcome.
- Keep the multi-input gradient distinct from the one-variable derivative/slope; they are related, not interchangeable labels.

**Must not add:** Limit proofs, integration, chain-rule derivations, backpropagation, named optimisers, training-loop diagrams or complex formula panels. Keep the visual accessible to a beginner.

**Exact identity and takeaway:** `LEARNING FROM DATA • DNAI-064`; title `Calculus, Gradients and Optimisation`; retain the approved takeaway “Optimisation uses information about change to search for better values.”

**Acceptance checks:** At the same point, the gradient and negative-gradient arrows are visibly opposite; the gradient is labelled as steepest increase; descent is labelled as the opposite direction; lower objective values are on the descent side; no contradictory arrow, axis or label remains; local/global limitation is clear; 16:9 and legible at intended page size. Preserve v01; target `calculus-gradients-and-optimisation-v02.png` as a new candidate outside `assets/` until accepted.

## 5. Companion reader page
Explain slope and derivative intuitively, partial change across multiple inputs, gradient direction, objective functions, constraints and why local search can fail to find a global optimum. Link DNAI-061–63, DNAI-075, DNAI-082 and DNAI-083.

## 6. Review and approval
- Teaching text: Author-approved, including the clarified continuous-approximation example
- Architecture and boundary review: Reviewed — mathematical foundation retained
- Visual brief: Author-approved for editorial direction; Part 5 label `LEARNING FROM DATA • DNAI-064` is author-confirmed
- Image: Author-approved — `../assets/calculus-gradients-and-optimisation-v01.png` (v01)
- Reader page: Deferred until the targeted v02 corrects the gradient versus negative-gradient/descent direction.
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction are author-approved. The author-confirmed Part 5 label is `LEARNING FROM DATA • DNAI-064`. DNAI-064 v01 has been manually uploaded and is author-approved. ARP-02 has specified the targeted v02 correction: the gradient points toward steepest local increase, while minimisation follows the opposite direction (negative gradient). Preserve v01; the next candidate target is `calculus-gradients-and-optimisation-v02.png`. This evaluation artwork does not release book-wide production.

# FND-64 — Calculus, Gradients and Optimisation

## 1. Identity and place in the book
- **Part / position:** Part 5 — Learning from data; seventh concept.
- **Required visual header label:** `LEARNING FROM DATA • FND-64`.
- **Slug:** calculus-gradients-and-optimisation

- **Prerequisites:** FND-61 Mathematical Thinking, Algebra and Notation; FND-62 Functions, Graphs and Change; FND-63 Vectors and Matrices.
- **Previous and next:** FND-63 → FND-64 → FND-65 Probability.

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
- **Related boundaries:** FND-83 Model Training and Optimisation applies gradients to model parameters; it must refer back rather than reteach calculus. FND-75 Decision Analysis is about choosing among actions with preferences and consequences, not numerical optimisation alone.
- **Sequence hand-off:** Mathematical foundations now support reasoning about uncertainty; probability begins by describing uncertain outcomes.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A curve has a local slope; a multi-input landscape has a gradient; optimisation follows information about change to improve a score.
- **Main visual:** One simple bowl-shaped curve with a point and tangent, paired with a small downhill-arrow landscape.
- **Reading path:** Function → slope at a point → gradient across inputs → objective improved by adjustment.
- **Essential labels:** OUTPUT; INPUT; TANGENT / LOCAL SLOPE; GRADIENT; OBJECTIVE / LOSS; IMPROVE.
- **Takeaway:** Optimisation uses information about change to search for better values.
- **Must show:** Local nature of gradient information and objective context.
- **Must not imply:** Every problem has one easy global minimum or the gradient guarantees the best real-world decision.
- **Omit:** Derivation formulas, backpropagation diagrams and optimiser names.
- **Density:** One curve plus one simplified landscape; keep the conceptual progression readable.

## 5. Companion reader page
Explain slope and derivative intuitively, partial change across multiple inputs, gradient direction, objective functions, constraints and why local search can fail to find a global optimum. Link FND-61–63, FND-75, FND-82 and FND-83.

## 6. Review and approval
- Teaching text: Author-approved, including the clarified continuous-approximation example
- Architecture and boundary review: Reviewed — mathematical foundation retained
- Visual brief: Author-approved for editorial direction; Part 5 label `LEARNING FROM DATA • FND-XX` is author-confirmed
- Image: Author-approved — `../assets/calculus-gradients-and-optimisation-v01.png` (v01)
- Reader page: Deferred until the targeted v02 corrects the gradient versus negative-gradient/descent direction.
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction are author-approved. The author-confirmed Part 5 label is `LEARNING FROM DATA • FND-XX`. FND-64 v01 has been manually uploaded and is author-approved. The v01 image is preserved; v01 is retained. Targeted v02 is required to correct the gradient/descent direction; see the RCA register. This evaluation artwork does not release book-wide production.

# DNAI-018 — Algorithms

**Part:** 2 — Understanding computers and software  
**Position:** Concept 18  
**Prerequisites:** No formal technical prerequisite. DNAI-017 provides useful sequence context, but an algorithm can be understood and described without a programming language or computer.
**Previous concept:** DNAI-017 — Programming Languages  
**Next concept:** DNAI-019 — Data Structures  
**Required visual header label:** `COMPUTERS & SOFTWARE • DNAI-018` (confirmed).  
**Next valid image target:** `assets/algorithms-v02.png`  
**Status:** Teaching text and visual brief remain author-approved (27 December 2026). ARP-01 image inspection established that `assets/algorithms-v01.png` actually depicts DNAI-112, not Algorithms; the DNAI-018 artwork is present under the opposite filename `assets/human-centred-ai-applications-and-interaction-v01.png`. Preserve both originals unchanged and treat neither filename as a valid selected DNAI-018 asset. DNAI-018 reader-page publication is blocked until correct DNAI-018 artwork is generated, independently reviewed and accepted.

## Purpose

Explain an algorithm as a precise, finite sequence of steps for solving a problem or carrying out a task. Show how a problem becomes a procedure, how the procedure transforms input into an output, and why correctness and efficiency matter.

The reader should leave with a practical mental model of algorithmic thinking—not a catalogue of named algorithms or a programming lesson.

## Teaching responsibility

- **Teaching shape:** Foundational, supported by a simple process example.
- **Why this concept needs its own page:** DNAI-017 explains the formal languages used to express instructions. It does not explain how to design the steps that solve a problem. DNAI-019 will explain how data is organised; this page explains the procedure that works on the data.
- **One-sentence central idea:** An algorithm is a clear, finite procedure that takes input, follows defined steps and produces an intended result.
- **Beginner-friendly explanation:** An algorithm is a reliable set of instructions for solving a particular problem: it says what to do, in what order, what to do when conditions differ, and when the task is complete.
- **Why it matters:** Computers can carry out instructions quickly, but speed alone does not make a solution correct. Algorithms help people describe, reason about, compare and improve the procedures behind software and data processing.

## Core teaching

### From problem to procedure

An algorithm begins with a clearly understood problem or goal. It defines:

1. **Input:** the information or starting conditions it needs.
2. **Steps:** the ordered operations and decisions to perform.
3. **Output:** the result it is intended to produce.
4. **Stopping condition:** how the procedure knows it is finished.

The steps must be sufficiently precise that they do not depend on someone guessing what the instructions mean. A procedure that can continue forever or never reaches a defined result is not a useful solution to a task that is expected to finish.

### A worked example: find the tallest plant

Use a small set of measured plant heights. The task is to identify the tallest plant without needing to sort every plant from shortest to tallest.

1. Start by treating the first plant as the tallest seen so far.
2. Look at the next plant.
3. If it is taller than the current tallest, remember this plant instead.
4. Continue until every plant has been checked.
5. Report the plant currently remembered as tallest.

The input is the set of plant measurements; the repeated comparison is the procedure; the output is the tallest plant. The process stops after the last plant has been checked.

This example makes sequence, comparison, a conditional choice, repetition and a stopping condition visible without requiring code.

### What makes an algorithm useful?

- **Clear:** each step has an unambiguous meaning.
- **Finite:** it reaches a stopping point for the inputs it is designed to handle.
- **Correct:** it produces the intended result when its assumptions and input conditions are met.
- **Practical:** it uses reasonable time and resources for the size of the problem.

These are qualities to reason about, not a formal checklist that every beginner must memorise. An algorithm can be correct but too slow for a large problem; a fast procedure can be useless if it gives the wrong answer.

### More than one solution

A problem can often be solved by different algorithms. They may produce the same correct result while differing in the number of steps, memory used, clarity or suitability for the situation. The best choice depends on the problem, its inputs and the constraints.

Do not introduce formal complexity analysis here. The reader only needs the intuition that the amount of work can grow as the input grows, and that this affects practicality.

## Essential limits and common confusion

- An **algorithm** is the procedure; a **program** expresses instructions in a programming language so a computer system can carry them out. An algorithm can be described without being implemented as a program.
- A programming language is not an algorithm. The same algorithm can be expressed in different languages.
- An algorithm is not simply any list of steps: the steps must address a defined problem and lead to an intended result under stated conditions.
- Correctness depends on the problem definition, assumptions and valid inputs. Ambiguous requirements can make an apparently precise procedure solve the wrong problem.
- Efficiency is not only about how quickly one small example runs. The amount of work and resources may matter much more as inputs grow.
- Not every problem has a known practical algorithm that solves it exactly within available resources.
- Do not imply there is always one best algorithm independent of context.

## Boundaries and coherence

**This page teaches:**
- The idea of an algorithm as a precise, finite procedure.
- The relationship between a problem, input, steps, decisions, stopping condition and output.
- Why clarity, correctness and practical efficiency matter.
- That different procedures can solve the same problem with different trade-offs.

**It does not teach:**
- A coding tutorial, programming syntax, variables, loops or functions in a specific language (DNAI-017 introduces programming languages).
- Data structures and their operations or trade-offs (DNAI-019).
- A catalogue or implementation of searching, sorting, graph, cryptographic or machine-learning algorithms.
- Formal time/space complexity, Big O notation, proofs of correctness, recursion, dynamic programming or algorithm-design paradigms.
- Computer architecture or how processors execute machine instructions (DNAI-013 and DNAI-014).

**Earlier context:** DNAI-017 explains one way to express computational instructions, but an algorithm can be understood and described without a programming language or computer. Operating-system process management is not a prerequisite for understanding an algorithm.

**Later ideas it prepares for:** data structures organise information so algorithms can access and manipulate it; later data and AI topics apply algorithms to larger and more specialised problems.

**Related topics and distinction:**
- **DNAI-017 — Programming Languages:** how people express computational instructions; DNAI-018 concerns the logic and sequence of the solution those instructions express.
- **DNAI-019 — Data Structures:** how data is organised; DNAI-018 concerns the procedure that operates on data. Algorithms and data structures work together, but answer different questions.
- **DNAI-032 — SQL and Queries:** query languages let users express data requests; the database system uses algorithms internally to execute them. Do not teach query planning here.

**Sequence check:** DNAI-017 → DNAI-018 → DNAI-019 is a coherent progression from expressing instructions, to designing a procedure, to organising the data those procedures use.

## Approved visual brief — 27 December 2026

**One idea the image should teach:** An algorithm turns a clearly defined task and its input into an output through precise, finite steps.

**Main visual:** A single left-to-right or gently looping visual story showing the tallest-plant procedure. Show a small group of plants with simple height markers; one plant is initially remembered as tallest; each next plant is compared; the remembered tallest changes only when a taller plant is found; the process ends after the final plant and identifies the tallest.

**Natural reading path:** task and input → initialise current tallest → compare the next plant → update only if taller, otherwise keep the current plant → continue while plants remain → report the tallest.

Make the loop's two outcomes unambiguous: **taller → update**; **not taller → keep**. Then move to the next plant. The stopping point is reached only when no unchecked plants remain.

**Essential labels:**
- **INPUT: plant heights**
- **COMPARE**
- **IF TALLER → UPDATE**
- **CHECK NEXT**
- **MORE PLANTS?** (yes → compare next; no → report result)
- **OUTPUT: tallest plant**

Use a small loop/return arrow only if it makes repetition clear. The stopping condition must be visible.

**Approved takeaway:**

**An algorithm is a clear set of steps that turns input into a result—and knows when it is done.**

**What must not be implied:**
- That an algorithm is the same as source code or a programming language.
- That every algorithm must be drawn as a flowchart or written in code.
- That the example sorts all plants; it only tracks the tallest.
- That an algorithm is automatically correct just because its steps are explicit.
- That one procedure is always best for every input size or situation.

**What to omit:** Code syntax, pseudocode blocks, formal flowchart symbols, Big O notation, complexity graphs, algorithm name catalogues, processor diagrams, data-structure diagrams and decorative computer imagery.

**Density intention:** One example and one continuous procedure. The visual should make the repeated comparison and stopping condition immediately understandable. Keep correctness and efficiency as brief supporting ideas for the companion page rather than adding separate panels.

## ARP-02 technical correction brief — DNAI-018

**Disposition:** The approved teaching text and visual brief remain valid. This is an asset-identity correction, not a conceptual redesign. The current DNAI-018 image is unavailable under a valid, correctly named asset; the two swapped v01 files are historical evidence only and must not be embedded or renamed.

**Production target:** `assets/algorithms-v02.png` (candidate must remain outside `assets/` until review and author acceptance).

**Non-negotiable teaching content:** Show one complete, finite procedure that transforms input into an intended output. Use the approved tallest-plant example: initialise the current tallest; compare each next plant; update only if it is taller; continue until no unchecked plants remain; report the remembered tallest. Make the two comparison outcomes and the stopping condition explicit.

**Semantic and technical acceptance requirements:**
- The procedure identifies the tallest plant; it does not sort the plants.
- Input, ordered steps, conditional branch, repetition, output and stopping condition are all legible and logically connected.
- The loop advances to the next unchecked plant after either branch; it must not skip or repeat a plant accidentally.
- The result is the tallest among the checked set only after every plant has been checked.
- An explicit procedure is not automatically correct unless its problem definition, assumptions and inputs are appropriate.
- Do not conflate the algorithm with source code or a programming language.

**Exact identity:** Title `Algorithms`; header `COMPUTERS & SOFTWARE • DNAI-018`; takeaway remains exactly: “An algorithm is a clear set of steps that turns input into a result—and knows when it is done.”

**Must not add:** Code syntax, pseudocode, Big O, complexity graphs, named-algorithm catalogues, processor imagery or data-structure teaching. Correctness and efficiency remain supporting ideas, not additional visual panels.

**Acceptance checks:** Correct topic identity and header; accurate plant comparison loop; visible yes/no outcomes; correct stopping point; exact output; clear beginner reading path; no DNAI-112 content; 16:9 landscape and legible at intended page size. DNAI-018 remains blocked until this replacement passes review and is accepted.

## Companion reader page

The reader page should deepen the visual note with:
- A plain-language explanation of problem definition, input, procedure, output and stopping condition.
- Why instructions need to be precise and why assumptions about valid inputs matter.
- The full tallest-plant example, including why it returns the correct result.
- A short comparison between a correct but inefficient approach and a more practical approach, without formal complexity notation.
- The distinction between an algorithm and a program, and how the same algorithm can be expressed in different programming languages.
- The relationship between algorithms and data structures, preparing for DNAI-019 without teaching its content.

The image should carry the central procedure; the reader page should explain why it works and where the idea generalises.

## Review and approval

- **Teaching text:** Approved 27 December 2026.
- **Architecture and boundary review:** Approved; no architecture change required.
- **Visual brief:** Approved 27 December 2026, after teaching-text approval.
- **Part 2 series label:** Confirmed as `COMPUTERS & SOFTWARE • DNAI-018`.
- **Image:** No valid selected DNAI-018 image. The two swapped v01 files are preserved and unselected; `algorithms-v02.png` is the next valid target.
- **Reader page:** Teaching content retained; publication blocked pending correct, accepted DNAI-018 artwork.
- **Author approval date:** 27 December 2026.

## Review gates before image generation

- [ ] The algorithm is distinguished from a program and programming language.
- [ ] Input, steps, output and stopping condition are clear.
- [ ] The tallest-plant example demonstrates comparison, conditional update and repetition accurately.
- [ ] The example is not misrepresented as sorting.
- [ ] Correctness and efficiency are introduced without formal complexity theory.
- [ ] The distinction from DNAI-017 and DNAI-019 is clear.
- [ ] No code tutorial or algorithm catalogue is introduced.
- [ ] The page is understandable to a complete beginner.
- [ ] The visual brief has one dominant idea and a natural reading path.
- [x] The Part 2 series label is confirmed by the author.
- [x] Teaching text approved before visual brief approval.
- [x] Visual brief approved separately.

## Image generation

Teaching text and visual brief remain approved. The file named `algorithms-v01.png` is not DNAI-018 artwork; preserve it unchanged as a mismatched DNAI-112 image. The file containing DNAI-018 artwork is also preserved under the DNAI-112 filename and must not be silently renamed or embedded. A new, correctly identified DNAI-018 candidate must use `algorithms-v02.png`, remain outside `assets/` until acceptance, and be PNG, landscape, exactly 16:9.

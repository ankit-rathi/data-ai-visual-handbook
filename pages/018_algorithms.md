---
topic_id: DNAI-018
title: "Algorithms"
page_status: blocked
visual_status: asset-mismatch
blueprint: ../topics/DNAI-018-algorithms.md
---

# DNAI-018 — Algorithms

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

 > **Publication blocked — asset filename/content mismatch identified 29 December 2026.** The file `algorithms-v01.png` visibly contains DNAI-112 Human-Centred AI Applications and Interaction artwork, not Algorithms. It is preserved unchanged and is not embedded here. The Algorithms teaching text remains available for editorial reference; restore publication only after a correctly named DNAI-018 visual has been reviewed and selected.

An **algorithm** is a clear, finite procedure for solving a problem. It describes what information is needed, what steps to follow, what decisions to make and when to stop. Its purpose is to produce an intended result—not simply to list actions.

## From a problem to a procedure

A useful way to understand an algorithm is to separate four things:

- **Input:** the information or starting conditions.
- **Steps:** the ordered operations and decisions.
- **Output:** the result the procedure is meant to produce.
- **Stopping condition:** how we know the procedure is complete.

The instructions must be precise enough that someone can follow them without guessing. A procedure that never reaches its stopping condition cannot finish the task it was designed to solve.

## Example: finding the tallest plant

Imagine a group of plants whose heights have been measured. We want to identify the tallest one. We do not need to arrange every plant from shortest to tallest.

1. Start by remembering the first plant as the tallest seen so far.
2. Look at the next plant and compare its height with the one currently remembered.
3. If the new plant is taller, remember the new plant. Otherwise, keep the current one.
4. Continue until every plant has been checked.
5. Report the plant still remembered.

After each comparison, the remembered plant is the tallest among all the plants checked so far. When every plant has been checked, it must therefore be the tallest in the whole group. The stopping condition is clear: there are no unchecked plants left.

This small procedure contains building blocks of many algorithms: sequence, comparison, conditional choice, repetition and termination.

## Correctness and practicality

A procedure can be clear and still solve the wrong problem. Correctness depends on a well-defined goal, suitable inputs and assumptions that match the situation.

Different algorithms can solve the same problem. One may be easier to understand; another may use less time or memory as the input grows. A solution that works for five items may become impractical for five million. There is not always one best choice independent of context.

The tallest-plant procedure checks each plant once. Sorting the entire group would do extra work if all we need is the tallest plant. The point is not to memorise a performance formula, but to notice that the way we solve a problem affects the work required.

## Algorithm, program and data structure

An **algorithm** is the procedure. A **program** expresses instructions in a programming language so a computer system can carry them out. The same algorithm can be expressed in different programming languages, and an algorithm can be described without writing a program.

A **data structure** is a way of organising data. Algorithms and data structures work together, but they answer different questions: how is the information organised, and what procedure should operate on it?


---

[Part 2 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Previous concept: DNAI-017 — Programming Languages](../topics/DNAI-017-programming-languages.md) | [Next concept: DNAI-019 — Data Structures](../topics/DNAI-019-data-structures.md)

# DNAI-017 — Programming Languages

**Part:** 2 — Understanding computers and software  
**Position:** Concept 17  
**Prerequisites:** DNAI-013 — Bits, Bytes and Binary; DNAI-014 — Computer Hardware; DNAI-016 — Operating Systems and Processes  
**Planned image:** `assets/programming-languages-v01.png`  
**Status:** Text blueprint ready for author review; image generation not authorised.

## Purpose

Explain programming languages as formal ways for people to express instructions that can be translated or interpreted for computers to execute. Introduce the relationship between source code, translation or interpretation, and execution.

The reader should understand why programming languages exist, how they differ from natural languages, and why different languages offer different ways to express computational work. This is a conceptual introduction, not a coding lesson or language comparison.

## Core teaching

- A **programming language** is a formal language with defined syntax and meaning, used to express instructions and computations.
- **Source code** is the human-readable form of a program written in a programming language.
- A computer's processor executes machine instructions. Source code generally needs to be translated, compiled, interpreted or otherwise processed through a language implementation and runtime environment.
- A **compiler** translates source code into another form, often machine code or an intermediate representation, before or as part of execution.
- An **interpreter** executes a program by analysing and carrying out its instructions, often with help from runtime components. Real language implementations can combine compilation and interpretation.
- A **runtime** provides the environment and services needed while a program executes. Do not imply every language uses the same runtime model.
- Programming languages provide abstractions that let people express logic without manually writing every low-level machine instruction.
- Different languages make different trade-offs in readability, control, performance, safety, ecosystem and suitability for particular tasks.
- A language is not the same thing as the program written in it, and source code is not itself the running process.

Use examples such as Python, Java, JavaScript, C and SQL only as recognisable names. Avoid suggesting that all are used for exactly the same purposes or execute in identical ways.

## Simple running example

Use a tiny conceptual instruction for the Maple garden log:

**Task:** record that the Maple plant was checked today.

Show:
1. A person expresses the task as a short high-level instruction in source code or pseudocode.
2. A language implementation translates or interprets the instructions into operations the computer can execute.
3. The running program uses operating-system services to read or write the garden log.
4. The result is a saved record.

Use pseudocode rather than a full language tutorial, for example:

`record_check("Maple", "healthy")`

Label this as illustrative pseudocode, not executable code in a particular language. Do not imply one line directly maps to one machine instruction.

## Why it matters

Programming languages are how people build software, automate tasks and express computational ideas. They provide layers of abstraction between human problem-solving and the machine instructions executed by hardware. Understanding this relationship prepares readers for algorithms, data structures and software development.

## Important boundaries

This page introduces programming languages and their execution path at a high level.

Do not:
- Teach variables, loops, conditionals, functions or data structures as a programming tutorial; these concepts can be introduced in later relevant pages.
- Teach algorithms in depth; DNAI-018 owns algorithms.
- Compare language syntax or performance through benchmarks.
- Teach compilers, interpreters, virtual machines, bytecode or JIT compilation technically.
- Teach CPU instruction sets, assembly language or machine-code encoding.
- Teach software architecture, APIs or application development workflows.
- Suggest all programming languages are compiled or all are interpreted.
- Suggest a compiler alone guarantees a program is correct, safe or efficient.
- Suggest programming languages are simply English-like commands or that source code is directly executed by hardware in every case.

Clarify the distinction:
- **Programming language:** the formal system used to express instructions.
- **Source code:** a program written in that language.
- **Compiler/interpreter/runtime:** parts of the implementation path that prepare, execute or support the program.
- **Process:** the running instance introduced in DNAI-016.

## Suggested page structure

Use one connected transformation from intention to running software:

1. Start with a person wanting to record a Maple plant check.
2. Show a small source-code/pseudocode card labelled **instructions written by a person**.
3. Show a translation/execution bridge labelled **compiler / interpreter / runtime** with a note that implementations differ.
4. Show machine execution on the computer, coordinated with the operating system.
5. End with the saved garden record as the result.
6. Add a small comparison of high-level language versus machine instructions only if it can be shown without technical detail.

Avoid a long list of languages or a code-heavy page. The key visual is the bridge between human expression and computer execution.

## Suggested wording

- **Programming language:** A formal way to express instructions and computations.
- **Source code:** Instructions written in a programming language.
- **Compiler / interpreter:** Software that helps translate or execute source code.
- **Runtime:** The environment that supports a program while it runs.

Central takeaway:

**Programming languages let people express computations in forms that computer systems can execute.**

## What the reader should remember

A programming language gives people a structured way to express instructions. Source code is processed by language tools and runtime components so that the computer can carry out the program.

## Review gates before image generation

- [ ] Programming language, source code and running program are distinguished.
- [ ] Compiler, interpreter and runtime are introduced without claiming a single universal execution model.
- [ ] The example is clearly labelled pseudocode and is not presented as executable syntax.
- [ ] The page explains abstraction without implying source code is directly executed by hardware in every case.
- [ ] It does not drift into a coding tutorial or language popularity contest.
- [ ] Algorithms and data structures are left for their own topics.
- [ ] The operating-system/process relationship is consistent with DNAI-016.
- [ ] The page is understandable to a complete beginner.
- [ ] The visual plan has one dominant idea and balanced density.
- [ ] Author has approved the text and visual plan.

## Image generation

Generate one image only after author approval.

- **Filename:** programming-languages-v01.png
- **Path:** `assets/programming-languages-v01.png`
- **Format:** PNG, landscape, exactly 16:9.

# DNAI-014 — Computer Hardware

**Part:** 2 — Understanding computers and software  
**Position:** Concept 14  
**Prerequisites:** DNAI-013 — Bits, Bytes and Binary  
**Planned image:** `assets/computer-hardware-v01.png`  
**Status:** Teaching text and visual brief author-approved. The correctly named, manually uploaded v01 visual is author-approved for production and selected for the published reader page.

## Purpose

Introduce computer hardware as the physical components that make computing possible. Help the reader recognise the roles of the processor, working memory, persistent storage, input devices and output devices, and understand how they cooperate when a computer performs a task.

This page follows the bit-and-byte foundation. It should move from the abstract representation of digital information to the physical system that processes, holds and exchanges it.

## Core teaching

- **Computer hardware** means the physical components of a computer system.
- The **central processing unit (CPU)** executes instructions and performs operations. It coordinates much of the computer's processing, but it is not the whole computer.
- **Memory** holds information that the computer needs while work is being performed. The next topic explains memory and storage more carefully.
- **Storage** keeps data and programs for longer-term use, including when the computer is switched off.
- **Input devices** allow data or instructions to enter a system: examples include a keyboard, mouse, camera, microphone or sensor.
- **Output devices** present results: examples include a screen, speaker or printer.
- A computer system may include specialised processors, such as a graphics processing unit (GPU), as well as many supporting components. Keep this introduction focused on roles, not component catalogues.
- Components work together. A task usually involves data entering, being held, processed and then presented or stored.

Avoid implying that every computer has the same physical shape or that all components must be separate chips. Phones, laptops, servers and embedded devices arrange hardware differently.

## Simple running example

Use the task **open and view a photograph of the Maple plant** on a laptop.

Show the flow:
1. The user selects the photograph using a touchpad or mouse (input).
2. The computer reads the photograph from persistent storage.
3. Working memory holds the information needed while the application is open.
4. The CPU executes instructions involved in opening and displaying it.
5. The screen presents the image (output).

The sequence is simplified: real systems overlap and coordinate many operations. State this gently rather than drawing a falsely rigid pipeline.

## Why it matters

Understanding hardware helps readers connect software behaviour to the physical resources that support it. It explains why computers need processing, working memory, storage and ways to receive and present information. It also prepares readers to understand operating systems, applications, performance and cloud infrastructure.

## Important boundaries

This page teaches the major roles in a general-purpose computer system.

Do not:
- Teach transistor physics, logic gates, CPU instruction sets or motherboard circuitry.
- Teach CPU architecture, registers, caches, clock speed or parallel execution in depth.
- Teach RAM versus storage technically; DNAI-015 owns that distinction.
- Teach operating systems, processes or application software; DNAI-016 and later topics own these.
- Teach networks, cloud architecture or distributed systems.
- List every peripheral or hardware category.
- Suggest that the CPU alone performs all computing.
- Suggest that every computer contains a separate GPU or has the same component layout.
- Imply that the simplified photo-viewing flow is a strict sequence in every machine.

Clarify the distinction:
- **Hardware:** the physical parts of the system.
- **Software:** the instructions and programs that tell hardware what work to perform. Programming languages and software are developed in later topics.

## Suggested page structure

Use a laptop as the central illustration, with a simple cutaway or surrounding callouts:

1. **Input:** touchpad/mouse and keyboard.
2. **Processing:** CPU, shown as the component executing instructions.
3. **Working memory:** a temporary workspace, named but not explained in depth.
4. **Storage:** a persistent place for the photograph and application.
5. **Output:** screen and speakers.

Connect the components through the Maple photograph task. Use arrows to show cooperation, not a rigid one-way production line. Add a small note that a phone or server contains the same broad roles in a different arrangement.

## Suggested wording

- **Hardware:** The physical components of a computer.
- **CPU:** The component that executes instructions and performs processing.
- **Input:** Data or instructions entering the system.
- **Output:** Results presented by the system.

Central takeaway:

**A computer works because physical components cooperate to receive, process, hold and present information.**

## What the reader should remember

Hardware is the physical foundation of computing. Processing, memory, storage, input and output have different roles, and a computer task depends on them working together.

## Review gates before image generation

- [ ] Hardware is clearly distinguished from software.
- [ ] CPU is described as an important processor, not the entire computer.
- [ ] Processing, memory, storage, input and output have distinct roles.
- [ ] The Maple-photo example connects the roles into one understandable task.
- [ ] Memory and storage are not explained in depth before DNAI-015.
- [ ] The illustration does not imply every device has an identical component layout.
- [ ] No unnecessary component catalogue or technical specifications appear.
- [ ] The page is understandable to a complete beginner.
- [ ] The visual plan has one dominant idea and balanced density.
- [ ] Author has approved the text and visual plan.

## Image and publication status

The author-uploaded `assets/computer-hardware-v01.png` is accepted as author-approved production artwork under the manual-upload convention. It is selected for the published reader page. Preserve it unchanged; any future revision must use the next version number and retain the previous version.

- **Selected image:** [`computer-hardware-v01.png`](../assets/computer-hardware-v01.png)
- **Series label:** `COMPUTERS & SOFTWARE • DNAI-014`
- **Reader page:** `pages/014_computer-hardware.md`
- **Status:** Published with author-approved artwork.

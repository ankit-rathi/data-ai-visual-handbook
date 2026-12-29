# DNAI-016 — Operating Systems and Processes

**Part:** 2 — Understanding computers and software  
**Position:** Concept 16  
**Prerequisites:** DNAI-014 — Computer Hardware; DNAI-015 — Memory and Storage  
**Planned image:** `assets/operating-systems-and-processes-v01.png`  
**Status:** Text blueprint ready for author review; image generation not authorised.

## Purpose

Explain what an operating system does and introduce a process as a running instance of a program. Show how the operating system provides common services and coordinates access to hardware resources so applications can run.

This page follows the hardware and memory/storage foundations. Its central lesson is that applications do not normally manage the physical machine entirely by themselves: the operating system provides a managed environment for running software.

## Core teaching

- An **operating system (OS)** is core system software that manages hardware resources and provides common services for applications and users.
- Examples include Windows, macOS, Linux, Android and iOS. They differ in design and use, but all perform operating-system roles.
- The OS helps manage processors, memory, files, devices, user interaction and permissions.
- An **application** is software designed to help a user perform a task, such as viewing or editing a photograph.
- A **program** is a set of instructions. A **process** is a running instance of a program, together with its execution state and resources.
- The same program can have more than one process or running instance, depending on how it is launched and designed.
- The OS schedules processes to share processor time and manages their access to resources. Avoid implying that each process receives a dedicated processor.
- Applications commonly request services through operating-system interfaces rather than directly controlling every hardware component.
- The OS helps isolate and manage programs, but it does not make failures or security problems impossible.

Keep the explanation conceptual. The reader does not need to learn kernel architecture, system calls or scheduling algorithms here.

## Simple running example

Use a user opening a photograph editor while a browser is already open.

Show:
1. The user launches the photograph editor.
2. The operating system starts a process for it and allocates or coordinates needed resources.
3. The browser and editor can both run, sharing processor time and memory under OS management.
4. The editor asks the OS to access a photograph and display it.
5. The OS and relevant device software help coordinate access to storage and the screen.

The diagram should show the OS as a manager/service layer, not as a person manually directing every instruction. Do not claim every operating system uses an identical internal design.

## Why it matters

Operating systems make general-purpose computers usable. They coordinate shared resources, provide standard ways for applications to work with devices and files, and help keep programs separated. Understanding processes also prepares readers for programming, multitasking, servers and distributed systems.

## Important boundaries

This page introduces the operating system and process concepts only.

Do not:
- Teach operating-system history or compare brands feature by feature.
- Teach kernel modes, system calls, interrupts, drivers or scheduling algorithms in depth.
- Teach threads, concurrency, parallelism, race conditions or deadlocks; these can have dedicated later treatment if required.
- Teach containers, virtual machines or serverless computing; these belong to later cloud/computing topics.
- Teach filesystems, database engines or process-level security models in depth.
- Equate a program with a process.
- Suggest that a process always corresponds to one application window or one user-visible app.
- Suggest the OS guarantees isolation, security or fault-free execution.
- Present the OS as a magical single controller that performs all application work.

Clarify the distinction:
- **Program:** instructions stored in some form.
- **Process:** a running instance of a program.
- **Operating system:** system software that manages resources and provides services used by processes and applications.

## Suggested page structure

Use a layered but friendly illustration:

1. At the bottom, show physical hardware: processor, memory, storage and screen.
2. Above it, show the **operating system** as the resource-management and service layer.
3. Above that, show two applications: browser and photograph editor.
4. Show each application running as a process, with distinct labels.
5. Use a few arrows to show requests for memory, file access and display services passing through the OS.
6. Add a small definition pair: **Program = instructions; Process = running instance.**

Avoid a dense operating-system architecture chart. The page should make the relationship between hardware, OS and running applications immediately clear.

## Suggested wording

- **Operating system:** System software that manages hardware and provides services for applications.
- **Program:** A set of instructions.
- **Process:** A running instance of a program.

Central takeaway:

**The operating system manages shared computer resources so programs can run as processes.**

## What the reader should remember

The operating system sits between applications and the computer's resources, coordinating access and providing common services. A process is a running instance of a program, not simply the program file itself.

## Review gates before image generation

- [ ] The operating system's role is distinct from application software.
- [ ] Program and process are clearly distinguished.
- [ ] The example shows more than one process sharing system resources.
- [ ] OS management is described without implying a single rigid architecture.
- [ ] The diagram does not suggest each process owns a dedicated CPU.
- [ ] Kernel internals, scheduling algorithms and advanced concurrency are kept out.
- [ ] Security and isolation are not overstated.
- [ ] The page connects naturally to hardware and memory/storage without repeating them.
- [ ] The page is understandable to a complete beginner.
- [ ] The visual plan has one dominant idea and balanced density.
- [ ] Author has approved the text and visual plan.

## Image generation

Generate one image only after author approval.

- **Filename:** operating-systems-and-processes-v01.png
- **Path:** `assets/operating-systems-and-processes-v01.png`
- **Format:** PNG, landscape, exactly 16:9.

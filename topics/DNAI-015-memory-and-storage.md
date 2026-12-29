# DNAI-015 — Memory and Storage

**Part:** 2 — Understanding computers and software  
**Position:** Concept 15  
**Prerequisites:** DNAI-013 — Bits, Bytes and Binary; DNAI-014 — Computer Hardware  
**Planned image:** `assets/memory-and-storage-v01.png`  
**Status:** Teaching text and visual brief author-approved. The correctly named, manually uploaded v01 visual is author-approved for production and selected for the published reader page.

## Purpose

Explain the practical difference between a computer's working memory and persistent storage. Give the reader a durable mental model: memory is the active workspace used during computing; storage keeps information for later use.

This page deepens two hardware roles introduced in DNAI-014. It should explain why both are needed without turning into a hardware-buying guide or a catalogue of technologies.

## Core teaching

- **Memory** is used to hold data and instructions that a computer needs readily available while it is working.
- In everyday computer discussions, **memory** often refers to main memory, commonly RAM (random-access memory).
- **Storage** keeps programs and data for longer-term use, including when the device is powered off.
- RAM is typically volatile: its contents are not retained when power is removed. Persistent storage is designed to retain information without continuous power.
- Memory and storage serve different purposes and complement each other. One is not simply a faster or slower version of the other.
- A computer commonly loads information from storage into memory so the processor can work with it. Changes may later be saved back to storage.
- Memory capacity, storage capacity and processing speed are different characteristics. Do not conflate them.
- There are different technologies and architectures. RAM and solid-state drives are useful familiar examples, but avoid implying that every system uses exactly the same arrangement.

Be careful with simplified claims: modern systems use caches, virtual memory and other layers. Mention that the real picture has additional layers only if needed to avoid presenting the beginner model as the whole architecture.

## Simple running example

Use the Maple photograph editing task:

1. The original photograph is saved in persistent storage.
2. When opened, the computer brings the information needed for the task into working memory.
3. The application and the image occupy working memory while the user edits.
4. When the user saves, the updated version is written to persistent storage.
5. Closing the application frees some working memory; the saved photograph remains available.

Do not claim every edit is saved only at the moment the user presses Save; autosave and application behaviour vary. Phrase this as the simplified idea of saving changes.

## Why it matters

This distinction explains why a computer can have plenty of storage but still struggle when many applications are open, or have ample memory but insufficient room for more files. It helps readers understand performance, capacity and why data must often move between storage and memory during work.

## Important boundaries

This page teaches the conceptual difference between working memory and persistent storage.

Do not:
- Teach detailed memory hierarchy, CPU caches, registers or cache coherence.
- Teach virtual memory, paging, swapping or memory management algorithms.
- Compare DRAM, SRAM, NAND flash, hard disks or storage interfaces technically.
- Provide hardware purchasing advice or performance benchmarks.
- Teach file systems, databases or object storage; these have later homes.
- Teach operating-system process scheduling; DNAI-016 owns processes.
- Suggest that all memory is volatile or that all storage has identical durability.
- Suggest that storage is a backup; persistence does not guarantee protection from loss.
- Treat memory and storage as interchangeable terms.

Clarify the distinction:
- **DNAI-014:** identifies memory and storage as different hardware roles.
- **DNAI-015:** explains working memory versus persistent storage.
- **DNAI-016:** explains how the operating system and running processes use system resources at a higher level.

## Suggested page structure

Use a desk/workspace metaphor paired with a simple computer cutaway:

1. Show a labelled cabinet or bookshelf as **storage**: the Maple photograph remains there when the work session ends.
2. Show an open desk as **memory**: the photograph and tools currently needed for editing are within reach.
3. Connect the storage location to the active workspace with an arrow labelled **load**.
4. Show a second arrow back labelled **save**.
5. Add two concise contrasts:
   - **Memory:** active working space; usually temporary.
   - **Storage:** keeps files and programs for later.
6. Include a small caution: **Persistent does not mean backed up.**

The metaphor must not imply that memory is literally a desk or that storage is always a file cabinet. Keep the actual computer components visible as the anchor.

## Suggested wording

- **Memory (RAM):** Working space that holds information the computer is using.
- **Storage:** Keeps programs and data for later use.
- **Load:** Bring needed information from storage into memory.
- **Save:** Write changes or results to persistent storage.

Central takeaway:

**Memory helps a computer work now; storage keeps information for later.**

## What the reader should remember

Memory and storage are complementary. Working memory holds what the computer needs during a task; persistent storage keeps information available beyond the current working session.

## Review gates before image generation

- [ ] Working memory and persistent storage are distinguished clearly.
- [ ] Volatility is described accurately without overgeneralising.
- [ ] The Maple-photo example shows loading, working and saving.
- [ ] Capacity and performance are not conflated.
- [ ] The metaphor supports rather than replaces the technical explanation.
- [ ] Persistence is not confused with backup or guaranteed durability.
- [ ] Advanced memory hierarchy and virtual memory are kept out.
- [ ] The page does not repeat the general hardware overview from DNAI-014.
- [ ] The page is understandable to a complete beginner.
- [ ] The visual plan has one dominant idea and balanced density.
- [ ] Author has approved the text and visual plan.

## Image and publication status

The author-uploaded `assets/memory-and-storage-v01.png` is accepted as author-approved production artwork under the manual-upload convention. It is selected for the published reader page. Preserve it unchanged; any future revision must use the next version number and retain the previous version.

- **Selected image:** [`memory-and-storage-v01.png`](../assets/memory-and-storage-v01.png)
- **Series label:** `COMPUTERS & SOFTWARE • DNAI-015`
- **Reader page:** `pages/015_memory-and-storage.md`
- **Status:** Published with author-approved artwork.

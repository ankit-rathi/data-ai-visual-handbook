---
topic_id: DNAI-015
title: "Memory and Storage"
page_status: published
visual_status: author-approved
image: ../assets/memory-and-storage-v01.png
blueprint: ../topics/DNAI-015-memory-and-storage.md
---

# Memory and Storage

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Memory and Storage — approved visual note](../assets/memory-and-storage-v01.png)

Computers need a place to keep information they are actively using and a way to retain programs and data for later. These are two different roles: **working memory** supports current activity; **persistent storage** keeps information beyond the immediate task.

## Memory is the active workspace

In everyday computer discussions, memory often means main memory, commonly **random-access memory (RAM)**. It holds data and instructions that the processor and running programs need readily available while work is being performed.

RAM is typically volatile: its contents are not retained when power is removed. This is why unsaved work held only in working memory may be lost if a device suddenly loses power. This is a general model; computer systems also use other kinds and layers of memory.

## Storage keeps information for later

Persistent storage keeps programs and data beyond the current working session. A solid-state drive (SSD) is a familiar example. Information saved there is designed to remain available when the computer is switched off.

Persistent does not mean indestructible or backed up. A storage device can fail, a file can be deleted and data can be damaged. A backup is a separate copy or recovery arrangement intended to help protect against loss.

## How they work together

Consider editing the Maple photograph:

1. The original photograph is saved in persistent storage.
2. When you open it, the computer brings the information needed for the task into working memory.
3. The application and image occupy memory while you work.
4. When you save, the updated version is written to persistent storage.
5. When you close the application, some working memory can be made available for other tasks; the saved photograph remains in storage.

This is a simplified model. Applications may save automatically, and modern computers use additional layers such as processor caches and virtual memory. Those mechanisms do not remove the basic distinction between active working space and persistent storage.

## Capacity is not speed

Memory capacity, storage capacity and processing speed describe different characteristics. A computer can have plenty of storage but struggle when many applications need working memory at once. It can also have ample memory but run out of room to keep more files. These are different constraints, not interchangeable measures.

**Remember:** Memory helps a computer work now; storage keeps information for later.


---

[← Previous reader page: Computer Hardware](./014_computer-hardware.md) | [↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Next reader page: Containers and Serverless Computing →](./025_containers-and-serverless-computing.md)

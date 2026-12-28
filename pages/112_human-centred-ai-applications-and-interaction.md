---
topic_id: FND-112
title: "Human-Centred AI Applications and Interaction"
page_status: blocked
visual_status: asset-mismatch
image: ../assets/human-centred-ai-applications-and-interaction-v01.png
blueprint: ../topics/FND-112-human-centred-ai-applications-and-interaction.md
---

# FND-112 — Human-Centred AI Applications and Interaction

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

> **Publication blocked — visual asset mismatch identified 28 December 2026.** The file currently stored under the FND-112 image filename displays FND-18 — Algorithms artwork. It is preserved unchanged for traceability, but is not used as the FND-112 visual. The approved teaching text below remains available for editorial reference; restore publication only after a correct FND-112 visual has been reviewed and selected.

A useful AI application is not successful simply because a model can produce an answer. It must help a person accomplish a real task through an interaction that is understandable, useful, accessible and appropriately controlled.

## Start with the person's goal

Human-centred AI design begins by understanding what a person is trying to accomplish, the context in which they are working and what a successful outcome means. The starting point is the task—not the availability of a model feature looking for a use.

The application should make the AI's role clear. People need to understand whether the system is suggesting, summarising, generating, deciding or taking an action. It should not imply capabilities it does not have.

## Make output understandable and reviewable

An AI-generated answer may sound fluent without being correct. Present output in a form that supports the task, and show relevant context, evidence, assumptions or limitations when they help a person assess it. A source link can help verification, but it does not prove that the answer is correct.

People should have practical ways to inspect and correct the result. Depending on the task, this may mean editing, rejecting, retrying, supplying more context, undoing an action or escalating to a person.

## Keep meaningful control with people

Human control is more than adding an approval button. A person needs enough understanding, time, context and authority to make a meaningful choice. The level of review should be proportionate to the impact and reversibility of the action.

In the support-reply example, the AI prepares a suggested customer response. The worker checks relevant context, edits or rejects the draft, and deliberately chooses whether to send it. The AI suggestion is not itself a verified fact or a completed action.

Not every interaction needs the same steps. A low-impact suggestion and an irreversible consequential action call for different levels of visibility and control.

## Design for different people and contexts

Accessibility and inclusion are core design responsibilities. People differ in ability, language, experience, device and interaction preference. A design that is clear to one user may be confusing or unusable to another.

The goal is calibrated trust: people should be able to rely on the system where it is useful and question it where it is uncertain or limited. Neither blind reliance nor blanket distrust is the objective.

## What human-centred design does not guarantee

Human review does not automatically make an AI system safe or correct. Sources do not guarantee truth, feedback can be incomplete or biased, and a friendly conversational interface is not necessarily usable. Human-centred interaction also does not remove model limitations, privacy risks, bias or the need for governance.

The application should support human judgement—not quietly transfer every responsibility for detecting system failures to the user.


---

[Part 8 — Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Previous concept: FND-111 — Deploying and Operating Generative AI Systems](../KNOWLEDGE_ARCHITECTURE.md) | [Next concept: FND-113 — AI Agents and Agentic Systems](../KNOWLEDGE_ARCHITECTURE.md#part-8--agents-and-ai-applications)

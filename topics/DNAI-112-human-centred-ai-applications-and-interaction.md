# DNAI-112 — Human-Centred AI Applications and Interaction

**Part:** 8 — Agents and AI Applications  
**Position:** Concept 112  
**Prerequisites:** DNAI-020 — Software, Applications and Services; DNAI-022 — APIs and Interfaces; DNAI-108 — Hallucinations and Model Limitations; DNAI-109 — Generative AI Evaluation; DNAI-111 — Deploying and Operating Generative AI Systems  
**Previous concept:** DNAI-111 — Deploying and Operating Generative AI Systems  
**Next concept:** DNAI-113 — AI Agents and Agentic Systems  
**Next valid image target:** `assets/human-centred-ai-applications-and-interaction-v02.png`  
**Required visual header label:** `AGENTS & AI APPLICATIONS • DNAI-112` (confirmed).  
**Status:** Teaching text and visual brief approved 27 December 2026. The file uploaded as `assets/human-centred-ai-applications-and-interaction-v01.png` was found on 28 December 2026 to contain DNAI-018 Algorithms artwork, not DNAI-112. Preserve v01 unchanged; correct DNAI-112 artwork is outstanding and the reader page is publication-blocked. The next valid DNAI-112 artwork must use v02.

## Purpose

Explain that an AI application is not successful simply because a model can produce an answer. It must help a person accomplish a real task through an interaction that is understandable, useful, accessible and appropriately controlled.

The reader should understand how to shape the relationship between a person and an AI capability: what the person is trying to do, what the system can and cannot do, how results are presented, how people can correct or reject them, and when control should remain with the person.

This is a human-centred introduction to AI application interaction, not a general user-interface design textbook.

## Teaching responsibility

- **Teaching shape:** Comparative / relational, supported by a simple interaction process.
- **Why this concept needs its own page:** The surrounding topics explain software interfaces, model capabilities, evaluation, production operation and agent mechanisms. They do not explain the human experience of using an AI-powered application or how design choices affect user understanding, control and trust.
- **One-sentence central idea:** A useful AI application is designed around the person's task and keeps the system's capabilities, uncertainty and actions understandable and appropriately under human control.
- **Beginner-friendly explanation:** Human-centred AI design starts with what a person needs to accomplish, then shapes how AI helps—making its contribution understandable, allowing correction and keeping people able to make meaningful choices.
- **Why it matters:** Fluent or confident-looking output can be mistaken for certainty. Poor interaction can hide limitations, make errors difficult to correct, encourage over-reliance or leave users unsure what the system has done. Good interaction helps people use AI capabilities without surrendering judgement or control.

## Core teaching

Use one complete interaction as the teaching spine:

1. **Understand the person's goal.** Identify the task, the user's context, constraints and what a successful outcome means. Do not begin with a model feature and search for a reason to use it.
2. **Set a clear role for AI.** Make clear what the system assists with, what it does not know or do, and what remains the person's responsibility. The system should not imply capabilities it does not have.
3. **Present useful output and context.** Show the result in a form that supports the task. Where relevant, communicate uncertainty, source or evidence, assumptions and limitations in ways the user can understand.
4. **Enable review and correction.** Let people inspect, edit, reject, retry or provide additional context. Make errors recoverable; do not trap the user in a single generated answer or opaque process.
5. **Preserve meaningful user control.** Ask for confirmation before consequential actions. Make system actions and their consequences visible. Provide a clear way to stop, undo or escalate when feasible.
6. **Learn from use responsibly.** Use feedback and observed task outcomes to improve the experience, while respecting privacy, accessibility and user expectations.

Not every AI interaction needs all six steps as separate interface elements. They are design questions, not a mandatory screen template.

## Essential design ideas

- **Task before technology:** design for the user's actual goal, not merely for showcasing a model.
- **Clear expectations:** explain the system's role and relevant limits at the moment they matter. Generic disclaimers cannot compensate for misleading interaction.
- **Appropriate uncertainty:** avoid presenting uncertain output as established fact. Communicate confidence or uncertainty only when the signal is meaningful and well-founded; do not invent numerical confidence.
- **Evidence and provenance:** where users need to verify an answer, make relevant sources or supporting evidence inspectable. A citation or source link does not automatically prove an answer is correct.
- **Correction and recovery:** support editing, retrying, providing context, undoing actions and escalating to a person where appropriate.
- **User agency:** people should understand when AI is suggesting, generating, deciding or acting. Preserve human choice where the stakes or consequences require it.
- **Accessibility and inclusion:** consider different abilities, devices, languages, levels of expertise and interaction preferences. Do not assume every user can interpret the same visual or textual cues.
- **Calibrated trust:** help users rely on the system where it is useful and question it where it is uncertain or limited. The goal is neither maximum trust nor blanket distrust.

## Example

Use a **support worker preparing a reply to a customer**:

- The worker's goal is to respond accurately and empathetically, not simply to receive generated text.
- The AI drafts a suggested reply and makes clear that it is a draft.
- Relevant customer details or policy sources are visible when they support verification.
- The worker can edit, reject or ask for a revision.
- Sending the reply remains a deliberate human action in this example.
- If the system lacks enough context, it asks for clarification or signals that the suggestion needs review rather than inventing missing facts.

This example illustrates assistance and human control. Do not turn it into a full agent/tool-use lesson.

## Important limits and common confusion

- Human-centred design does not mean adding a human approval click to every action. The appropriate level of control depends on impact, reversibility, context and user need.
- A human in the loop is not automatically effective; the person needs time, context, capability and genuine authority to intervene.
- More explanation is not always more useful. Present information at the point and level needed for the task.
- Showing sources does not guarantee correctness; users need enough context to assess relevance and support.
- User feedback can be incomplete, biased or unrepresentative. Do not treat it as a perfect measure of quality.
- Accessibility is not an optional polish step or a synonym for visual simplicity.
- A friendly conversational interface is not necessarily usable, safe or appropriate.
- Human-centred interaction does not eliminate model limitations, bias, privacy risks or the need for governance.

## Boundaries and coherence

**This page teaches:**
- Designing AI interaction around human goals and context.
- Making AI's role and limitations understandable.
- Supporting review, correction, recovery and user control.
- Communicating relevant uncertainty and evidence.
- Accessibility and calibrated trust as design responsibilities.

**It does not teach:**
- General interface design patterns, visual design systems or a comprehensive HCI curriculum.
- API protocols or interface implementation (DNAI-022).
- Model internals, prompting or retrieval mechanics (Part 7).
- Evaluation methodology and benchmark design (DNAI-109).
- Production deployment and operations (DNAI-111).
- The definition and architecture of AI agents, feedback loops, planning or tool use (DNAI-113 onward).
- The full disciplines of fairness, privacy, safety, security or AI governance (Part 9), though these must inform the design.

**Earlier ideas it relies on:** software applications and interfaces; model capabilities and limitations; generative AI evaluation; and the operational fact that AI applications are running systems that can change and fail.

**Later ideas it prepares for:** AI agents and agentic systems. An agent may use tools and take steps on a user's behalf, which makes task boundaries, visibility, confirmation and recovery even more important.

**Related topics and distinction:**
- DNAI-020 and DNAI-022 explain software applications and interfaces as technical concepts; this page asks whether the interaction serves people well.
- DNAI-108 explains model limitations; this page explains how an application should communicate relevant limitations to its users.
- DNAI-109 evaluates generated output and task quality; this page considers whether people can understand and use the system effectively.
- DNAI-111 covers operating the service; this page covers the interaction experienced by the person.
- DNAI-121 (Permissions, Sandboxes and Human Approval) covers controls around agent permissions and consequential actions; this page introduces user agency at the application interaction level without teaching the security/control architecture.

## Approved visual brief — 27 December 2026

**One idea the image should teach:** An AI application should support a person's goal while keeping the AI's role visible and the person able to review, correct and choose.

**Possible main visual:** One support worker and one AI assistant working on a customer reply. The worker's task is central; the AI offers a clearly labelled draft; the worker checks the supporting context, edits the draft and chooses whether to use it.

**Natural reading path:** human goal → AI assistance → visible context and limitations → human review/correction → deliberate outcome.

**Essential labels:**
- **PERSON'S GOAL**
- **AI SUGGESTION — REVIEW**
- **CHECK CONTEXT**
- **EDIT / REJECT / USE**
- **PERSON CHOOSES — SENDS DELIBERATELY**

**Approved takeaway:**

**Good AI applications help people act with understanding and control—not just receive generated answers.**

**What must not be implied:**
- That every AI answer is correct because it is fluent or sourced.
- That human review automatically makes a system safe.
- That every interaction requires the same approval steps.
- That the AI is always a chatbot or conversational interface.
- That the human should be made responsible for detecting every hidden system failure.

**What to omit:** Generic UI component catalogues, wireframe grids, code, agent architecture, tool-call diagrams, multi-agent systems, detailed governance checklists and unsupported confidence percentages.

**Density intention:** One human task, one AI contribution and a visible review/control relationship. Use a few labels only; avoid a checklist-heavy infographic.

## ARP-02 technical correction brief — DNAI-112

**Disposition:** The approved teaching text and visual brief remain valid. The existing file named `human-centred-ai-applications-and-interaction-v01.png` actually depicts DNAI-018 Algorithms; it is preserved unchanged and is not DNAI-112 artwork. A correct DNAI-112 image is outstanding. This is an asset-identity correction, not a redesign of the approved concept.

**Production target:** `assets/human-centred-ai-applications-and-interaction-v02.png` (candidate remains outside `assets/` until independent review and author acceptance).

**Non-negotiable teaching content:** Anchor the visual in one real human task: a support worker preparing a customer reply. The worker's goal comes first; AI contributes a clearly labelled draft; relevant context/evidence is inspectable; the person can edit, reject or use the suggestion; sending remains a deliberate human action in this example.

**Natural reading path:** person's goal → AI suggestion (clearly a draft, not verified fact or completed action) → inspect relevant context → edit / reject / use → person chooses whether to send.

**Exact identity and labels:** Title `Human-Centred AI Applications and Interaction`; header `AGENTS & AI APPLICATIONS • DNAI-112`; retain the approved labels `PERSON'S GOAL`, `AI SUGGESTION — REVIEW`, `CHECK CONTEXT`, `EDIT / REJECT / USE`, `PERSON CHOOSES — SENDS DELIBERATELY` and the approved takeaway: “Good AI applications help people act with understanding and control—not just receive generated answers.”

**Semantic and ethical acceptance requirements:**
- The task, not the AI feature, is the starting point.
- The output is visibly a suggestion/draft, not a verified fact or completed action.
- The person can meaningfully inspect, correct or reject the draft; the interaction must not depict a token approval click with no real agency.
- The person, not the AI, deliberately chooses whether to send in this example.
- Context/evidence can support checking but must not be depicted as proof of correctness.
- Do not imply human review automatically makes the system safe or that the person is responsible for detecting every hidden system failure.
- Do not invent numerical confidence or certainty cues.

**Must not add:** Agent architecture, tool calls, autonomous action sequences, generic UI component catalogues, multi-agent systems, detailed governance/security checklists or a universal human-approval step for every AI interaction. Keep the image about human-centred application interaction; DNAI-113 onward teaches agents.

**Acceptance checks:** Correct topic identity and exact header; one clear human task; visible distinction between AI draft and human decision; useful context inspection; meaningful edit/reject/use choice; deliberate send; accessible, uncluttered reading path; no algorithm content; 16:9 landscape and legible at intended page size. DNAI-112 remains publication-blocked until correct artwork is accepted.

## Companion reader page

The companion page should explain:
- How to discover user goals and define what success means.
- Why the AI's role and limits should be clear at the point of use.
- How to communicate uncertainty and evidence without overwhelming the user.
- How editing, rejection, retry, undo and escalation support recovery.
- How accessibility and different user contexts affect interaction.
- Why calibrated trust differs from both blind reliance and blanket distrust.
- Why feedback and user testing need careful interpretation.

The image should establish the human-AI relationship; the reader page should deepen the design reasoning and qualifications.

## Review and readiness gates

- [ ] The person's goal, not the AI feature, is the starting point.
- [ ] AI assistance is visibly distinguished from a verified fact or completed action.
- [ ] The user can inspect, correct or reject the output.
- [ ] Relevant uncertainty and limitations are communicated without fabricated confidence.
- [ ] User control and recovery are proportionate to the consequences.
- [ ] Accessibility is treated as a core design responsibility.
- [ ] The example remains an assistive interaction, not an agent/tool-use lesson.
- [ ] Boundaries with DNAI-020, DNAI-022, DNAI-108, DNAI-109 and DNAI-111 are clear.
- [ ] The hand-off to DNAI-113 (AI Agents) is natural.
- [x] Part 8 visual header convention is confirmed as `AGENTS & AI APPLICATIONS • DNAI-112`.
- [x] Teaching text approved before visual brief approval.
- [x] Visual brief approved separately.

## Image generation

**Asset-integrity exception — 28 December 2026:** visual inspection of `assets/human-centred-ai-applications-and-interaction-v01.png` found that the image itself is labelled `FOUNDATIONS • DNAI-018` and depicts Algorithms, not Human-Centred AI Applications and Interaction. Preserve the file unchanged for traceability, but do not treat it as a valid DNAI-112 image or embed it on the reader page. The DNAI-112 teaching text and visual brief remain approved; image and publication status are blocked pending a correct DNAI-112 visual. ARP-02 has documented the targeted v02 requirements; preserve the mismatched v01 and target `human-centred-ai-applications-and-interaction-v02.png` for the next valid candidate. The next valid DNAI-112 image must use v02 so the mismatched v01 file remains preserved.

- **Filename:** `human-centred-ai-applications-and-interaction-v02.png`
- **Path:** `assets/human-centred-ai-applications-and-interaction-v02.png`
- **Format:** PNG, landscape, exactly 16:9.

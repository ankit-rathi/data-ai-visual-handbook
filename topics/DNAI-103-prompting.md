# DNAI-103 — Prompting

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-103 — Prompting
- **Part / position:** Part 7 — Generative AI; tenth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-103`.
- **Prerequisites:** DNAI-095 Tokens and Tokenisation; DNAI-096 Language Models and Next-Token Prediction; DNAI-101 Fine-Tuning, Instruction Tuning and Alignment; DNAI-102 Context Windows and Positional Information
- **Previous and next:** DNAI-102 → DNAI-103 → DNAI-104.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / practical.
- **Why this concept needs its own page:** Readers understand what a model processes and the limits of its working context. They need to understand how a person expresses a task and provides useful context at the time of use.
- **Central idea:** Prompting is the practice of giving a model instructions and relevant context so that its response is more suited to a task.
- **Beginner-friendly explanation:** A **prompt** is the input supplied to a model for a particular interaction. It may contain an instruction, a question, background information, examples, constraints or a requested output format. **Prompting** means choosing and arranging these elements so the model has a clearer task and the information needed to attempt it.

A useful prompt often states what the model should do, supplies relevant context, explains important constraints and describes the kind of response that would be useful. Examples can demonstrate a desired pattern. For some tasks, breaking a request into smaller steps or asking the model to return a structured format can make the result easier to use. These are techniques, not a universal formula; the prompt should fit the task.

Prompting operates at use time. It changes the input the model receives, not the model's learned parameters. This distinguishes it from fine-tuning, which continues training and changes parameters. A prompt also competes for the finite context available to the model.
- **Why it matters:** A model cannot infer every unstated goal, source, constraint or audience requirement. Clear instructions and relevant context can reduce ambiguity and make the output more useful, reviewable and consistent.
- **One useful example:** A vague request such as “Summarise this report” can be made more useful by stating the audience, the decision the summary should support, which report to use, the required length and whether uncertainties or missing evidence should be called out. The added context changes the task the model is asked to perform; it does not make the answer automatically correct.
- **Limits / common confusion:** A well-written prompt does not guarantee factual accuracy, compliance or reliable reasoning. Prompts can be ambiguous, conflicting, too long or based on incorrect assumptions. Irrelevant context can distract rather than help, and information outside the context window is not available merely because the prompt asks for it. Prompting does not itself update model weights or eliminate model limitations. The broader security problem of untrusted instructions and prompt injection is treated with later security and agent-control concepts, not as a prompt-writing trick.
- **What the reader should remember:** Prompting shapes the task and context supplied to a model at use time; it does not retrain the model.

### Conceptual completeness check
- Explain what a prompt can contain: task, context, examples, constraints and output expectations.
- Recognise why relevant context and clear instructions reduce ambiguity.
- Distinguish prompting at use time from fine-tuning.
- Connect prompt length and supplied context to the finite context window.
- Avoid treating a prompt as a guarantee of correctness or control.

## 3. Boundaries and coherence
- **This page teaches:** How instructions, examples, context and constraints guide a model's response at inference time; task-specific prompt design and its limits.
- **It does not teach:** Sampling and decoding settings (DNAI-104); retrieval and RAG mechanics (DNAI-105–107); detailed prompt-injection security; agent planning and tool execution (Part 8).
- **Earlier ideas it relies on:** Tokenisation, next-token language modelling, model adaptation and context-window capacity (DNAI-095, DNAI-096, DNAI-101 and DNAI-102).
- **Later ideas it prepares for:** How a probability distribution is converted into generated tokens (DNAI-104), and how relevant external information can be retrieved and supplied to a model (DNAI-105–107).
- **Related topics and distinction:** DNAI-101 changes model parameters through additional training; prompting changes the input at use time. DNAI-102 describes the model's finite context budget; this page explains how prompts use that budget. DNAI-107 retrieves external information to include in context; a prompt alone is not a retrieval system.
- **Sequence hand-off:** With instructions and context established, the next concept explains how a model's possible next tokens are selected during generation.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A clear task instruction plus relevant context and constraints forms the input that guides a model's response.
- **Main visual or example:** Show a vague task becoming a clearer request by adding relevant context, audience, constraints and an output expectation. Then show the resulting prompt entering a model. Use one practical example, not a catalogue of prompt tricks.
- **Reading path:** Task → relevant context and constraints → prompt → model response for review.
- **Essential labels:** TASK; CONTEXT; CONSTRAINTS; OUTPUT FORMAT; PROMPT; RESPONSE.
- **Takeaway:** A useful prompt makes the task and relevant context clear.
- **Must show:** Show that prompt elements are chosen for a task and prompting happens at use time.
- **Must not imply:** A magic wording formula; guarantees of truth; a change to model weights; unlimited context; or a requirement to include every prompt component in every request.
- **Omit:** Vendor-specific prompt syntax, giant prompt templates, chain-of-thought demands, exhaustive prompt-engineering techniques and prompt-injection attack instructions.
- **Density intention:** One before-and-after request with only the elements that materially clarify the task; keep the page practical and uncluttered.

## 5. Companion reader page
Explain how task definition, context, examples, constraints and output formats can help different tasks. Include a short prompt comparison and show when adding context helps versus when it creates noise. Clarify that prompting does not fine-tune a model and that outputs still need evaluation. Link DNAI-095, DNAI-101, DNAI-102, DNAI-104 and DNAI-107.

## 6. Review and approval
- Teaching text: Author-approved (29 December 2026; author accepted Pass 06) following integrated Pass 06 and explicit author approval.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 06 review and author approval complete.
- Visual brief: Author-approved (29 December 2026; author accepted Pass 06); not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 29 December 2026.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • DNAI-103`. No image-generation authorisation is implied.

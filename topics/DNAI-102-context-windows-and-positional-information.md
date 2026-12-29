# DNAI-102 — Context Windows and Positional Information

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-102 — Context Windows and Positional Information
- **Part / position:** Part 7 — Generative AI; ninth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-102`.
- **Prerequisites:** DNAI-094 Neural Networks and Sequence Models; DNAI-095 Tokens and Tokenisation; DNAI-096 Language Models and Next-Token Prediction; DNAI-098 Transformers.
- **Previous and next:** DNAI-101 → DNAI-102 → DNAI-103.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / foundational.
- **Why this concept needs its own page:** Readers know how text is tokenised and how transformers process sequences. They now need to understand both the finite amount of sequence a model can process in one context and the way the model receives information about order and position.
- **Central idea:** A context window limits the sequence a model can use in one processing context; positional information helps the model distinguish where elements occur and in what order.
- **Beginner-friendly explanation:** A model's **context window** is the maximum sequence length it can process in one context. It is commonly measured in tokens. Depending on the model and service, the working context may include instructions, the user's message, conversation history, supplied documents or tool results, and the generated continuation. The exact accounting of input and output tokens varies by system, but all of this information competes for a finite context budget.

A sequence model also needs information about **position**. The same words in a different order can mean something different. Attention combines information across positions, but the model still needs a way to represent where elements occur or how they relate in sequence. Transformer models use positional information through different techniques; the exact design varies.
- **Why it matters:** A model cannot directly use information that is outside its current context. Long inputs may need to be shortened, summarised or retrieved in parts. Positional information helps a model process order rather than treating a sequence as an unordered collection.
- **Example:** A long report may contain more tokens than a model can handle in one request. An application may select relevant sections or summarise parts before sending them. Within the text that is supplied, positional information helps the model distinguish the order of sentences and references.
- **Limits / common confusion:** A larger context window does not guarantee that the model will use every detail correctly. Content outside the current context is not automatically remembered. Application memory, retrieval and saved conversation state are separate mechanisms, treated later in DNAI-117. A context window is not the same as a person's memory or a model's training data.
- **What the reader should remember:** The context window sets a finite sequence limit; positional information tells the model where sequence elements belong.

### Conceptual completeness check
- Explain the context window as a finite token-sequence capacity.
- Recognise that instructions, conversation and supplied material may share the context budget.
- Explain why position and order matter.
- Distinguish context capacity from persistent memory.
- Avoid implying a larger context guarantees complete attention or correct use.

## 3. Boundaries and coherence
- **This page teaches:** Context-window limits and the need to represent sequence position/order.
- **It does not teach:** Prompting strategies, retrieval systems, context compression algorithms, long-term memory architecture or model-specific token limits.
- **Earlier ideas:** DNAI-095 explains token units; DNAI-096 explains context-conditioned prediction; DNAI-097–98 explain attention and transformers.
- **Later ideas:** DNAI-103 explains prompting and how people structure instructions; DNAI-105–107 explain retrieval and RAG; DNAI-117 explains application state, context and memory.
- **Related topics and distinction:** DNAI-095 explains what is counted; this page explains the finite sequence budget. DNAI-097 explains how positions exchange information; this page explains why order/position must be represented. DNAI-117 concerns information an application retains or retrieves across interactions, not the model's context window.
- **Sequence hand-off:** With the model's sequence capacity and positional information clear, the next concept turns to how people provide instructions and context to guide a model at use time.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A finite token sequence enters a model context; position markers preserve order; material beyond the current capacity cannot be directly processed in that context.
- **Main visual:** A long token sequence with a visible context-window boundary, a portion inside the window and remaining material outside. Add simple position markers along the in-window sequence. Show that an application might select or summarise content, but do not turn this into a retrieval or memory architecture page.
- **Reading path:** Text → tokens → finite context window → ordered positions → model processing.
- **Essential labels:** TOKENS; CONTEXT WINDOW; POSITION; ORDER; OUTSIDE CURRENT CONTEXT.
- **Takeaway:** A model works with a limited sequence at a time, and position helps it use order.
- **Must show:** The context is finite; sequence order is represented.
- **Must not imply:** The model automatically remembers content outside the window; a larger window guarantees correct attention; positional information is the same as persistent memory.
- **Omit:** Provider-specific token limits, context-window leaderboards, memory databases and retrieval architecture.
- **Density intention:** One bounded sequence with clearly visible ordering; avoid a technical positional-encoding comparison chart.

## 5. Companion reader page
Explain token budgeting with a simple example, why long conversations may need selection or summarisation, how positional information helps models distinguish order and why context windows differ from persistent application memory. Link DNAI-095, DNAI-097, DNAI-098, DNAI-103, DNAI-107 and DNAI-117.

## 6. Review and approval
- Teaching text: Author-approved following integrated Pass 11 review — 28 December 2026.
- Architecture and boundary review: Reviewed — integrated Pass 11 review complete; canonical architecture retained.
- Visual brief: Author-approved for editorial direction; image-generation release remains separately gated.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved following the integrated Pass 11 review. No image has been generated and no image-generation authorisation is implied.

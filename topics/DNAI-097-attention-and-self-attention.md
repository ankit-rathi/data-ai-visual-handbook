# DNAI-097 — Attention and Self-Attention

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-097 — Attention and Self-Attention
- **Part / position:** Part 7 — Generative AI; fourth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-097`.
- **Prerequisites:** DNAI-094 Neural Networks and Sequence Models; DNAI-095 Tokens and Tokenisation; DNAI-096 Language Models and Next-Token Prediction.
- **Previous and next:** DNAI-096 → DNAI-097 → DNAI-098.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / relational.
- **Why this concept needs its own page:** Readers know that a language model uses a sequence as context. They now need to understand one important mechanism for combining information from different positions in that sequence.
- **Central idea:** Attention lets a model weigh information from different positions when building a representation; self-attention does this by relating positions within the same sequence.
- **Beginner-friendly explanation:** In a sequence, not every other element is equally useful for interpreting a particular element. An **attention mechanism** lets a model calculate how strongly information from different positions should contribute to a current representation. The model creates a set of scores based on learned relationships, turns them into weights and combines information accordingly.

In **self-attention**, the positions being related belong to the same sequence. For example, in “The dog chased the ball across the yard. It rolled under the bench”, a model may need to connect “It” with “the ball” to build a useful representation. Each position can combine information from other positions that its attention pattern permits, based on learned relationships. In a left-to-right language model, a position cannot use future tokens when predicting the next one.
- **Why it matters:** Attention helps models connect information that may be separated in a sequence, rather than relying only on a simple left-to-right transfer from one element to the next. It is a central building block of transformer architectures.
- **Example:** In “Aisha borrowed the novel from the library. She returned it the next day”, interpreting “it” depends on connecting it to “the novel”. Self-attention lets a representation at one position incorporate information from other positions that may help interpret the sequence.
- **Limits / common confusion:** Attention weights are internal computational signals, not reliable explanations of a model's reasoning. High attention to a word does not prove that the word caused an output or fully determined it. Attention also does not guarantee correct reasoning or remove context limits.
- **What the reader should remember:** Self-attention lets each position in a sequence combine information from other positions in that same sequence.

### Conceptual completeness check
- Explain why a model may need information from different sequence positions.
- Distinguish attention as a broader mechanism from self-attention within one sequence.
- Understand that information is combined using learned, context-dependent weights.
- Connect self-attention to transformers.
- Avoid interpreting attention weights as human-readable reasoning.

## 3. Boundaries and coherence
- **This page teaches:** The intuitive purpose and operation of attention and self-attention.
- **It does not teach:** Full query-key-value mathematics, multi-head attention details, transformer architecture as a whole, positional encoding methods or model-explanation techniques.
- **Earlier ideas:** DNAI-094 establishes sequence models; DNAI-095 establishes token sequences; DNAI-096 explains autoregressive language modelling.
- **Later ideas:** DNAI-098 assembles attention into transformer architecture; DNAI-102 explains context windows and positional information.
- **Related topics and distinction:** DNAI-096 explains what an autoregressive language model predicts; this page explains one mechanism used to build context-aware representations. DNAI-098 explains how self-attention is integrated with other components in a transformer. Attention weights are not a substitute for DNAI-127's explainability concepts.
- **Sequence hand-off:** The next concept brings self-attention together with other neural-network components into the transformer architecture.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A selected token position gathers weighted information from permitted positions in the same sequence to build a context-aware representation.
- **Main visual:** A short sentence represented as token positions, with one target position connected to several other positions by lines of different visual emphasis. Show that the target representation combines information from permitted positions; for a left-to-right language model, do not draw connections from future tokens. Keep weights qualitative, not pseudo-precise.
- **Reading path:** Token sequence → focus on one position → connect to relevant positions → weighted information combined → updated representation.
- **Essential labels:** SEQUENCE; POSITION; SELF-ATTENTION; WEIGHTED INFORMATION; CONTEXT-AWARE REPRESENTATION.
- **Takeaway:** Self-attention lets sequence positions use information from one another.
- **Must show:** Relationships are computed within the same sequence and depend on context; the model's attention pattern determines which positions are accessible.
- **Must not imply:** Attention is conscious focus; all positions can always attend to every other position; the strongest weight is a complete explanation; attention guarantees truth or causal understanding.
- **Omit:** Q/K/V equations, multi-head diagrams, transformer stacks and heatmap dashboards.
- **Density intention:** One short sequence and a few clear connections; avoid a dense all-to-all web.

## 5. Companion reader page
Explain queries, keys and values with a simple analogy if useful, how compatibility scores become weights, and why multiple positions can contribute to a representation. Qualify what attention weights can and cannot tell us. Link DNAI-094, DNAI-096, DNAI-098 and DNAI-127.

## 6. Review and approval
- Teaching text: Author-approved following integrated Pass 11 review — 28 December 2026.
- Architecture and boundary review: Reviewed — integrated Pass 11 review complete; canonical architecture retained.
- Visual brief: Author-approved for editorial direction; image-generation release remains separately gated.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved following the integrated Pass 11 review. No image has been generated and no image-generation authorisation is implied.

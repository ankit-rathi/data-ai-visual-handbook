# DNAI-096 — Language Models and Next-Token Prediction

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-096 — Language Models and Next-Token Prediction
- **Part / position:** Part 7 — Generative AI; third concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-096`.
- **Prerequisites:** DNAI-094 Neural Networks and Sequence Models; DNAI-095 Tokens and Tokenisation.
- **Previous and next:** DNAI-095 → DNAI-096 → DNAI-097.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / process.
- **Why this concept needs its own page:** Readers now know that text becomes a token sequence. They need the central mental model of a language model: using preceding context to estimate which token could come next.
- **Central idea:** An autoregressive language model estimates a probability distribution over possible next tokens given the tokens that came before them.
- **Beginner-friendly explanation:** A **language model** learns patterns in language and uses them to estimate which token is likely to follow a given sequence. In an **autoregressive** language model, the model receives the tokens already present in the sequence and produces scores or probabilities for possible next tokens. A generation process selects one token from that distribution, adds it to the sequence and repeats the prediction step using the expanded context.

For example, after “Please close the…”, several next tokens may be plausible depending on the context: “door”, “window” or another continuation. The model does not simply retrieve one fixed answer. It estimates possibilities based on patterns learned during training and the context provided.
- **Why it matters:** Repeating next-token prediction allows a language model to generate sentences, explanations, summaries, code and other text sequences. More complex behaviours can emerge from this simple repeated operation, but the result still depends on the model, context and generation procedure.
- **Example:** Given the prompt “The capital of France is”, an autoregressive model may assign high probability to “Paris” as the next token. After that token is added, it estimates the next token again. The process continues until a stopping condition is reached.
- **Limits / common confusion:** Predicting a likely next token does not guarantee that the resulting statement is true, relevant or well-reasoned. A fluent continuation can contain mistakes. Not every language model is trained or used with the same objective; this page focuses on autoregressive next-token prediction because it is central to many generative language models. The selection method used to turn probabilities into tokens is treated later in DNAI-104.
- **What the reader should remember:** An autoregressive language model repeatedly estimates and selects a next token using the context built so far.

### Conceptual completeness check
- Explain what a language model estimates.
- Connect tokenisation to the model's sequence input.
- Explain the repeated predict–select–append process.
- Distinguish probability estimates from guaranteed truth.
- Avoid confusing model prediction with the later choice of decoding method.

## 3. Boundaries and coherence
- **This page teaches:** Language-model behaviour and autoregressive next-token prediction.
- **It does not teach:** Transformer internals, attention, pre-training objectives in depth, prompting, decoding strategies, inference costs or factual verification.
- **Earlier ideas:** DNAI-094 introduces neural networks and sequences; DNAI-095 explains tokens.
- **Later ideas:** DNAI-097 introduces attention; DNAI-098 explains transformers; DNAI-100 covers pre-training; DNAI-103 covers prompting; DNAI-104 covers sampling and decoding.
- **Related topics and distinction:** DNAI-095 defines the units processed; this page explains how an autoregressive model predicts among them. DNAI-104 explains how a probability distribution is converted into a selected token. DNAI-100 explains one major way language models are pre-trained; this page is about the model's prediction behaviour, not the full training process.
- **Sequence hand-off:** The next concept explains attention, a mechanism that lets a model combine information from different positions in a sequence when building its representations.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Existing tokens provide context; the language model estimates possible next tokens; one token is selected and appended; the loop repeats.
- **Main visual:** A short token sequence with a next-token probability fan-out, one illustrative selected token and a second prediction step after the sequence grows. Use only a few candidate tokens; do not show numerical probabilities unless they are clearly illustrative.
- **Reading path:** Existing context → next-token possibilities → selected token → expanded context → next prediction.
- **Essential labels:** CONTEXT; LANGUAGE MODEL; POSSIBLE NEXT TOKENS; SELECT; APPEND; REPEAT.
- **Takeaway:** Text generation builds one token at a time from the context so far.
- **Must show:** The model estimates possibilities rather than retrieving a guaranteed answer; the sequence grows after each selected token.
- **Must not imply:** The highest-probability token is always selected; prediction guarantees truth; the model plans the full answer before generating.
- **Omit:** Attention diagrams, transformer blocks, training datasets, prompt-engineering tips and decoding algorithms.
- **Density intention:** One visible two-step generation loop with a small candidate set.

## 5. Companion reader page
Explain probability over candidate tokens, autoregressive conditioning, why the context changes after each generated token and how generation differs from a fixed lookup. Briefly distinguish prediction from sampling/decoding, which is developed in DNAI-104. Link DNAI-095, DNAI-097, DNAI-100 and DNAI-104.

## 6. Review and approval
- Teaching text: Author-approved following integrated Pass 11 review — 28 December 2026.
- Architecture and boundary review: Reviewed — integrated Pass 11 review complete; canonical architecture retained.
- Visual brief: Author-approved for editorial direction; image-generation release remains separately gated.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved following the integrated Pass 11 review. No image has been generated and no image-generation authorisation is implied.

# DNAI-104 — Sampling, Temperature and Decoding

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-104 — Sampling, Temperature and Decoding
- **Part / position:** Part 7 — Generative AI; eleventh concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-104`.
- **Prerequisites:** DNAI-095 Tokens and Tokenisation; DNAI-096 Language Models and Next-Token Prediction; DNAI-103 Prompting
- **Previous and next:** DNAI-103 → DNAI-104 → DNAI-105.

## 2. Teaching responsibility
- **Teaching shape:** Process / comparative.
- **Why this concept needs its own page:** Readers know that an autoregressive model estimates possible next tokens and that a prompt provides context. They now need to understand how a generation method turns the model's distribution into an actual sequence.
- **Central idea:** Decoding is the process of selecting tokens from a model's next-token scores or probabilities; sampling and temperature influence those selections.
- **Beginner-friendly explanation:** A language model can assign scores or probabilities to several possible next tokens. A **decoding method** determines how one of those possibilities is selected and how generation continues. The method is separate from the model's learned prediction distribution.

A simple method is **greedy decoding**, which chooses the highest-scoring token at each step. **Sampling** instead draws a token from a probability distribution, allowing different plausible continuations. **Temperature** adjusts the shape of that distribution before sampling: lower values make it more concentrated around higher-scoring choices, while higher values make lower-scoring alternatives relatively more likely. Other controls, such as **top-k** and **top-p** sampling, limit the candidate set before a token is drawn.

After a token is selected, it is appended to the sequence and the model predicts again using the expanded context. This repeats until a stopping rule is reached, such as an end marker or a length limit. The available controls and their exact implementations vary across systems.
- **Why it matters:** Decoding affects how predictable, varied or diverse generated text may be. Understanding it helps readers distinguish what the model estimates from how an application chooses an output.
- **One useful example:** Given the beginning “The garden was quiet except for…”, a model may assign higher scores to “birds”, “wind” or “rain”. Greedy decoding repeatedly takes the highest-scoring choice, while sampling may select another plausible option. A lower or higher temperature changes the distribution used for sampling; it does not teach the model new language.
- **Limits / common confusion:** Higher temperature does not automatically mean more creativity or better answers, and lower temperature does not guarantee factuality. Sampling can produce different outputs from the same prompt. Greedy decoding can be repetitive or brittle. A temperature of zero is often implemented as deterministic or near-greedy selection, but exact behaviour is implementation-dependent. Top-k and top-p are selection constraints, not measures of model confidence or truth.
- **What the reader should remember:** The model estimates possible next tokens; decoding determines how a token is selected.

### Conceptual completeness check
- Distinguish a model's next-token distribution from the decoding method.
- Explain greedy selection versus sampling.
- Explain temperature as changing the concentration of the sampling distribution.
- Recognise top-k and top-p as ways to restrict candidates.
- Understand that generated sequences repeat the select-and-predict cycle and that settings do not guarantee quality.

## 3. Boundaries and coherence
- **This page teaches:** The purpose of decoding and the intuitive effects of greedy selection, sampling, temperature, top-k and top-p.
- **It does not teach:** How language models are trained; the full mathematical derivation of logits or softmax; prompt design; evaluation methodology; application-specific inference optimisation.
- **Earlier ideas it relies on:** DNAI-096 defines the next-token distribution; DNAI-103 explains how the task and context are supplied.
- **Later ideas it prepares for:** Retrieval systems that provide additional information (DNAI-105–107), and evaluation of generated results (DNAI-109).
- **Related topics and distinction:** DNAI-096 explains what the model predicts; DNAI-104 explains how an output token is chosen. DNAI-103 shapes the prompt context; it does not prescribe the decoding method. DNAI-110 considers inference cost and runtime behaviour, not the selection logic alone.
- **Sequence hand-off:** Generation settings explain how tokens are selected. The next concepts turn from generating from learned patterns to finding relevant information in external collections.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A next-token distribution offers several candidates; a decoding rule and optional sampling controls determine which token is selected.
- **Main visual or example:** Show one illustrative next-token distribution with a few candidate choices. Compare a concentrated low-temperature distribution with a flatter higher-temperature sampling distribution, then show one selected token being appended. Label values as illustrative if shown.
- **Reading path:** Model scores → optional distribution adjustment or candidate restriction → token selection → append and repeat.
- **Essential labels:** NEXT-TOKEN SCORES; TEMPERATURE; CANDIDATES; SELECT; APPEND; REPEAT.
- **Takeaway:** Decoding chooses how the model turns token possibilities into an output sequence.
- **Must show:** Keep the model's estimates distinct from the selection method; show temperature affecting distribution shape rather than changing learned parameters.
- **Must not imply:** Higher temperature equals better creativity; lower temperature equals truth; sampling always chooses the highest score; or temperature retrains the model.
- **Omit:** Logit equations, provider defaults, sampling API parameters, beam-search mathematics and numerical claims about creativity.
- **Density intention:** One small distribution and one token-selection step; avoid a chart-heavy control panel.

## 5. Companion reader page
Explain greedy decoding and sampling with a small example, then describe temperature and top-k/top-p qualitatively. Note that these controls affect variability and candidate selection, not the model's knowledge or reliability. Link DNAI-096, DNAI-103, DNAI-109 and DNAI-110.

## 6. Review and approval
- Teaching text: Author-approved (29 December 2026; author accepted Pass 06) following integrated Pass 06 and explicit author approval.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 06 review and author approval complete.
- Visual brief: Author-approved (29 December 2026; author accepted Pass 06); not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 29 December 2026.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • DNAI-104`. No image-generation authorisation is implied.

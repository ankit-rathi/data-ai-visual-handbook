# Pass 11 — Part 7A Integrated Review and Approval

**Date:** 28 December 2026  
**Scope:** FND-94–102 — Neural Networks and Sequence Models through Context Windows and Positional Information.  
**Decision:** Author-approved after integrated review.  
**Architecture:** Canonical order and IDs preserved; no split, merge, reorder or new concept recommended.

## Overall finding

Pass 11 aligns with the book's first-principles, beginner-friendly and vendor-independent vision. It establishes the foundations needed to understand generative AI without turning the Part into a catalogue of architectures, products or current terminology.

The progression is coherent: neural networks and sequences → tokens → next-token prediction → attention → transformer architecture → model categories → pre-training → adaptation/alignment → context windows and positional information.

The Part 6 → Part 7 hand-off is sound. After learning how predictive models are framed, trained, evaluated and operated, readers examine neural networks and sequence-based generative systems. FND-94 does not repeat the general training loop from FND-83.

## Integrated boundary review

- **Neural networks versus sequence models:** related but not synonymous; not every neural network is a sequence model.
- **Tokens versus embeddings:** FND-95 owns tokenizer units and token IDs; FND-91 owns learned vector representations.
- **Prediction versus decoding:** FND-96 explains the next-token distribution; FND-104 explains selection from it.
- **Attention versus architecture:** FND-97 explains the mechanism; FND-98 explains the wider transformer architecture.
- **Architecture versus model category:** transformer is an architecture; foundation, language and multimodal labels describe different, potentially overlapping characteristics.
- **Prediction objective versus training stage:** FND-96 explains autoregressive behaviour; FND-100 explains pre-training and its possible objectives.
- **Pre-training versus adaptation:** FND-100 builds broad starting capabilities; FND-101 covers fine-tuning, instruction tuning and the wider alignment goal.
- **Training-time adaptation versus use-time prompting:** FND-101 changes model parameters; FND-103 covers instructions supplied at inference time.
- **Context versus memory:** FND-102 explains bounded model input; FND-117 owns persistent application or agent state.
- **Attention versus explainability:** attention weights are not a complete explanation of model reasoning; FND-127 retains that broader responsibility.

## Targeted clarifications made

1. **FND-97 — Attention access pattern.** The explanation and visual brief now specify that positions use information from positions permitted by the model's attention pattern. A left-to-right language model cannot use future tokens when predicting the next one. Diagrams must not imply unrestricted all-to-all access.
2. **FND-98 — Position-wise information use.** The explanation now describes each position as using information from other positions according to the attention pattern, avoiding an unnecessarily symmetric “exchange” metaphor.
3. **FND-99 — Meaning of “large”.** The LLM definition clarifies that “large” is a broad term with no single universal numerical threshold. Model scale is not presented as a quality guarantee.

These are accuracy improvements at the narrowest correct level. No additional topic or mandatory visual element was introduced.

## Vision and quality-gate assessment

| Principle | Finding |
|---|---|
| First principles before jargon | Pass — networks, sequences, token representation and prediction precede model categories and training terminology. |
| Simplicity with sufficient depth | Pass — necessary distinctions and limitations remain without forcing equations or implementation detail into the notes. |
| One concept, one clear home | Pass — mechanisms, architecture, model categories, training stages and context retain distinct responsibilities. |
| Examples earn their place | Pass — examples serve their concepts and are not forced into one running story. |
| Limits and uncertainty | Pass — token/model dependence, non-guaranteed truth, attention limits, overlapping terminology and context limits are explicit. |
| Visual/text balance | Pass — visual briefs focus on one central mental model; companion pages carry deeper explanation and qualifications. |
| Vendor independence | Pass — no product names, leaderboards or changing vendor details are required. |
| Connected learning sequence | Pass — prerequisites and previous/next links follow the canonical architecture. |
| Production status honesty | Pass — editorial approval is distinct from image approval and the book-wide visual production gate. |

## Approval decision

The author directed that Pass 11 be reviewed and completed against the book's vision and principles. The integrated review finds the work suitable for approval after the clarifications above.

- FND-94–102 teaching texts: **Author-approved — 28 December 2026**.
- FND-94–102 visual briefs: **Author-approved for editorial direction — 28 December 2026**.
- Part 7 overview and recap: drafted after Pass 12; reviewed separately.
- Images and reader pages: none created in Pass 11.
- Book-wide visual production: remains separately gated.

## Handoff to Pass 12

FND-102 explains the model's finite working context and positional information. FND-103 can now introduce how a person structures instructions and context at use time. The remaining sequence proceeds through decoding, retrieval and RAG, model limitations, evaluation, inference economics and production operations.

**Decision:** Pass 11 is complete and author-approved. Proceed to Pass 12 — FND-103–111, preserving FND-111's pre-existing approval.

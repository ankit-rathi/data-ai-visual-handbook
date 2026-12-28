# Pass 11 — Part 7A: Generative AI Foundations

**Date:** 28 December 2026  
**Status:** Complete — FND-94–102 teaching texts and visual briefs author-approved after integrated review.  
**Scope:** FND-94–102.  
**Architecture:** Canonical order and IDs preserved.  
**Series label:** Author-confirmed as `GENERATIVE AI • FND-XX`.  
**Integrated review:** [Pass 11 Integrated Review and Approval](PASS_11_INTEGRATED_REVIEW_AND_APPROVAL_01.md).

## Deliverables

| Topic | Primary teaching responsibility | Status |
|---|---|---|
| [FND-94 — Neural Networks and Sequence Models](../topics/FND-94-neural-networks-and-sequence-models.md) | Layered computation and why order matters in sequence models. | Author-approved |
| [FND-95 — Tokens and Tokenisation](../topics/FND-95-tokens-and-tokenisation.md) | Model-specific text units and numerical token identifiers. | Author-approved |
| [FND-96 — Language Models and Next-Token Prediction](../topics/FND-96-language-models-and-next-token-prediction.md) | Autoregressive probability estimates and repeated generation. | Author-approved |
| [FND-97 — Attention and Self-Attention](../topics/FND-97-attention-and-self-attention.md) | Combining information from permitted sequence positions. | Author-approved |
| [FND-98 — Transformers](../topics/FND-98-transformers.md) | Self-attention, feed-forward transformations and supporting architecture. | Author-approved |
| [FND-99 — Foundation Models, Large Language Models and Multimodal Models](../topics/FND-99-foundation-models-large-language-models-and-multimodal-models.md) | Overlapping model categories by role, language focus and modality. | Author-approved |
| [FND-100 — Pre-Training](../topics/FND-100-pre-training.md) | Broad initial training and chosen learning objectives. | Author-approved |
| [FND-101 — Fine-Tuning, Instruction Tuning and Alignment](../topics/FND-101-fine-tuning-instruction-tuning-and-alignment.md) | Targeted adaptation, instruction tuning and broader alignment goals. | Author-approved |
| [FND-102 — Context Windows and Positional Information](../topics/FND-102-context-windows-and-positional-information.md) | Finite sequence capacity and representation of position/order. | Author-approved |

## Learning progression

- **FND-93 → FND-94:** Predictive models have been framed, trained, evaluated and operated; Part 7 begins with neural networks and sequence models.
- **FND-94 → FND-95:** Ordered inputs lead to how text is represented as model-specific tokens.
- **FND-95 → FND-96:** Token sequences become the context for autoregressive next-token prediction.
- **FND-96 → FND-97:** The prediction task is established; attention explains how permitted sequence positions contribute to representations.
- **FND-97 → FND-98:** An attention mechanism is assembled with feed-forward and supporting components into transformer architecture.
- **FND-98 → FND-99:** Architecture leads to a map of model categories that can overlap.
- **FND-99 → FND-100:** Broad model categories lead to how initial capabilities are learned.
- **FND-100 → FND-101:** Broad pre-training is followed by targeted adaptation and the broader goal of alignment.
- **FND-101 → FND-102:** Model adaptation leads to the finite context and positional information available during an interaction.
- **FND-102 → FND-103:** Context capacity and sequence position prepare the reader to understand how instructions and context are supplied at use time.

## Integrated review and corrections

Three clarifications were applied before approval:
1. FND-97 specifies permitted attention positions and prevents a left-to-right model diagram from using future tokens.
2. FND-98 replaces the potentially symmetric “positions exchange information” phrasing with position-wise use of information according to the attention pattern.
3. FND-99 clarifies that “large” in LLM is not a universal numerical threshold.

The integrated review confirmed the distinctions between neural networks and sequence models; token IDs and embeddings; prediction and decoding; attention and transformer architecture; architecture and model categories; pre-training and adaptation; fine-tuning and prompting; and context windows and persistent memory. No split, merge, reordering or new concept was justified.

See [the integrated review record](PASS_11_INTEGRATED_REVIEW_AND_APPROVAL_01.md) for the full decision and quality-gate findings.

## Production status

- Teaching texts: **Author-approved**.
- Visual briefs: **Author-approved for editorial direction**.
- Images: Not generated.
- Published reader pages: Not created.
- Image-generation authorisation: Not granted by this pass.
- Book-wide visual production: Remains separately gated.

## Handoff

Pass 11 is complete. Proceed to Pass 12 — FND-103–111. Preserve the already approved FND-111 teaching text and visual brief; integrate it at its canonical place without treating it as a new draft.

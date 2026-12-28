# Pass 11 — Part 7A: Generative AI Foundations

**Date:** 28 December 2026  
**Status:** Editorial drafts prepared; author review pending.  
**Scope:** FND-94–102.  
**Architecture:** Canonical order and IDs preserved.  
**Series label:** Author-confirmed as `GENERATIVE AI • FND-XX`.

## 1. Deliverables

| Topic | Primary teaching responsibility |
|---|---|
| [FND-94 — Neural Networks and Sequence Models](../topics/FND-94-neural-networks-and-sequence-models.md) | Establish the layered-computation mental model for neural networks and explain why order matters in sequence models. |
| [FND-95 — Tokens and Tokenisation](../topics/FND-95-tokens-and-tokenisation.md) | Explain how text is split into model-specific tokens and mapped to numerical identifiers. |
| [FND-96 — Language Models and Next-Token Prediction](../topics/FND-96-language-models-and-next-token-prediction.md) | Explain autoregressive language modelling as repeated next-token probability estimation and selection. |
| [FND-97 — Attention and Self-Attention](../topics/FND-97-attention-and-self-attention.md) | Explain how sequence positions combine information from other positions, including within the same sequence. |
| [FND-98 — Transformers](../topics/FND-98-transformers.md) | Show how self-attention, feed-forward transformations and supporting components form a reusable neural-network architecture. |
| [FND-99 — Foundation Models, Large Language Models and Multimodal Models](../topics/FND-99-foundation-models-large-language-models-and-multimodal-models.md) | Distinguish overlapping model categories by training role, language focus and modalities. |
| [FND-100 — Pre-Training](../topics/FND-100-pre-training.md) | Explain broad initial training and self-supervised objectives as a way to build a base model. |
| [FND-101 — Fine-Tuning, Instruction Tuning and Alignment](../topics/FND-101-fine-tuning-instruction-tuning-and-alignment.md) | Distinguish targeted adaptation, instruction-following training and the broader alignment goal. |
| [FND-102 — Context Windows and Positional Information](../topics/FND-102-context-windows-and-positional-information.md) | Explain finite sequence capacity and how models represent position and order. |

No Part 7 overview/recap, concept images or published concept reader pages were created in this pass. Part 7 reader synthesis is scheduled for Pass 12 after FND-103–111 complete the Part.

## 2. Learning progression

- **FND-93 → FND-94:** Predictive models have been framed, trained, evaluated and operated. Part 7 begins by opening up neural networks and sequence models.
- **FND-94 → FND-95:** Once ordered model inputs are understood, readers learn how written text is divided into model-specific tokens.
- **FND-95 → FND-96:** Token sequences become the context from which an autoregressive language model estimates possible next tokens.
- **FND-96 → FND-97:** The prediction task is established; attention explains how information from different sequence positions can be combined.
- **FND-97 → FND-98:** Self-attention is introduced as a mechanism; transformers assemble it with feed-forward and supporting components into an architecture.
- **FND-98 → FND-99:** The architecture leads to a map of foundation, language-focused and multimodal model categories.
- **FND-99 → FND-100:** Once broad model categories are clear, pre-training explains how their initial capabilities are learned.
- **FND-100 → FND-101:** Pre-training builds a broad starting point; fine-tuning and instruction tuning adapt the model, while alignment is the wider behavioural goal.
- **FND-101 → FND-102:** After adaptation, readers examine the finite context and positional information available during an individual interaction.
- **FND-102 → FND-103:** Context capacity and sequence position provide the foundation for understanding how people structure instructions and context when prompting a model.

## 3. Boundaries protected

- **FND-94 versus Part 6:** FND-76 located deep learning within ML; FND-94 explains neural networks and sequence models at a foundational level. It does not repeat the general model-training loop from FND-83.
- **FND-95 versus FND-09/FND-91:** General encoding belongs to FND-09; learned embeddings belong to FND-91; this page is about the tokenizer's text units and vocabulary IDs.
- **FND-96 versus FND-104:** FND-96 explains the model's next-token probability distribution; FND-104 explains how a decoding method selects tokens from it.
- **FND-97 versus FND-98:** FND-97 teaches attention as a mechanism; FND-98 explains the broader transformer architecture that uses it.
- **FND-97 versus FND-127:** Attention weights are internal computational signals, not a complete explanation of model reasoning. Interpretability and explainability remain later topics.
- **FND-98 versus FND-102:** FND-98 notes that order must be represented; FND-102 owns context windows and positional information.
- **FND-99 versus FND-98:** Transformer is an architecture; foundation, LLM and multimodal labels describe different model roles/capabilities and can overlap.
- **FND-100 versus FND-83:** FND-83 teaches the general iterative training loop; FND-100 applies training to broad pre-training objectives without repeating optimiser mechanics.
- **FND-100 versus FND-101:** Pre-training builds broad starting capabilities; fine-tuning/instruction tuning adapt an existing model. Alignment is a broader goal, not a synonym for one technique.
- **FND-101 versus FND-103:** Training-time adaptation changes model parameters; prompting supplies instructions at use time and does not itself fine-tune the model.
- **FND-102 versus FND-117:** Context window is a model's bounded working sequence; application memory/state is treated in Part 8.
- **Part 7 versus Part 8/9:** These topics introduce model foundations without turning into agent architecture, application interaction, safety, privacy or governance lessons.

## 4. Vision and quality review

The nine drafts are aligned with the governing principles:
- First-principles ideas precede specialised terminology and product categories.
- Each topic has one primary teaching responsibility, explicit prerequisites and boundaries.
- Examples are chosen for the concept and do not force a single recurring story.
- Important limits are retained: tokens are not words; next-token prediction does not guarantee truth; attention weights are not explanations; transformers are not synonymous with LLMs; model labels overlap; pre-training does not guarantee reliability; alignment is not a guarantee; context capacity is not persistent memory.
- Visual briefs define a central mental model and a concept-led composition, without fixed panel counts or word quotas.
- Companion-page briefs reserve further explanation and qualifications without asking the visual note to carry every detail.
- The Part 6 → Part 7 hand-off is natural, and the Part 7 → Part 8 transition remains for the following pass.

## 5. Editorial issues checked and decisions

- The FND-97 coreference example was revised to use a clearer antecedent, avoiding an example whose reference could itself be ambiguous.
- FND-99 explicitly presents foundation, language and multimodal categories as overlapping dimensions rather than a rigid nested hierarchy.
- FND-101 distinguishes instruction tuning as a form of fine-tuning from alignment as a broader goal.
- FND-102 separates context-window capacity from persistent application memory and notes that exact input/output token accounting varies by system.
- No changes to canonical topic order or IDs are proposed.

## 6. Review and approval status

- FND-94–102 teaching text: Draft; author review pending.
- FND-94–102 visual briefs: Draft; author review pending.
- Part 7 overview and recap: Not yet drafted; planned for Pass 12 after FND-103–111.
- Images: Not generated.
- Published reader pages: Not created.
- Part 7 as a whole: Not yet editorially closed.

## 7. Next step

Review FND-94–102 as one connected sequence, especially the distinctions between neural-network layers and sequence processing, tokenisation and embeddings, next-token prediction and decoding, attention and transformer architecture, foundation-model categories, pre-training and adaptation, and context windows versus application memory. After the author checkpoint, proceed to Pass 12 — Part 7B (FND-103–111), then complete the Part 7 overview and recap.

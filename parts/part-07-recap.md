---
part_id: 7
part_title: "Generative AI"
page_type: part-recap
page_status: editorial-draft
concept_range: DNAI-094–DNAI-111
---

# Part 7 Recap — From Model to Generative System

Generative AI is not one isolated trick. It is a connected set of ideas about how models represent sequences, learn patterns, produce outputs, use information and operate in practice.

## Reconstruct the mental model

A neural network transforms information through layers of adjustable computation. For language generation, text is converted into model-specific tokens and identifiers. An autoregressive language model estimates possible next tokens from the context so far; a decoding method selects a token, adds it to the sequence and repeats. Attention lets positions use information from other permitted positions, while a transformer combines attention with feed-forward transformations and supporting components.

These mechanisms sit within a broader model lifecycle. Foundation models, language models and multimodal models describe overlapping characteristics rather than one strict family tree. Pre-training builds broad starting capabilities; fine-tuning adapts a model to more targeted tasks; instruction tuning is one form of fine-tuning. Alignment is the wider and imperfect effort to shape behaviour toward intended preferences and constraints.

At use time, the model receives a finite context. Prompting structures the task and relevant information within that context. Decoding controls how possible next tokens become an output. Retrieval can find relevant external information; vector search is one way to search learned representations; RAG supplies retrieved passages to a model as context without normally changing its parameters.

## Distinctions worth keeping clear

| Do not confuse | Remember |
|---|---|
| Token IDs and embeddings | Token IDs identify tokenizer units; embeddings are learned vector representations. |
| Next-token prediction and decoding | The model estimates possibilities; the decoding method selects among them. |
| Attention and transformer architecture | Attention is a mechanism; a transformer combines it with other components. |
| Architecture and model category | A transformer describes how a model is built; foundation, language and multimodal describe different model characteristics. |
| Pre-training and fine-tuning | Pre-training builds broad starting capabilities; fine-tuning adapts an existing model. |
| Fine-tuning and prompting | Fine-tuning changes model parameters; prompting changes the input at use time. |
| Context window and application memory | The context window is the model's finite working sequence; application memory may retain or retrieve information across interactions. |
| Semantic search and vector search | Semantic search is a retrieval goal; vector search is one method that can support it. |
| Retrieval and RAG | Retrieval finds material; RAG combines retrieved material with generation. |
| Evaluation and monitoring | Evaluation tests performance against criteria; monitoring observes a running system over time. |

## Reliability requires evidence and operation

A fluent response may still be false, unsupported or unsuitable. Hallucinations are one visible form of a wider set of limitations. Retrieval and prompting can improve the information available to a model, but they do not guarantee that the answer is supported. Evaluation therefore needs representative tasks, explicit criteria and appropriate human or automated checks.

Inference uses a trained model for real requests and consumes time and computing resources. Latency, throughput and cost depend on the model, request size and serving conditions. Deployment and operations extend beyond a single inference call: a production system must be released deliberately, observed for both service health and output quality, and changed safely over time.

## What you should now be able to do

You should be able to trace a generative response from its input context through token prediction and decoding; distinguish model architecture, training and use-time prompting; explain how retrieval and RAG add external information; and identify why outputs require task-specific evaluation and ongoing operational care.

Do not overclaim: model scale is not a quality guarantee, a larger context does not ensure that every detail is used, vector similarity is not proof, retrieval does not eliminate hallucinations, and healthy infrastructure does not guarantee useful output quality.

## The hand-off to Part 8

Part 7 has explained generative models and the systems that serve them. Part 8 now turns to the applications and agents around those models: how people interact with them, how systems use tools and maintain state, and how actions, autonomy and human control are organised.


## Editorial approval status

Author-approved 29 December 2026 following explicit author acceptance of Whole-Book Readiness Pass 06. This approval covers the Part page text only; it does not authorise image generation or reader-page publication.

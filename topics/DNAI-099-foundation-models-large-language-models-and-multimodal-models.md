# DNAI-099 — Foundation Models, Large Language Models and Multimodal Models

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-099 — Foundation Models, Large Language Models and Multimodal Models
- **Part / position:** Part 7 — Generative AI; sixth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-099`.
- **Prerequisites:** DNAI-094 Neural Networks and Sequence Models; DNAI-096 Language Models and Next-Token Prediction; DNAI-098 Transformers.
- **Previous and next:** DNAI-098 → DNAI-099 → DNAI-100.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / relational.
- **Why this concept needs its own page:** Readers have met the architecture and language-model mechanism. They now need a clear map of the model categories commonly discussed in modern AI, without treating their labels as interchangeable or as a strict single hierarchy.
- **Central idea:** “Foundation model” describes a broad model role and training pattern; “large language model” describes a model focused on language; “multimodal model” describes a model that works across more than one modality. These categories can overlap.
- **Beginner-friendly explanation:** A **foundation model** is a model trained on broad data at scale so that it can serve as a starting point for many later tasks or applications. It may be adapted through prompting, fine-tuning or other methods. The term is widely used but does not have one universally fixed technical definition.

A **large language model (LLM)** is a language-focused model with substantial learned capacity, commonly trained to process or generate text. “Large” is a broad term; there is no single universal size threshold that defines it. A **multimodal model** can work with more than one type of information, such as text and images, or text and audio. It may accept multiple modalities as input, generate more than one kind of output, or connect information across them.

These labels describe different aspects of a model. A language model can be a foundation model; a foundation model can be multimodal; and a multimodal model may also have language capabilities. They are overlapping categories, not three mutually exclusive boxes.
- **Why it matters:** These terms help readers understand what a model is designed to work with and how broadly it may be adapted. They also prevent confusion between a model's architecture, the data it was trained on and the tasks it can support.
- **Example:** A foundation model trained on a broad text collection may be adapted for summarisation or question answering. A multimodal model may accept a photograph and a written question, then generate a text response that uses information from both.
- **Limits / common confusion:** “Foundation” does not mean universally capable or reliable. “Large” does not guarantee better results. Multimodal does not mean every modality is processed in the same way or that the model understands all content correctly. Model categories do not replace evaluation for the intended task.
- **What the reader should remember:** Foundation, language and multimodal describe overlapping dimensions of modern models, not interchangeable names for one architecture.

### Conceptual completeness check
- Distinguish a model's role/breadth from its language or modality focus.
- Explain why the categories can overlap.
- Relate model categories to architectures without equating the two.
- Recognise that broad capability does not guarantee reliable performance.
- Avoid treating model size as a measure of quality or truth.

## 3. Boundaries and coherence
- **This page teaches:** The meaning and relationship among foundation models, LLMs and multimodal models.
- **It does not teach:** A catalogue of products, model rankings, pre-training mechanics, detailed modalities encoders or application-specific prompting.
- **Earlier ideas:** DNAI-094–98 establish neural networks, token sequences, language models, attention and transformers.
- **Later ideas:** DNAI-100 explains pre-training; DNAI-101 explains adaptation and alignment.
- **Related topics and distinction:** DNAI-098 explains transformer architecture; this page explains model categories that may use that architecture. DNAI-096 explains language-model prediction behaviour; this page explains the broader model class. DNAI-111 covers production operation, not model taxonomy.
- **Sequence hand-off:** Once the model categories are clear, the next concept explains how broad capabilities are first learned during pre-training.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** The labels describe overlapping dimensions: a model can be a foundation model, language-focused and multimodal at the same time.
- **Main visual:** A concept-led overlap map with three distinct labels—FOUNDATION MODEL, LANGUAGE MODEL / LLM and MULTIMODAL MODEL—and a clearly marked shared example showing that one model may belong to more than one category. Avoid suggesting a strict nested taxonomy.
- **Reading path:** Model's training role/breadth → language capability → modality capability → overlapping combinations.
- **Essential labels:** FOUNDATION MODEL; LARGE LANGUAGE MODEL; MULTIMODAL MODEL; OVERLAPPING CATEGORIES.
- **Takeaway:** These model labels describe different, overlapping dimensions—not different names for one architecture.
- **Must show:** The categories can overlap.
- **Must not imply:** Every LLM is necessarily a foundation model; every foundation model is an LLM; multimodal models all share one architecture.
- **Omit:** Vendor/model names, leaderboards, detailed data-size comparisons and model architecture internals.
- **Density intention:** One simple overlap relationship; avoid an exhaustive family tree.

## 5. Companion reader page
Explain the idea of broad pre-training and adaptation, give examples of text-only and multimodal inputs/outputs, and discuss why capability needs task-specific evaluation. Clarify that terminology is evolving and no single model label guarantees performance. Link DNAI-096, DNAI-098, DNAI-100, DNAI-101 and DNAI-109.

## 6. Review and approval
- Teaching text: Author-approved following integrated Pass 11 review — 28 December 2026.
- Architecture and boundary review: Reviewed — integrated Pass 11 review complete; canonical architecture retained.
- Visual brief: Author-approved for editorial direction; image-generation release remains separately gated.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved following the integrated Pass 11 review. No image has been generated and no image-generation authorisation is implied.

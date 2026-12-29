# DNAI-100 — Pre-Training

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-100 — Pre-Training
- **Part / position:** Part 7 — Generative AI; seventh concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-100`.
- **Prerequisites:** DNAI-094 Neural Networks and Sequence Models; DNAI-095 Tokens and Tokenisation; DNAI-096 Language Models and Next-Token Prediction; DNAI-099 Foundation Models, Large Language Models and Multimodal Models.
- **Previous and next:** DNAI-099 → DNAI-100 → DNAI-101.

## 2. Teaching responsibility
- **Teaching shape:** Process / foundational.
- **Why this concept needs its own page:** Readers know what foundation models are. They now need to understand how broad initial capabilities are learned before a model is adapted for particular tasks or interaction styles.
- **Central idea:** Pre-training is an initial, broad training stage in which a model learns useful parameters and representations from a large collection of data using a chosen learning objective.
- **Beginner-friendly explanation:** **Pre-training** is the stage in which a model is first trained on a broad collection of examples so that it learns patterns and representations that can later support many tasks. For language models, a common approach is **self-supervised learning**: the training data itself provides the learning signal. For example, an autoregressive language model can be trained to predict the next token in a sequence. Other model types and modalities can use different pre-training objectives.

The objective determines what the model is encouraged to learn. Pre-training adjusts model parameters across many examples, often requiring substantial data and computing resources. The resulting model can then be adapted for more specific uses, rather than learning every task from the beginning.
- **Why it matters:** Broad pre-training can create a useful starting point for many applications. It helps explain why one model can later be adapted to summarise text, answer questions or work with different kinds of information.
- **Example:** A language model is pre-trained on a large collection of text. During training, parts of the sequence provide context for learning to predict other parts or the next token. The model adjusts its parameters to reduce the chosen training objective. Later training may adapt it to follow instructions or perform a specialised task.
- **Limits / common confusion:** Pre-training does not guarantee factual knowledge, safe behaviour or useful performance on every task. Results depend on data selection, data quality, coverage, objective and training choices. A model may learn unwanted patterns or reproduce limitations present in its training data. Not all pre-training uses next-token prediction, and not all foundation models are trained on text alone.
- **What the reader should remember:** Pre-training builds broad starting capabilities; later adaptation shapes a model for more specific tasks and behaviour.

### Conceptual completeness check
- Explain the purpose of broad initial training.
- Distinguish pre-training from later adaptation.
- Explain self-supervised learning with a simple language-model example.
- Recognise that different model types can use different objectives.
- Understand that broad training does not guarantee truth or reliability.

## 3. Boundaries and coherence
- **This page teaches:** The purpose, broad process and limits of pre-training.
- **It does not teach:** Detailed corpus construction, distributed training engineering, model scaling laws, specific optimiser mathematics or fine-tuning techniques.
- **Earlier ideas:** DNAI-096 explains next-token prediction; DNAI-099 defines the model categories that may be pre-trained.
- **Later ideas:** DNAI-101 covers fine-tuning, instruction tuning and alignment.
- **Related topics and distinction:** DNAI-083 explains the general training loop for predictive ML; this page applies training to broad generative-model pre-training without repeating the loop mechanics. DNAI-101 covers adaptation after pre-training. DNAI-096 defines a prediction behaviour; this page gives one example of an objective used during training.
- **Sequence hand-off:** Once a broad model has been pre-trained, the next concept explains how it can be adapted and shaped for more specific tasks and desired behaviour.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A model starts with adjustable parameters, learns from a broad dataset through a chosen objective, and becomes a base model that can later be adapted.
- **Main visual:** A model at the centre receives many varied examples; a simple training objective provides feedback that updates its parameters; the result is a broad base model that branches toward later adaptation. Use a next-token example only as one illustrative objective.
- **Reading path:** Broad data → pre-training objective → parameter updates → pre-trained model → later adaptation.
- **Essential labels:** BROAD TRAINING DATA; LEARNING OBJECTIVE; PARAMETER UPDATES; PRE-TRAINED MODEL; LATER ADAPTATION.
- **Takeaway:** Pre-training builds a broad starting point; it does not finish the model's development.
- **Must show:** An objective creates a learning signal and parameters are updated over many examples.
- **Must not imply:** All pre-training is next-token prediction; broad data means complete knowledge; the pre-trained model is automatically safe or task-ready.
- **Omit:** Dataset-size statistics, GPU clusters, optimiser equations and fine-tuning method catalogues.
- **Density intention:** One broad training-to-base-model story with a clear hand-off to adaptation.

## 5. Companion reader page
Explain self-supervised learning, how training data can provide its own target signal, why broad data mixtures matter and how pre-training differs from fine-tuning. Discuss data quality and coverage without turning the page into a data-governance lesson. Link DNAI-096, DNAI-099, DNAI-101 and DNAI-108.

## 6. Review and approval
- Teaching text: Author-approved following integrated Pass 11 review — 28 December 2026.
- Architecture and boundary review: Reviewed — integrated Pass 11 review complete; canonical architecture retained.
- Visual brief: Author-approved for editorial direction; image-generation release remains separately gated.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved following the integrated Pass 11 review. No image has been generated and no image-generation authorisation is implied.

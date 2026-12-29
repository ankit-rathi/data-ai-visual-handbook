# Pass 12 — Part 7B: Generative AI in Use

**Date:** 28 December 2026  
**Status:** DNAI-103–110 drafts prepared for author review; DNAI-111 integrated with its pre-existing author approval preserved.  
**Scope:** DNAI-103–111.  
**Architecture:** Canonical order and IDs preserved.  
**Series label:** Author-confirmed as `GENERATIVE AI • DNAI-XXX`.  
**Cumulative audit:** [VCA-04 — Parts 1–7](VISION_COHERENCE_AUDIT_04.md).

## Deliverables

| Topic | Primary teaching responsibility | Status |
|---|---|---|
| [DNAI-103 — Prompting](../topics/DNAI-103-prompting.md) | Structuring instructions and relevant context at use time. | Draft — author review pending |
| [DNAI-104 — Sampling, Temperature and Decoding](../topics/DNAI-104-sampling-temperature-and-decoding.md) | Selecting tokens from the model's next-token distribution. | Draft — author review pending |
| [DNAI-105 — Information Retrieval and Semantic Search](../topics/DNAI-105-information-retrieval-and-semantic-search.md) | Finding and ranking information relevant to a query. | Draft — author review pending |
| [DNAI-106 — Vector Search](../topics/DNAI-106-vector-search.md) | Finding nearby learned vector representations. | Draft — author review pending |
| [DNAI-107 — Retrieval-Augmented Generation (RAG)](../topics/DNAI-107-retrieval-augmented-generation-rag.md) | Supplying retrieved external passages as model context. | Draft — author review pending |
| [DNAI-108 — Hallucinations and Model Limitations](../topics/DNAI-108-hallucinations-and-model-limitations.md) | Explaining plausible but unsupported output and broader limitations. | Draft — author review pending |
| [DNAI-109 — Generative AI Evaluation](../topics/DNAI-109-generative-ai-evaluation.md) | Assessing outputs against task-specific criteria and evidence. | Draft — author review pending |
| [DNAI-110 — Inference and Cost](../topics/DNAI-110-inference-and-cost.md) | Using trained models for real requests and understanding runtime trade-offs. | Draft — author review pending |
| [DNAI-111 — Deploying and Operating Generative AI Systems](../topics/DNAI-111-deploying-and-operating-generative-ai-systems.md) | Releasing, serving, observing and improving a complete generative AI system. | Previously author-approved; approval preserved and integrated |

The Part 7 overview and recap have been prepared as editorial drafts for author review.

## Learning progression

- **DNAI-102 → DNAI-103:** finite context leads to structuring instructions and relevant information at use time.
- **DNAI-103 → DNAI-104:** once task and context are supplied, decoding determines how possible next tokens are selected.
- **DNAI-104 → DNAI-105:** token generation leads to retrieving relevant external information rather than relying only on learned patterns.
- **DNAI-105 → DNAI-106:** general retrieval and semantic relevance lead to vector search as one way to find nearby representations.
- **DNAI-106 → DNAI-107:** retrieved candidates can be supplied to a model as context through RAG.
- **DNAI-107 → DNAI-108:** external context can help, but does not eliminate hallucinations or other limitations.
- **DNAI-108 → DNAI-109:** recognising limitations creates the need for systematic, task-specific evaluation.
- **DNAI-109 → DNAI-110:** after quality criteria, the reader examines runtime work and resource trade-offs.
- **DNAI-110 → DNAI-111:** inference is one runtime activity; a production system also needs controlled release, observation, response and improvement.
- **DNAI-111 → DNAI-112:** operating the service leads to the human experience of using an AI application.

## Boundaries protected

- Prompting is use-time input design; fine-tuning adapts model parameters.
- Decoding selects from next-token possibilities; it is not the model's prediction objective.
- Information retrieval is the broader task; semantic search is one retrieval approach; vector search is one technical method that may support it.
- RAG combines retrieval and generation; it does not normally change model weights or guarantee factual answers.
- Hallucination is a specific failure pattern, not a synonym for every model or application error.
- Evaluation tests outputs and task performance against criteria; monitoring observes a running system over time.
- Inference uses a trained model; deployment and operations manage the complete system lifecycle.
- DNAI-111's approved teaching text and visual brief are not rewritten or downgraded. Its prior author approval and image-generation authorisation remain unchanged.

## Vision and quality review

The eight new blueprints use first-principles explanations, useful examples, meaningful limits, explicit prerequisites and adjacent-topic boundaries. Their visual briefs identify one dominant mental model and leave additional explanation to the companion reader page.

Important qualifications remain: prompting does not guarantee correctness; decoding controls do not change model knowledge; semantic/vector similarity does not establish truth; retrieval and RAG can fail; hallucination mitigation is not elimination; evaluation is task-specific; inference has runtime trade-offs; and healthy infrastructure does not guarantee useful output quality.

No additional concept, split, merge or reorder is proposed.

## Part 7 synthesis pages

The Part 7 overview orients the reader through DNAI-094–111 without pre-teaching every concept. The recap reconstructs the model-to-system mental model and distinguishes concepts that are easy to confuse. Both remain **editorial drafts pending author review**. They do not have separate concept IDs or require concept PNGs.

## Image and publication status

- DNAI-103–110 images: not generated.
- DNAI-103–110 reader pages: not created.
- DNAI-111 image: none uploaded; its existing editorial approval and prior image-generation authorisation remain unchanged.
- Part 7 overview/recap: no images required.
- Book-wide visual production: remains separately gated. This pass does not authorise new image generation or scaled production.

## Cumulative audit

VCA-04 reviewed Parts 1–7 as one learning journey, using prior accepted Part reviews and current canonical documents. It found no justification for changing the 132-concept architecture or reorganising the repository. See [VISION_COHERENCE_AUDIT_04.md](VISION_COHERENCE_AUDIT_04.md).

## Next step

Review DNAI-103–110 and the Part 7 overview/recap together. Keep DNAI-111's previous approval intact. After the author checkpoint, proceed to Pass 13 — Part 8, integrating the already approved DNAI-112 blueprint and authoring DNAI-113–122.

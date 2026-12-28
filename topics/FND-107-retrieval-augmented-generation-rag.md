# FND-107 — Retrieval-Augmented Generation (RAG)

## 1. Identity and place in the book
- **Topic ID and exact title:** FND-107 — Retrieval-Augmented Generation (RAG)
- **Part / position:** Part 7 — Generative AI; fourteenth concept.
- **Required visual header label:** `GENERATIVE AI • FND-107`.
- **Prerequisites:** FND-95 Tokens and Tokenisation; FND-96 Language Models and Next-Token Prediction; FND-102 Context Windows and Positional Information; FND-105 Information Retrieval and Semantic Search; FND-106 Vector Search
- **Previous and next:** FND-106 → FND-107 → FND-108.

## 2. Teaching responsibility
- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** Readers understand search and generative models separately. They now need to understand how an application can retrieve relevant external material and supply it as context when generating a response.
- **Central idea:** Retrieval-Augmented Generation (RAG) combines information retrieval with generation by supplying retrieved material as context for a model's response.
- **Beginner-friendly explanation:** **Retrieval-Augmented Generation (RAG)** is an approach in which an application retrieves relevant information from an external collection and provides it to a generative model as part of the input context. The model can then use that material when constructing its response.

A RAG system commonly has two broad stages. During **preparation**, documents are collected, cleaned, divided into useful passages or chunks, represented and indexed for retrieval. During a **query**, the application receives a question, retrieves relevant passages, selects or organises them, places them into the model's context and asks the model to generate a response. Retrieval may use keyword search, vector search or a combination, and may include additional ranking and filtering.

RAG supplies information at use time. It does not normally change the model's learned parameters, so it is different from fine-tuning. The quality of the answer depends on both what is retrieved and how the model uses it.
- **Why it matters:** RAG can make task-specific, private or changing information available to a model without requiring the model to be retrained every time the information changes. It also creates an opportunity to show the material used to support an answer.
- **One useful example:** A company policy assistant searches an approved policy collection when an employee asks about travel expenses. The application retrieves the relevant policy passages, places them with the question in the model's context, and asks for a concise answer with source references. The employee can inspect the policy text rather than relying only on a fluent response.
- **Limits / common confusion:** RAG does not guarantee that the right passages are retrieved, that the model interprets them correctly or that the response is fully supported. Irrelevant, outdated, conflicting or incomplete sources can lead to poor answers. A citation can point to a source without proving that the answer follows from it. Permissions and access rules must be respected during retrieval; a model should not receive content the user is not allowed to see. RAG is not the same as fine-tuning and does not remove context-window limits.
- **What the reader should remember:** RAG retrieves external information and adds it to the model's context; better grounding is possible, not guaranteed.

### Conceptual completeness check
- Explain the retrieval-plus-generation idea.
- Distinguish collection preparation/indexing from query-time retrieval and generation.
- Understand that retrieved passages are added to context rather than normally changing model weights.
- Recognise the roles of chunking, retrieval, ranking and context construction.
- Understand why RAG can still return unsupported or incorrect answers.

## 3. Boundaries and coherence
- **This page teaches:** The two-stage RAG workflow, the relationship between retrieval and generation, and the main dependencies and limitations.
- **It does not teach:** Vector-index engineering in depth (FND-106); all prompting techniques (FND-103); model training and fine-tuning (FND-100–101); agent tool-use workflows (Part 8).
- **Earlier ideas it relies on:** FND-105 explains information retrieval; FND-106 explains vector search; FND-95, FND-96 and FND-102 explain tokens, generation and the context window.
- **Later ideas it prepares for:** FND-108 examines hallucinations and limitations; FND-109 evaluates generated outputs and tasks.
- **Related topics and distinction:** FND-105 and FND-106 provide retrieval mechanisms; FND-107 combines them with generation. Unlike fine-tuning, RAG usually supplies external information in the prompt/context without changing model parameters. FND-103 covers prompt structure; RAG is an application-level way to retrieve material for that context.
- **Sequence hand-off:** Retrieval can provide evidence to a model, but it cannot guarantee that every generated statement is supported. The next concept examines hallucinations and other model limitations.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A question retrieves relevant passages from an indexed collection; those passages are added to the prompt context before the model generates an answer.
- **Main visual or example:** Show a simple preparation path (documents → passages/chunks → index) and query path (question → retrieve/rank → add passages to context → generate answer with source links). Keep preparation and query-time flow visually distinct.
- **Reading path:** Prepare sources and index; then question → retrieval → context assembly → generation → answer for checking.
- **Essential labels:** SOURCE DOCUMENTS; CHUNKS; INDEX; QUESTION; RETRIEVED CONTEXT; GENERATE; ANSWER + SOURCES.
- **Takeaway:** RAG gives a model relevant external context at the time it answers.
- **Must show:** Show retrieval happens before generation and that retrieved text is included in the model's context.
- **Must not imply:** RAG changes model weights; retrieval guarantees the answer; citations prove every claim; or every RAG system uses vector search alone.
- **Omit:** Detailed embedding model training, chunk-size tuning recipes, vector database products, prompt-injection exploitation steps and agent workflows.
- **Density intention:** One compact preparation path and one query path; do not turn it into a production architecture poster.

## 5. Companion reader page
Explain preparation versus query-time processing, document chunking, retrieval/ranking, context construction and the generation step. Discuss why source freshness, permissions, relevance, conflicting passages and citation checking matter. Link FND-103, FND-105, FND-106, FND-108 and FND-111.

## 6. Review and approval
- Teaching text: Draft for Pass 12 author review.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 12 review pending.
- Visual brief: Draft; not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: Pending.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • FND-XX`. No image-generation authorisation is implied.

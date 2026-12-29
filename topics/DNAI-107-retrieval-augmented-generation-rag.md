# DNAI-107 — Retrieval-Augmented Generation (RAG)

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-107 — Retrieval-Augmented Generation (RAG)
- **Part / position:** Part 7 — Generative AI; fourteenth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-107`.
- **Prerequisites:** DNAI-095 Tokens and Tokenisation; DNAI-096 Language Models and Next-Token Prediction; DNAI-102 Context Windows and Positional Information; DNAI-105 Information Retrieval and Semantic Search; DNAI-106 Vector Search
- **Previous and next:** DNAI-106 → DNAI-107 → DNAI-108.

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
- **It does not teach:** Vector-index engineering in depth (DNAI-106); all prompting techniques (DNAI-103); model training and fine-tuning (DNAI-100–101); agent tool-use workflows (Part 8).
- **Earlier ideas it relies on:** DNAI-105 explains information retrieval; DNAI-106 explains vector search; DNAI-095, DNAI-096 and DNAI-102 explain tokens, generation and the context window.
- **Later ideas it prepares for:** DNAI-108 examines hallucinations and limitations; DNAI-109 evaluates generated outputs and tasks.
- **Related topics and distinction:** DNAI-105 and DNAI-106 provide retrieval mechanisms; DNAI-107 combines them with generation. Unlike fine-tuning, RAG usually supplies external information in the prompt/context without changing model parameters. DNAI-103 covers prompt structure; RAG is an application-level way to retrieve material for that context.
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
Explain preparation versus query-time processing, document chunking, retrieval/ranking, context construction and the generation step. Discuss why source freshness, permissions, relevance, conflicting passages and citation checking matter. Link DNAI-103, DNAI-105, DNAI-106, DNAI-108 and DNAI-111.

## 6. Review and approval
- Teaching text: Author-approved (29 December 2026; author accepted Pass 06) following integrated Pass 06 and explicit author approval.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 06 review and author approval complete.
- Visual brief: Author-approved (29 December 2026; author accepted Pass 06); not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 29 December 2026.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • DNAI-107`. No image-generation authorisation is implied.

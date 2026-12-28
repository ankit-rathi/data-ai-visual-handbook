# FND-105 — Information Retrieval and Semantic Search

## 1. Identity and place in the book
- **Topic ID and exact title:** FND-105 — Information Retrieval and Semantic Search
- **Part / position:** Part 7 — Generative AI; twelfth concept.
- **Required visual header label:** `GENERATIVE AI • FND-105`.
- **Prerequisites:** FND-28 Databases and Database Management Systems; FND-32 SQL and Queries; FND-91 Vectors and Embeddings
- **Previous and next:** FND-104 → FND-105 → FND-106.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Generative systems often need relevant information from a collection rather than relying only on patterns learned during training. Readers need the general idea of search and retrieval before learning vector search and RAG.
- **Central idea:** Information retrieval finds and ranks items from a collection that are relevant to a query; semantic search aims to find relevant meaning, not only matching words.
- **Beginner-friendly explanation:** **Information retrieval** is the task of finding useful items—such as documents, records or passages—from a collection in response to a query. A retrieval system usually prepares or indexes a collection, processes the query, identifies candidate items and ranks or filters them before returning results.

A familiar approach is **keyword or lexical search**. It looks for matching words or terms and can work very well when the important terms are known. **Semantic search** aims to match the meaning or intent of a query, even when the exact words differ. It may use learned representations such as embeddings to compare the query with items in the collection. Some systems combine lexical and semantic methods, along with filters or other ranking signals.

The goal is not simply to return something similar-looking; it is to retrieve information that is useful for the question and the intended task.
- **Why it matters:** A generative model may not contain the latest, private or task-specific information needed for a response. Retrieval can bring relevant material into the application at the time it is needed, where it can be checked and used as context.
- **One useful example:** A person searches a policy library for “How long can I keep customer records?” Keyword search may find documents containing “retention”. Semantic search may also find a relevant policy section using phrases such as “data storage period” or “when records must be deleted”. The returned passages still need to be checked for authority and relevance.
- **Limits / common confusion:** Semantic similarity is not the same as correctness or authority. A search system can miss relevant material, return outdated content or rank a superficially related passage too highly. Semantic search does not necessarily replace keyword search; exact identifiers, names and quoted terms may work better lexically. Retrieval quality depends on the collection, indexing, query, representation and ranking method.
- **What the reader should remember:** Retrieval finds useful information from a collection; semantic search tries to match meaning as well as words.

### Conceptual completeness check
- Explain a retrieval process from query to ranked results.
- Distinguish lexical matching from semantic search.
- Understand why relevance depends on the query and the collection.
- Recognise that search results need authority and freshness checks.
- Avoid treating similarity as proof of correctness.

## 3. Boundaries and coherence
- **This page teaches:** The purpose of information retrieval, the broad retrieve-and-rank process, and the distinction between lexical and semantic search.
- **It does not teach:** Vector-search indexing and nearest-neighbour algorithms in detail (FND-106); the complete RAG workflow (FND-107); search-product comparisons or search-engine ranking recipes.
- **Earlier ideas it relies on:** Databases and querying provide the idea of stored, searchable collections; FND-91 introduces embeddings as learned vectors.
- **Later ideas it prepares for:** FND-106 explains vector search as one retrieval mechanism; FND-107 combines retrieval with generation.
- **Related topics and distinction:** FND-91 explains vector embeddings, not a retrieval service. FND-106 focuses on searching vector representations; this page covers the wider information-retrieval task. FND-107 uses retrieval results as context for generation.
- **Sequence hand-off:** Having established retrieval and semantic relevance, the next concept explains how vector representations can be searched efficiently for nearby items.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A query is matched against a collection, candidate items are ranked, and relevant results are returned; meaning-based matching can extend beyond exact words.
- **Main visual or example:** Show a query entering a small document collection, with keyword matches and a meaning-related result both contributing to a ranked result list. Avoid implying semantic search always wins.
- **Reading path:** Query → candidate retrieval → relevance ranking and filtering → returned passages.
- **Essential labels:** QUERY; COLLECTION; KEYWORD MATCH; MEANING MATCH; RANKED RESULTS.
- **Takeaway:** Good retrieval finds information relevant to the question, not just similar words.
- **Must show:** Show retrieval as query-to-ranked-results and distinguish lexical from semantic matching.
- **Must not imply:** Semantic results are always correct; keyword search is obsolete; the first result is automatically authoritative; or vector search is the whole of information retrieval.
- **Omit:** Search vendor names, web-engine rankings, exhaustive IR taxonomies and RAG architecture detail.
- **Density intention:** One query and a small set of candidate documents; make the two matching approaches easy to compare.

## 5. Companion reader page
Explain indexing, query processing, candidate retrieval, ranking and filtering at a beginner level. Compare a case where exact keyword matching is best with one where semantic matching helps. Discuss source authority, freshness and relevance. Link FND-32, FND-51, FND-91, FND-106 and FND-107.

## 6. Review and approval
- Teaching text: Draft for Pass 12 author review.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 12 review pending.
- Visual brief: Draft; not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: Pending.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • FND-XX`. No image-generation authorisation is implied.

# DNAI-106 — Vector Search

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-106 — Vector Search
- **Part / position:** Part 7 — Generative AI; thirteenth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-106`.
- **Prerequisites:** DNAI-063 Vectors and Matrices; DNAI-091 Vectors and Embeddings; DNAI-105 Information Retrieval and Semantic Search
- **Previous and next:** DNAI-105 → DNAI-106 → DNAI-107.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / process.
- **Why this concept needs its own page:** Readers have learned that embeddings represent items as vectors and that semantic search retrieves by meaning. They now need to understand how a system can search a collection of those vectors for nearby items.
- **Central idea:** Vector search finds items whose numerical vector representations are close to a query vector under a chosen similarity or distance measure.
- **Beginner-friendly explanation:** A **vector** is an ordered list of numbers. An embedding model can map a piece of text, an image or another item to a vector that represents selected features learned from data. Items represented in a compatible vector space can then be compared numerically.

In **vector search**, a query is converted into a vector and compared with stored item vectors. The system finds nearby candidates using a similarity or distance measure, then returns the corresponding items. For a small collection it may compare every vector; larger collections often use an index to find likely neighbours without checking every item exactly. This can make search faster, although approximate methods may trade some recall or ranking quality for speed.

Vector search is commonly used for semantic retrieval, recommendations and similarity-based discovery. It may be combined with keyword search, metadata filters or a later ranking step.
- **Why it matters:** Vector search makes it practical to retrieve candidates based on learned similarity across large collections, including cases where the query and item use different words but have related representations.
- **One useful example:** A help centre stores embeddings for its policy passages. A user asks “What happens when an account is closed?” The query is mapped to a vector and the search system returns passages whose vectors are nearby, including a passage titled “Account termination and record retention” even though the wording differs.
- **Limits / common confusion:** Nearby vectors are similar according to the representation and measure used; they are not guaranteed to be equivalent, relevant or correct. Embeddings can reflect the limitations or biases of their training data. Approximate search may miss some true nearest neighbours. Vector search does not by itself understand the user's intent, establish source authority or generate an answer. The embedding model, vector index and search settings must be compatible.
- **What the reader should remember:** Vector search retrieves nearby vector representations; the meaning and usefulness of those neighbours depend on the embedding and task.

### Conceptual completeness check
- Explain how an item or query can be represented by a vector.
- Understand nearest-neighbour search using a similarity or distance measure.
- Distinguish exact comparison from indexed approximate search at a high level.
- Relate vector search to semantic retrieval without equating them.
- Recognise that vector proximity is not proof of truth or relevance.

## 3. Boundaries and coherence
- **This page teaches:** How vector representations can be indexed and searched for nearby candidates, and how vector search supports semantic retrieval.
- **It does not teach:** How embedding models are trained (DNAI-091); all information-retrieval approaches (DNAI-105); full vector-database engineering, index tuning or RAG end-to-end (DNAI-107).
- **Earlier ideas it relies on:** DNAI-063 supplies vector intuition; DNAI-091 explains learned embeddings; DNAI-105 explains the wider retrieval and ranking problem.
- **Later ideas it prepares for:** DNAI-107 combines retrieval methods with a generative model to produce a grounded response.
- **Related topics and distinction:** An embedding is a representation; vector search is a way to search those representations. Semantic search is a retrieval goal that may use vector search, lexical methods or both. DNAI-107 uses retrieved items but also includes context construction and generation.
- **Sequence hand-off:** Once relevant passages can be found by vector similarity, the next concept shows how retrieved material can be supplied to a generative model.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A query vector is compared with stored item vectors; nearby vectors identify candidate items for retrieval.
- **Main visual or example:** Show a query represented as a point in a simplified vector space, nearby item points and the corresponding retrieved passages. Use a conceptual two-dimensional sketch only; do not imply real embeddings have two dimensions.
- **Reading path:** Item text → embedding vectors stored in an index; query → query vector → nearest candidates → retrieved items.
- **Essential labels:** EMBEDDING; QUERY VECTOR; VECTOR INDEX; NEARBY VECTORS; RETRIEVED ITEMS.
- **Takeaway:** Vector search finds nearby representations so related items can be retrieved.
- **Must show:** Show that vectors are numerical representations and the search returns associated items, not just points.
- **Must not imply:** A two-dimensional drawing is the actual embedding space; nearby always means true; every semantic search must use vectors; or an approximate index is always exact.
- **Omit:** Index-structure taxonomies, similarity metric formulas, database products and implementation-specific parameter lists.
- **Density intention:** One intuitive vector-space sketch paired with the items those points represent; explain the relationship, not the index internals.

## 5. Companion reader page
Explain embeddings and vector similarity with a small example, distinguish exact from approximate nearest-neighbour search, and discuss filters, hybrid retrieval and reranking at a high level. Clarify that vector proximity is a candidate signal, not a truth score. Link DNAI-063, DNAI-091, DNAI-105 and DNAI-107.

## 6. Review and approval
- Teaching text: Author-approved (29 December 2026; author accepted Pass 06) following integrated Pass 06 and explicit author approval.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 06 review and author approval complete.
- Visual brief: Author-approved (29 December 2026; author accepted Pass 06); not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 29 December 2026.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • DNAI-106`. No image-generation authorisation is implied.

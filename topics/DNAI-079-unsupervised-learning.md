# DNAI-079 — Unsupervised Learning

## 1. Identity and place in the book
- **Part / position:** Part 6 — Machine Learning; fourth concept.
- **Slug:** unsupervised-learning
- **Required visual header label:** `MACHINE LEARNING • DNAI-079`.
- **Prerequisites:** DNAI-076 Artificial Intelligence, Machine Learning and Deep Learning; DNAI-077 ML Problem Framing, Labels and Features.
- **Previous and next:** DNAI-078 → DNAI-079 → DNAI-080.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Readers need to understand how learning can find structure in data without being given a correct target answer for every example.
- **Central idea:** Unsupervised learning looks for patterns or structure in data when explicit target labels are not supplied for the learning task.
- **Beginner-friendly explanation:** In unsupervised learning, a model is given examples represented by features, but not a supplied answer that it must predict for each one. It may group similar examples, find lower-dimensional representations or identify unusual observations. **Clustering** is one common task: it groups examples according to a measure of similarity. The groups are patterns found under the chosen representation and method; they are not automatically real-world categories. A human still needs to interpret whether the discovered structure is useful for the question.
- **Why it matters:** Many datasets contain useful structure even when no reliable labels exist or when the purpose is exploration rather than prediction of a known outcome.
- **Example:** A retailer groups products according to purchasing patterns to explore possible assortment segments. The clusters can suggest patterns for investigation, but they do not prove that customers naturally belong to those groups or explain why they buy.
- **Limits / common confusion:** Unsupervised does not mean there is no human involvement or no assumptions. Results depend on features, distance/similarity choices, scaling and method settings. Different methods can produce different structures. Clusters are not necessarily stable, meaningful or actionable; they require interpretation and validation against context.
- **Remember:** Unsupervised learning explores structure without supplied target labels; the discovered patterns still need interpretation.

### Conceptual completeness check
- Distinguish inputs from absent target labels.
- Explain clustering as one example, not the whole field.
- Understand that similarity depends on representation and method.
- Recognise the need for interpretation and usefulness checks.
- Avoid treating clusters as objective natural categories.

## 3. Boundaries and coherence
- **This page teaches:** The basic idea of learning structure without explicit target labels, with clustering as a concrete example.
- **It does not teach:** Detailed clustering algorithms, dimensionality reduction mechanics, anomaly detection systems or embedding models.
- **Earlier ideas:** The AI/ML map and problem framing.
- **Later ideas:** DNAI-089 develops clustering and dimensionality reduction as task families; DNAI-091 covers learned vector representations.
- **Related boundaries:** DNAI-089 provides the detailed methods and task distinctions. This page should not repeat algorithm mechanics. DNAI-091 explains embeddings in context of representation and similarity, not the general definition of unsupervised learning.
- **Sequence hand-off:** Learning can use labelled examples or explore structure without labels. The next concept introduces a third approach in which actions and feedback shape learning over time.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Unlabelled points are grouped by similarity; groups emerge from the chosen representation and method.
- **Main visual:** A simple scatter of differently shaped points, first ungrouped and then surrounded by three tentative cluster outlines. Use a small note that the grouping depends on the selected features and similarity.
- **Reading path:** Unlabelled examples → compare similarities → discover candidate groups → interpret and validate.
- **Essential labels:** NO TARGET LABELS; FEATURES; SIMILARITY; CANDIDATE CLUSTERS; HUMAN INTERPRETATION.
- **Takeaway:** A discovered cluster is a pattern to interpret, not automatically a true category.
- **Must show:** No supplied target answers and the interpretive nature of clusters.
- **Must not imply:** Clusters are always correct, unique, stable or meaningful.
- **Omit:** Algorithm taxonomy, dimensionality-reduction mathematics and vendor terminology.
- **Density:** One before/after grouping visual with a restrained caveat.

## 5. Companion reader page
Explain how feature representation and similarity affect grouping, why clusters need interpretation, and how exploratory findings can guide further questions or data collection. Link DNAI-077, DNAI-089 and DNAI-091.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-079`; image generation remains subject to the separate book-wide production gates.

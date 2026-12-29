# DNAI-063 — Vectors and Matrices

## 1. Identity and place in the book
- **Part / position:** Part 5; sixth concept.
- **Slug:** vectors-and-matrices
- **Required visual header label:** Part 5 series label unconfirmed; do not invent.
- **Prerequisites:** DNAI-008 Data Types, Values and Units; DNAI-061 Mathematical Thinking, Algebra and Notation; DNAI-062 Functions, Graphs and Change.
- **Previous and next:** DNAI-062 → DNAI-063 → DNAI-064 Calculus, Gradients and Optimisation.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / comparative.
- **Why this concept needs its own page:** Later statistics, machine learning and neural-network topics use vectors and matrices. Readers need to understand these objects as organised quantities before encountering learned embeddings or model computations.
- **Central idea:** A vector is an ordered collection of values, often used to represent a point, direction or set of features; a matrix is a rectangular arrangement of values that can represent data or a transformation between vectors.
- **Beginner-friendly explanation:** A **vector** is an ordered list of numbers. The order matters because each position has a meaning. For example, a delivery location might be represented by two coordinates, while a product might be represented by a set of measured features. A vector has a length (number of entries) and may be viewed geometrically as a point or direction when the values have suitable meaning. A **matrix** arranges values in rows and columns. It can hold a table of observations and features, or describe a transformation that maps one vector to another. Dimensions tell us how many values or rows and columns are involved; compatible dimensions matter when operations are performed. A vector is a special case of a one-dimensional array, while a matrix is two-dimensional.
- **Why it matters:** These structures let us represent many variables together and express computations compactly.
- **Example:** A small dataset with three customers and two features (age and monthly spend) can be arranged as a 3-by-2 matrix. Each row is one customer's feature vector.
- **Limits / common confusion:** A vector is not automatically a direction in physical space; its interpretation depends on what the entries mean. A matrix is not merely a spreadsheet, although a table is a useful first mental model. Dimensions and ordering must be respected.
- **Remember:** Vectors organise values in order; matrices organise values in rows and columns and can also transform vectors.

### Conceptual completeness check
- Distinguish a vector from a matrix.
- Connect entries and dimensions to real data.
- Read a small feature matrix and identify a row vector.
- Understand why these structures are used in computation.
- Recognise that meaning comes from definitions and ordering, not shape alone.

## 3. Boundaries and coherence
- **This page teaches:** Vectors, matrices, entries, dimensions, rows/columns, feature representation and intuitive transformations.
- **It does not teach:** Full linear algebra, eigenvalues, matrix decompositions, advanced vector spaces or learned embeddings.
- **Earlier ideas:** Algebra and functions.
- **Later ideas:** Calculus/optimisation and probability/statistics; Part 6 and Part 7 use these structures in models and embeddings.
- **Related boundaries:** DNAI-091 Vectors and Embeddings explains learned representations and similarity; it must not repeat this page's basic object definitions or matrix arithmetic. DNAI-082 Model Parameters and Objectives and DNAI-083 Model Training may use matrix examples without reteaching foundations.
- **Sequence hand-off:** With quantities and relationships represented, the next topic explains how change and gradients help improve an objective.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Ordered feature values form a vector; multiple feature vectors form a matrix.
- **Main visual:** Three customers by two features, with one row highlighted as a vector.
- **Reading path:** Individual values → ordered vector → rows and columns → matrix dimensions.
- **Essential labels:** VECTOR; ENTRY; ORDER MATTERS; MATRIX; ROWS × COLUMNS; DIMENSIONS.
- **Takeaway:** A vector is an ordered list; a matrix organises many values in two dimensions.
- **Must show:** Consistent row/column labels and dimensions; one clear mapping from row to vector.
- **Must not imply:** A vector is always a physical arrow or that all matrices represent datasets.
- **Omit:** Long operation rules, determinants and advanced notation.
- **Density:** One small matrix with one highlighted row and a simple conceptual transformation cue only if it does not distract.

## 5. Companion reader page
Explain vector addition and scaling, matrix shape, matrix-vector multiplication conceptually, and how matrices can represent datasets or transformations. Keep calculations small and avoid full linear-algebra course material. Link DNAI-061, DNAI-062, DNAI-064, DNAI-077, DNAI-082 and DNAI-091.

## 6. Review and approval
- Teaching text: Author-approved for editorial content
- Architecture and boundary review: Reviewed — DNAI-091 boundary explicitly protected
- Visual brief: Author-approved for editorial direction; Part 5 series label remains pending
- Image: Not generated
- Reader page: Not created
- Author review date: 27 December 2026

## 7. Production record
Editorial content and visual direction approved. Image production remains blocked until the Part 5 series label is confirmed centrally.

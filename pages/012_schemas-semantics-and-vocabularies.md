---
topic_id: DNAI-012
title: "Schemas, Semantics and Vocabularies"
page_status: published
visual_status: author-approved
image: ../assets/schemas-semantics-and-vocabularies-v02.png
blueprint: ../topics/DNAI-012-schemas-semantics-and-vocabularies.md
narration_status: author-approved
---

# Schemas, Semantics and Vocabularies

[↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md)

![Schemas, Semantics and Vocabularies — approved visual note](../assets/schemas-semantics-and-vocabularies-v02.png)

When two teams exchange plant-care records, matching files or familiar field names are not enough. They need to understand the expected structure of the records, what the fields mean and which terms they use.

A **schema** describes the expected structure of data. It may specify fields, relationships, required values and permitted kinds of values. It answers: *What shape should this record have?*

**Semantics** concerns the meaning of the data and the concepts it represents. It answers: *What does each element actually mean?*

A **vocabulary** is a shared set of terms and their agreed meanings within a subject area or community. It answers: *Which words and labels are we using, and what do we mean by them?*

Imagine one team records `plant_name`, `height_cm` and `condition`, while another uses `species`, `height` and `health_status`. Some fields may refer to the same intended concepts, but the teams must check. Does “height” mean the same measurement? Does “condition” describe overall health or watering needs? Have both teams agreed what “Healthy” means?

A schema can make a record's structure predictable without guaranteeing that its meaning is understood correctly. Shared labels help, but similar words do not prove that two teams mean the same thing.

These agreements make exchange and interpretation clearer; they do not guarantee that the data is true, complete or high quality.

**Remember:** Schemas describe expected structure, semantics concerns meaning, and vocabularies help people use shared terms consistently.

**Boundary / bridge:** This completes Part 1's foundations. The recap brings the ideas together before Part 2 turns to the computers that represent, store and process digital information.

---

[← Previous: metadata](./011_metadata.md) | [↑ Table of Contents](../KNOWLEDGE_ARCHITECTURE.md) | [Part 1 contents](../README.md#part-1-reading-sequence) | [Next: Part 1 recap →](../book-pages/015-part-1-recap.md)

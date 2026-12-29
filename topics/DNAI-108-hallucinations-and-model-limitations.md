# DNAI-108 — Hallucinations and Model Limitations

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-108 — Hallucinations and Model Limitations
- **Part / position:** Part 7 — Generative AI; fifteenth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-108`.
- **Prerequisites:** DNAI-096 Language Models and Next-Token Prediction; DNAI-099 Foundation Models, Large Language Models and Multimodal Models; DNAI-103 Prompting; DNAI-107 Retrieval-Augmented Generation
- **Previous and next:** DNAI-107 → DNAI-108 → DNAI-109.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / foundational.
- **Why this concept needs its own page:** Readers have learned how generative models produce outputs and how retrieval can supply external information. They now need a clear mental model of why plausible output can still be unsupported, incorrect or unsuitable.
- **Central idea:** A hallucination is a generated claim presented as if it were supported when it is false or not supported by available evidence; it is one example of broader model limitations.
- **Beginner-friendly explanation:** A generative model produces outputs from patterns learned during training and the context supplied for the current task. It can produce a fluent, confident-sounding statement even when the information is missing, ambiguous, outdated or incorrectly inferred. This is commonly called a **hallucination** when the output presents fabricated or unsupported content as though it were factual.

Hallucinations are not the only limitation. Models can misunderstand an ambiguous request, miss important context, make reasoning or calculation errors, repeat patterns in their training data, or perform poorly on unfamiliar tasks and modalities. Their outputs can also vary across runs and generation settings. A model's broad capability does not mean that it has reliable access to every fact or can verify its own claims.

Clear prompts, retrieval, external tools, structured checks and human review can reduce some risks. The appropriate combination depends on the task and consequences. None is a universal guarantee.
- **Why it matters:** Fluent output can look more certain than the evidence warrants. Recognising limitations helps people and applications decide when to verify, retrieve supporting material, ask for clarification or avoid relying on a generated answer.
- **One useful example:** A user asks for a quotation from a report that is not included in the prompt or retrieved sources. The model produces a sentence in quotation marks and attributes it to the report. The answer may sound plausible, but unless the quotation can be checked against the actual report, it is unsupported and may be fabricated.
- **Limits / common confusion:** Not every error is best described as a hallucination: some failures arise from retrieval, application code, stale sources, ambiguous instructions or incorrect inputs. A citation may be irrelevant or fail to support the claim. Retrieval and prompting can improve grounding but cannot guarantee correctness. Human review is only useful when the reviewer has access to evidence, time and authority to check the output.
- **What the reader should remember:** A plausible answer is not necessarily a supported answer; model limitations must be tested and managed.

### Conceptual completeness check
- Explain hallucination as plausible but false or unsupported factual output.
- Recognise that hallucinations are one part of a wider set of limitations.
- Identify how missing context, ambiguity and weak sources can affect output.
- Understand how retrieval, checks and review can reduce but not eliminate risk.
- Avoid treating fluency, confidence or citations as proof.

## 3. Boundaries and coherence
- **This page teaches:** Hallucinations as a specific failure pattern and the broader limits of generative models that affect factual and task reliability.
- **It does not teach:** Full AI safety, misuse, fairness, security, governance or regulatory frameworks (Part 9); detailed evaluation methodology (DNAI-109); agent-specific failure and recovery (DNAI-122).
- **Earlier ideas it relies on:** DNAI-096 explains next-token generation; DNAI-103 explains prompts; DNAI-107 explains retrieval-augmented generation.
- **Later ideas it prepares for:** DNAI-109 explains how to evaluate generated outputs systematically; Part 9 examines wider trust, safety, risk and governance responsibilities.
- **Related topics and distinction:** DNAI-107 can provide evidence but does not guarantee grounding. DNAI-109 evaluates outputs and tasks; this page explains why such evaluation is needed. DNAI-127 owns interpretability and explainability; DNAI-130 and DNAI-131 own broader AI safety and risk controls.
- **Sequence hand-off:** Recognising limitations leads to the next question: how can we assess whether a generative model or application performs well for its intended task?
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A model can produce fluent output that is not supported by evidence; verification compares a claim with its actual source or task requirements.
- **Main visual or example:** Show a question, a plausible-looking generated claim and the missing or contradictory evidence beside it. Contrast fluent appearance with a source check; keep hallucination as one example among several limitations.
- **Reading path:** Request/context → generated claim → compare with available evidence → supported, unsupported or uncertain.
- **Essential labels:** GENERATED CLAIM; FLUENT ≠ VERIFIED; SOURCE CHECK; SUPPORTED / UNSUPPORTED / UNCERTAIN.
- **Takeaway:** Fluency is not evidence; verify important generated claims.
- **Must show:** Distinguish plausibility from evidential support and acknowledge that hallucination is one type of limitation.
- **Must not imply:** All model errors are hallucinations; retrieval or citations guarantee truth; or one prompt can remove every limitation.
- **Omit:** Sensational examples, invented statistics about hallucination frequency, vendor rankings and detailed AI safety taxonomies.
- **Density intention:** One claim-to-evidence comparison; keep the explanation direct and avoid an exhaustive error catalogue.

## 5. Companion reader page
Explain the difference between plausible fabrication, unsupported claims and other model/application failures. Include examples of missing context, ambiguous requests and outdated or conflicting sources. Discuss proportionate verification and mitigation while keeping safety/governance depth for Part 9. Link DNAI-103, DNAI-107, DNAI-109, DNAI-127 and DNAI-130.

## 6. Review and approval
- Teaching text: Author-approved (29 December 2026; author accepted Pass 06) following integrated Pass 06 and explicit author approval.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 06 review and author approval complete.
- Visual brief: Author-approved (29 December 2026; author accepted Pass 06); not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 29 December 2026.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • DNAI-108`. No image-generation authorisation is implied.

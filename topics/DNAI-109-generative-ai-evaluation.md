# DNAI-109 — Generative AI Evaluation

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-109 — Generative AI Evaluation
- **Part / position:** Part 7 — Generative AI; sixteenth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-109`.
- **Prerequisites:** DNAI-092 Model Evaluation and Calibration; DNAI-096 Language Models and Next-Token Prediction; DNAI-108 Hallucinations and Model Limitations
- **Previous and next:** DNAI-108 → DNAI-109 → DNAI-110.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / process.
- **Why this concept needs its own page:** Readers understand that generative outputs can vary and may be unsupported or unsuitable. They need methods for deciding whether a model or application performs well for a defined task rather than relying on a few impressive examples.
- **Central idea:** Generative AI evaluation compares model or application outputs with task-specific criteria and evidence to judge whether they are useful, reliable and appropriate.
- **Beginner-friendly explanation:** **Evaluation** asks how well a model or AI application performs for a particular task and intended users. Generative tasks often have many acceptable responses, so evaluation cannot always compare an output with one exact reference sentence. The criteria must reflect what matters for the task.

Evaluation may examine qualities such as factual support, relevance, completeness, clarity, instruction following, consistency, safety and usefulness. The relevant criteria differ: a code assistant, a policy-answering system and a creative writing tool do not have the same success conditions.

A sound evaluation uses representative test cases, a clear rubric or task measure, and a repeatable process. It may combine automated checks, expert or user review, pairwise comparisons and carefully designed benchmarks. A language model can help judge outputs, but its judgements are themselves fallible and should be checked against human-defined criteria or stronger evidence where the stakes require it.
- **Why it matters:** Without evaluation, teams can mistake fluent demonstrations or anecdotal feedback for reliable performance. Task-specific evaluation helps compare approaches, find failure patterns and make informed release or improvement decisions.
- **One useful example:** A policy-answering assistant is tested on questions from different departments, including ambiguous questions, questions with no answer in the policy and questions requiring more than one source. Reviewers check whether answers are supported, relevant, complete and appropriately cautious—not merely whether they sound clear.
- **Limits / common confusion:** No single score captures all aspects of generative quality. A benchmark may not represent real users or may become familiar to a model through training or repeated tuning. Automated metrics and model-based judges can miss subtle errors or reflect bias. Evaluation results depend on the test set, rubric, reviewers and operating context. Offline evaluation does not replace ongoing production monitoring, user feedback or risk controls.
- **What the reader should remember:** Evaluate generated systems against the real task and evidence, not just fluency or one general score.

### Conceptual completeness check
- Explain why evaluation criteria depend on the task and intended users.
- Recognise that many generative tasks allow multiple acceptable outputs.
- Understand the complementary roles of representative cases, rubrics, automation and human review.
- Recognise limitations of benchmarks and model-based judges.
- Distinguish evaluation before release from ongoing monitoring during operation.

## 3. Boundaries and coherence
- **This page teaches:** Task-specific evaluation of generative model outputs and applications, including representative test cases, rubrics, benchmarks and human/automated assessment.
- **It does not teach:** Predictive-model metrics and calibration in detail (DNAI-092); production monitoring and incident response (DNAI-111); full fairness, safety and regulatory assessment (Part 9).
- **Earlier ideas it relies on:** DNAI-092 introduces evaluation principles for predictive models; DNAI-108 explains the limitations that generative evaluation must detect.
- **Later ideas it prepares for:** DNAI-110 considers the runtime process and its cost; DNAI-111 covers deployed-system operations and monitoring.
- **Related topics and distinction:** DNAI-092 owns predictive model metrics and calibration; DNAI-109 adapts the evaluation question to open-ended generative outputs. DNAI-111 monitors a running system and does not replace systematic pre-release evaluation. DNAI-122 later evaluates agent behaviour across multi-step tasks.
- **Sequence hand-off:** After assessing task quality, the next concept examines what it takes to run a trained generative model for real requests and what drives runtime cost.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A defined task is tested with representative cases and criteria; outputs are assessed against evidence and user needs.
- **Main visual or example:** Show a small set of task-specific test prompts flowing to generated outputs, then assessed against a concise rubric such as relevance, factual support and completeness. Include more than one valid answer where appropriate.
- **Reading path:** Intended task → representative test cases → outputs → criteria and evidence → evaluation finding.
- **Essential labels:** TASK; TEST CASES; GENERATED OUTPUTS; RUBRIC; EVIDENCE; EVALUATION.
- **Takeaway:** Generative AI must be evaluated for the task it is meant to perform.
- **Must show:** Show task-dependent criteria and that more than one assessment method may be useful.
- **Must not imply:** A single universal score captures quality; an LLM judge is ground truth; benchmark success guarantees real-world performance; or evaluation and monitoring are interchangeable.
- **Omit:** Leaderboard rankings, vendor benchmark claims, long metric catalogues and unsafe evaluation examples.
- **Density intention:** One concise evaluation loop and a small rubric; keep detailed test design in the companion page.

## 5. Companion reader page
Explain how to build representative test cases, create task-specific rubrics, combine human and automated review, and interpret benchmark results cautiously. Include edge cases and unanswerable prompts. Distinguish pre-release evaluation from production monitoring and connect evaluation to safe iteration. Link DNAI-092, DNAI-108, DNAI-111 and DNAI-122.

## 6. Review and approval
- Teaching text: Author-approved (29 December 2026; author accepted Pass 06) following integrated Pass 06 and explicit author approval.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 06 review and author approval complete.
- Visual brief: Author-approved (29 December 2026; author accepted Pass 06); not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 29 December 2026.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • DNAI-109`. No image-generation authorisation is implied.

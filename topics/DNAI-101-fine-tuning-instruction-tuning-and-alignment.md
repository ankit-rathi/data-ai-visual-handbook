# DNAI-101 — Fine-Tuning, Instruction Tuning and Alignment

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-101 — Fine-Tuning, Instruction Tuning and Alignment
- **Part / position:** Part 7 — Generative AI; eighth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-101`.
- **Prerequisites:** DNAI-096 Language Models and Next-Token Prediction; DNAI-099 Foundation Models, Large Language Models and Multimodal Models; DNAI-100 Pre-Training.
- **Previous and next:** DNAI-100 → DNAI-101 → DNAI-102.

## 2. Teaching responsibility
- **Teaching shape:** Comparative / process.
- **Why this concept needs its own page:** Pre-training gives a model broad starting capabilities, but applications often need more targeted skills or response behaviour. Readers need to distinguish the main forms of adaptation and understand what alignment can—and cannot—achieve.
- **Central idea:** Fine-tuning continues training a pre-trained model on more targeted data; instruction tuning is a form of fine-tuning using instruction-response examples; alignment is the broader effort to shape model behaviour toward desired human preferences, policies or constraints.
- **Beginner-friendly explanation:** **Fine-tuning** adapts a pre-trained model by continuing its training on a more focused dataset or objective. It can specialise a model for a domain, task, style or response pattern. The process changes model parameters so that the model becomes more suited to the target use.

**Instruction tuning** is a form of fine-tuning that uses examples of instructions paired with suitable responses. It teaches a model to respond to requests in a more useful instruction-following format.

**Alignment** is a broader goal: shaping a model's behaviour so that it better reflects intended preferences, instructions, policies and constraints. Methods can include curated demonstrations, feedback about preferred responses, preference-based optimisation and other training or control approaches. Alignment is not one single algorithm, and it is not limited to instruction tuning.
- **Why it matters:** A broadly pre-trained model may continue text effectively without reliably following the kinds of instructions or behavioural expectations needed in an application. Adaptation helps shape how the model responds in a particular setting.
- **Example:** A pre-trained language model is further trained on examples of customer-support instructions and appropriate replies. It becomes better at producing responses in the expected format and tone. Additional preference feedback may help the model favour responses people judge more useful or appropriate.
- **Limits / common confusion:** Fine-tuning can improve performance on a target task but may weaken other behaviours or overfit to narrow examples. Instruction-following does not guarantee correctness. Alignment depends on whose preferences and constraints are represented, and those can conflict or vary by context. An aligned model is not guaranteed harmless, unbiased or compliant in every situation.
- **What the reader should remember:** Fine-tuning adapts a model; instruction tuning teaches response to instructions; alignment is the broader effort to shape behaviour toward intended preferences and constraints.

### Conceptual completeness check
- Distinguish pre-training from later fine-tuning.
- Explain instruction tuning as a specific form of fine-tuning.
- Understand alignment as a broader goal with multiple methods.
- Recognise whose preferences and constraints are represented.
- Avoid suggesting that fine-tuning or alignment guarantees truth or safety.

## 3. Boundaries and coherence
- **This page teaches:** Post-training adaptation, instruction tuning and the broad concept of model alignment.
- **It does not teach:** Detailed reinforcement-learning algorithms, preference-optimisation mathematics, prompt engineering, policy enforcement systems or the full disciplines of AI safety and governance.
- **Earlier ideas:** DNAI-099 defines foundation and language models; DNAI-100 explains pre-training.
- **Later ideas:** DNAI-102 covers context windows and positional information; Part 9 examines governance, fairness, safety and risk in greater depth.
- **Related topics and distinction:** DNAI-100 builds broad starting capabilities; this page covers adaptation after that stage. DNAI-103 prompting supplies instructions at use time; it does not itself fine-tune model weights. DNAI-125 AI Governance and DNAI-130 AI Safety cover broader organisational and societal responsibilities, not just training-time alignment.
- **Sequence hand-off:** Once readers understand how model behaviour can be adapted, the next concept explains the bounded context and positional information available during an individual interaction.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A broadly pre-trained model is further shaped through targeted training; instruction examples are one fine-tuning path, while alignment is a broader behavioural objective supported by different methods.
- **Main visual:** One base model branching into a targeted fine-tuning path and an instruction-tuning path, with alignment represented as an overarching goal or set of constraints influencing the adaptation process. Avoid depicting alignment as one final switch.
- **Reading path:** Pre-trained model → targeted data/feedback → parameter adaptation → more task- or instruction-suited behaviour; alignment as the wider aim.
- **Essential labels:** PRE-TRAINED MODEL; FINE-TUNING; INSTRUCTION-RESPONSE EXAMPLES; ALIGNMENT GOAL; ADAPTED MODEL.
- **Takeaway:** A model can be adapted to tasks and instructions, while alignment remains a broader and imperfect goal.
- **Must show:** Instruction tuning is a form of fine-tuning; alignment is broader than one training technique.
- **Must not imply:** Alignment is a guaranteed property, all fine-tuning is instruction tuning or one universal set of human preferences exists.
- **Omit:** RLHF process diagrams, loss functions, preference-ranking equations and vendor-specific training recipes.
- **Density intention:** One base-model adaptation map with the relationship between the three terms made unmistakable.

## 5. Companion reader page
Explain examples of domain fine-tuning and instruction-response training, introduce preference feedback at a high level and discuss trade-offs such as over-specialisation, conflicting preferences and incomplete coverage. Link DNAI-100, DNAI-103, DNAI-125 and DNAI-130.

## 6. Review and approval
- Teaching text: Author-approved following integrated Pass 11 review — 28 December 2026.
- Architecture and boundary review: Reviewed — integrated Pass 11 review complete; canonical architecture retained.
- Visual brief: Author-approved for editorial direction; image-generation release remains separately gated.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved following the integrated Pass 11 review. No image has been generated and no image-generation authorisation is implied.

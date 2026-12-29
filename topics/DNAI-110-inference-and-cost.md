# DNAI-110 — Inference and Cost

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-110 — Inference and Cost
- **Part / position:** Part 7 — Generative AI; seventeenth concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-110`.
- **Prerequisites:** DNAI-095 Tokens and Tokenisation; DNAI-096 Language Models and Next-Token Prediction; DNAI-104 Sampling, Temperature and Decoding; DNAI-109 Generative AI Evaluation
- **Previous and next:** DNAI-109 → DNAI-110 → DNAI-111.

## 2. Teaching responsibility
- **Teaching shape:** Process / comparative.
- **Why this concept needs its own page:** Readers have learned what a generative model produces and how to assess its output. They now need to understand what happens when a trained model serves real requests and why runtime resources, latency and cost matter.
- **Central idea:** Inference is the use of a trained model to produce an output for an input; its runtime cost and speed depend on the model, request, computing resources and serving pattern.
- **Beginner-friendly explanation:** **Inference** is the process of using a trained model to produce a prediction or generated output for a new input. For an autoregressive language model, the system first processes the supplied context and then generates output tokens step by step, using the growing sequence to predict what comes next. Other model architectures may perform inference differently, but the general idea is the same: a trained model is being used rather than updated through training.

Inference consumes computing resources. The work depends on factors such as model architecture and size, input and output length, context length, hardware, batching, concurrency and the serving system. These influence **latency** (how long a request takes), **throughput** (how many requests or tokens can be handled over time) and resource use.

The cost of a generative AI request may include input processing, generated output, infrastructure and the service arrangement used to run the model. Some hosted services charge by tokens or another usage measure; self-hosted systems have infrastructure and operating costs. Prices and billing rules vary and change, so the durable lesson is to understand the drivers rather than memorise a provider price list.
- **Why it matters:** A model that works well in a small demonstration may be too slow or expensive at real usage levels. Understanding inference helps teams make trade-offs among quality, response time, capacity and operating cost.
- **One useful example:** A support assistant receives a long conversation and generates a short suggested reply. A longer input increases the amount of context that must be processed; a longer response requires more generation. Under heavy demand, the service may also need enough computing capacity to handle several requests at once. The design must balance response quality, speed and cost for the real workload.
- **Limits / common confusion:** A smaller or cheaper model is not automatically suitable; lower cost may reduce capability or quality for the task. Shortening context can remove useful evidence. Batching may improve throughput but can change waiting time. Latency depends on both model computation and serving infrastructure. Hosted prices and token accounting are provider-specific and time-sensitive. Inference cost is distinct from training cost and from the wider staffing, governance and operational costs of a deployed system.
- **What the reader should remember:** Inference uses a trained model for real inputs; request size, model choice and serving conditions drive runtime cost and speed.

### Conceptual completeness check
- Distinguish inference from training and fine-tuning.
- Explain the high-level generation process for an autoregressive language model.
- Understand the roles of input/output length, model size, hardware and workload.
- Distinguish latency, throughput and cost.
- Recognise that performance and cost are trade-offs, not single metrics.

## 3. Boundaries and coherence
- **This page teaches:** The purpose of inference, the high-level request-to-output process, and the main drivers of runtime latency, throughput, resource use and cost.
- **It does not teach:** The full deployment and operations lifecycle (DNAI-111); provider-specific current price comparisons; detailed GPU architecture; model-training infrastructure; decoding controls (DNAI-104).
- **Earlier ideas it relies on:** DNAI-096 explains language-model prediction; DNAI-104 explains token selection; DNAI-109 explains the quality requirement that runtime choices must support.
- **Later ideas it prepares for:** DNAI-111 explains how a generative AI system is released, operated, monitored and improved in production.
- **Related topics and distinction:** Training and fine-tuning change model parameters; inference uses the trained model. DNAI-104 explains how tokens are selected; DNAI-110 considers the runtime work needed to process and generate them. DNAI-111 covers the wider release and operating lifecycle, including but not limited to inference.
- **Sequence hand-off:** Understanding inference and its trade-offs completes the model-use foundations. The final concept in this Part moves from an individual model request to deploying and operating a complete generative AI system.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A trained model processes an input and produces an output; model, request size and serving conditions determine runtime resources, speed and cost.
- **Main visual or example:** Show a request entering a trained model, context being processed and output tokens being generated, with separate outcome cues for latency, throughput and resource/cost. Avoid provider prices or a hardware catalogue.
- **Reading path:** Input request → trained model inference → generated output; workload and serving conditions influence time, capacity and cost.
- **Essential labels:** TRAINED MODEL; INPUT TOKENS; OUTPUT TOKENS; LATENCY; THROUGHPUT; RESOURCE / COST.
- **Takeaway:** Inference turns a trained model into a running service, using time and computing resources.
- **Must show:** Distinguish inference from training and show the different drivers of runtime work.
- **Must not imply:** Every model generates token by token; one price applies to all services; a shorter prompt is always better; or inference cost equals the full cost of operating an AI product.
- **Omit:** Provider prices, benchmark tables, GPU models, vendor deployment options and detailed production incident workflows.
- **Density intention:** One request-to-output path with a few clearly separated resource consequences; leave lifecycle detail to DNAI-111.

## 5. Companion reader page
Explain context processing and autoregressive generation at a high level, latency versus throughput, the influence of input/output tokens and model capacity, and trade-offs among response quality, speed and cost. Distinguish hosted usage charges from self-hosted infrastructure costs without listing changeable price tables. Link DNAI-095, DNAI-096, DNAI-104, DNAI-109 and DNAI-111.

## 6. Review and approval
- Teaching text: Author-approved (29 December 2026; author accepted Pass 06) following integrated Pass 06 and explicit author approval.
- Architecture and boundary review: Reviewed against the canonical sequence; integrated Pass 06 review and author approval complete.
- Visual brief: Author-approved (29 December 2026; author accepted Pass 06); not approved for image generation.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 29 December 2026.

## 7. Production record
Editorial draft only. The Part 7 label is confirmed centrally as `GENERATIVE AI • DNAI-110`. No image-generation authorisation is implied.

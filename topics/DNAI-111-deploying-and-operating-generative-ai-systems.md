# DNAI-111 — Deploying and Operating Generative AI Systems

**Part:** 7 — Generative AI  
**Position:** Concept 111  
**Prerequisites:** DNAI-093 — Model Deployment and Monitoring; DNAI-109 — Generative AI Evaluation; DNAI-110 — Inference and Cost; DNAI-043 — Deploying and Operating Data Systems  
**Previous concept:** DNAI-110 — Inference and Cost  
**Next concept:** DNAI-112 — Human-Centred AI Applications and Interaction  
**Planned image:** `assets/deploying-and-operating-generative-ai-systems-v01.png`  
**Required visual header label:** `GENERATIVE AI • DNAI-111` (confirmed).  
**Status:** Teaching text approved 27 December 2026. Visual brief approved 27 December 2026 after paired review and teaching approval. Image generation authorised; no image has yet been generated.

## Purpose

Explain what changes when a generative AI capability moves from an experiment or isolated model call into a production system that people depend on. The reader should understand that production readiness involves releasing a versioned configuration, serving requests, observing system behaviour and quality, responding to problems, and changing the system safely over time.

This page is about the operational lifecycle of a generative AI system. It is not a second explanation of model inference, model evaluation or general data-system operations.

## Teaching responsibility

- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** DNAI-110 explains what happens and what it costs when a model generates an output. DNAI-093 introduces the deployment and monitoring of predictive ML models. Neither alone explains the operational lifecycle and distinctive change surface of a generative AI application, where model versions, prompts, retrieval configuration and application settings can all affect behaviour.
- **One-sentence central idea:** A generative AI system becomes production-ready through controlled release, reliable serving, ongoing observation and safe improvement—not merely by connecting an application to a model.
- **Beginner-friendly explanation:** Deploying means making a tested version available for real use. Operating means keeping it useful and dependable as requests, users, data, costs and model behaviour change.
- **Why it matters:** A system that works in a demonstration may fail under real traffic, changing inputs, service outages, unexpected outputs or rising costs. Operations help teams detect problems, understand their impact and respond without making the system less safe or useful.

## Core teaching

Show a practical lifecycle:

1. **Prepare a release.** Identify the versions and configuration that make up the system. Depending on the application, this may include the model, prompts or system instructions, retrieval sources and settings, application code, policies and connected services. Not every system uses every component.
2. **Release deliberately.** Test the intended configuration, record what changed, and make it available through a controlled release. Where appropriate, use limited rollout, staged exposure or a previous known-good version as a fallback.
3. **Serve real requests.** The application receives a request, invokes the required model and supporting components, and returns a response. Real use introduces traffic patterns, user behaviour and failure conditions that a demonstration may not reveal.
4. **Observe the system.** Monitor service health and user-facing behaviour. Useful signals may include availability, errors, latency, throughput, token use, cost, timeouts and resource consumption. Also examine quality, user feedback and relevant safety or policy signals; operational health alone does not prove that outputs are useful or appropriate.
5. **Respond and improve.** Investigate incidents, limit impact, communicate when needed, correct the underlying issue, and verify the change. Roll back or disable a problematic release when appropriate. Re-evaluate before making significant changes available.

Make clear that this is a recurring lifecycle, not a one-way pipeline ending at deployment.

## What is being operated?

Use a simple conceptual system boundary. A deployed generative AI application may combine:
- A model or model service.
- Prompts, instructions and generation settings.
- Application code and configuration.
- Optional retrieval sources or other connected services.
- Operational policies, access boundaries and monitoring.

These are possible parts of a system, not a mandatory architecture checklist. Keep the model distinct from the complete application that uses it.

## Important distinctions

- **Inference:** generating an output for a request. DNAI-110 owns the mechanics, latency and resource/cost trade-offs of inference.
- **Evaluation:** testing output and task quality against defined criteria. DNAI-109 owns generative AI evaluation. Production monitoring complements evaluation; it does not replace it.
- **Deployment:** releasing a particular system version or configuration for use.
- **Operations:** observing, maintaining and improving the running service.
- **Predictive ML deployment and monitoring:** DNAI-093 introduces the broader ML production lifecycle. This page applies operational thinking to generative AI systems and their additional configuration/change surface.

A prompt change, model change or retrieval change can alter behaviour even when the surrounding application code stays the same. Treat consequential configuration as part of the versioned release, not as invisible text that can change without trace.

## Example

Use a simple **customer-support reply assistant**:

- A tested release specifies the model version, instruction set and application configuration.
- A support worker submits a request and receives a suggested reply.
- The service records operational signals such as response time, failures and usage, while suitable review and feedback processes help assess whether suggestions remain useful.
- A sudden increase in errors or poor suggestions triggers investigation.
- The team limits exposure or returns to a known-good release, corrects the issue, evaluates the revised configuration and releases it deliberately.

Do not imply that every response must be stored, that user content can be logged without privacy controls, or that feedback alone is a reliable quality measure.

## Essential limits and common confusion

- Healthy infrastructure does not guarantee accurate, fair or useful outputs.
- A good offline evaluation result does not guarantee identical performance for every real user or changing production context.
- Monitoring signals are evidence for investigation, not proof of a single cause.
- Generative outputs are variable; operations cannot promise deterministic behaviour unless the system and task genuinely provide it.
- Versioning only the model is insufficient when prompts, retrieval sources, application code or settings can materially change behaviour.
- Rollback may not undo effects that have already occurred, such as actions taken by users or downstream systems.
- Logging and feedback collection must respect privacy, consent, security and data-minimisation requirements. Do not turn this page into the full privacy or security lesson.
- Do not imply that a single metric captures system quality.

## Boundaries and coherence

**This page teaches:**
- The release–serve–observe–respond–improve lifecycle.
- Why generative AI applications need controlled configuration and version changes.
- The difference between service health, output quality and safe operation.
- How operational signals and feedback support investigation and improvement.

**It does not teach:**
- Token generation, decoding, inference mechanics or detailed cost calculations (DNAI-110).
- Evaluation methods, benchmark design or quality rubrics (DNAI-109).
- The full predictive ML deployment lifecycle (DNAI-093).
- Data-pipeline operations, orchestration or generic production engineering in depth (DNAI-038, DNAI-043).
- RAG architecture, vector search or retrieval mechanics (DNAI-105–107).
- Agent loops, tool execution or multi-agent operations (DNAI-113 onward).
- Detailed security, privacy, governance, risk or regulatory controls (Part 9).

**Earlier ideas it relies on:** production deployment and monitoring, evaluation, inference and cost, and basic service operations.

**Later ideas it prepares for:** human-centred AI applications and interaction; later agentic applications add tool use, state, autonomy and additional failure modes.

**Related topics and distinction:**
- DNAI-093: predictive ML model deployment and monitoring.
- DNAI-109: quality of generated outputs and task performance.
- DNAI-110: the generation process and its runtime resource trade-offs.
- DNAI-112: how people interact with AI applications; this page concerns operating the underlying service.

## Approved visual brief — 27 December 2026

**One idea the image should teach:** Production operation is a continuous loop: release a known configuration, serve real requests, observe health and quality, respond to problems, and improve safely.

**Possible main visual:** One customer-support reply assistant shown inside a simple system boundary. A clear circular or gently curved lifecycle surrounds it: **RELEASE → SERVE → OBSERVE → RESPOND → IMPROVE → RELEASE**.

**Essential supporting labels:**
- A small release tag showing that model + instructions + application configuration form a versioned release.
- Two distinct observation streams: **service signals** (availability, errors, latency, usage/cost) and **quality evidence** (sampled human review, user feedback and task outcomes). Do not imply that quality is captured by one continuous metric or that feedback alone proves quality.
- Make the distinction unmistakable: **SERVICE HEALTH ≠ OUTPUT QUALITY**. Both matter, and they answer different questions.
- A small incident/rollback cue returning to a known-good release.

**Approved takeaway:**

**Deployment makes a generative AI system available; operations keep it useful, observable and safe to change.**

**What must not be implied:**
- That deployment is the end of the lifecycle.
- That infrastructure health equals output quality.
- That every application has retrieval or the same component stack.
- That rollback erases all consequences.
- That one metric can establish trustworthiness.

**What to omit:** Cloud-provider logos, tool/vendor lists, detailed DevOps architecture, exhaustive monitoring dashboards, code, model internals and agent workflows.

**Reading path:** versioned release → real request → two kinds of observation → incident response and safe improvement.

## Companion reader page

The companion page should explain:
- Why a production configuration includes more than a model identifier.
- How release records, staged rollout and rollback reduce change risk.
- Examples of service-level versus output-quality signals.
- Why monitoring requires investigation and context.
- How feedback, privacy and retention should be handled responsibly.
- Why evaluation before release and monitoring after release serve different purposes.

The image should carry the lifecycle and the distinction between operational health and output quality; the reader page should carry the qualifications and examples.

## Review and readiness gates

- [ ] The lifecycle is clearly recurring, not a one-time deployment step.
- [ ] Deployment and operations are distinguished.
- [ ] Model, prompt/instructions and relevant application configuration are recognised as versioned parts of a release.
- [ ] Service-health signals are distinguished from output-quality signals.
- [ ] Monitoring is not presented as a substitute for evaluation.
- [ ] The example shows detection, investigation and a controlled response.
- [ ] Privacy and safe logging are acknowledged without attempting to teach Part 9.
- [ ] Boundaries with DNAI-093, DNAI-109 and DNAI-110 are clear.
- [ ] The next concept hand-off to human-centred interaction is natural.
- [x] Part 7 visual header convention is confirmed as `GENERATIVE AI • DNAI-111`.
- [x] Teaching text approved before visual brief approval.
- [x] Visual brief approved separately.

## Image generation

The teaching text, visual brief and Part 7 series label are approved. Image generation is authorised. Preserve the distinction between service health and output quality; monitoring is evidence for investigation, not proof.

- **Filename:** `deploying-and-operating-generative-ai-systems-v01.png`
- **Path:** `assets/deploying-and-operating-generative-ai-systems-v01.png`
- **Format:** PNG, landscape, exactly 16:9.

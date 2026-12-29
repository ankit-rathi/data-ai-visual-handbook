# Whole-Book Readiness Pass 05 — Editorial Completion Plan

**Date:** 29 December 2026  
**Status:** Complete — dependency-aware completion plan established  
**Repository:** https://github.com/ankit-rathi/data-ai-visual-handbook  
**Branch:** main  
**Baseline tree:** `82e36a4f3037991e4996cee78145979be1bc9b23`  
**Scope:** Remaining editorial authoring/review work, Part closure and synthesis pages, prerequisites, sequencing, author checkpoints, production independence and repository status alignment.

## 1. Executive outcome

Pass 05 establishes a practical completion plan for the unfinished editorial content without changing the canonical 132-concept map or pretending that drafts are approved.

The recommended order is:

1. **Close Part 7** — integrated review of DNAI-103–110 with the existing Part 7 overview/recap; preserve DNAI-111's earlier approval; confirm the Part 7 hand-off into DNAI-112.
2. **Complete Part 8** — author DNAI-113–122 around the approved DNAI-112 opening, review the full sequence and boundaries, then draft and author-review Part 8 overview/recap.
3. **Complete Part 9** — author DNAI-123–132, test trust/security/privacy/governance/fairness/risk/compliance coverage and boundaries, then draft and author-review Part 9 overview/recap.
4. **Perform whole-book integration** — re-check all nine Parts, 132 concept responsibilities, dependencies, terminology, examples, references, page statuses and navigation after the final Part content is available.

This is a dependency-aware plan with author decision gates, not a quota-driven writing sprint. The author remains the approval authority. No content was authored or approved by Pass 05 itself.

## 2. Verified live baseline

- Canonical map: 132 concepts across nine Parts.
- Topic blueprints: DNAI-001–112 exist (112 files); DNAI-113–132 (20 concepts) have no topic blueprint files yet.
- Part 7: DNAI-103–110 drafts prepared for author review; DNAI-111 teaching text and visual brief approved and preserved; Part 7 overview/recap exist as editorial drafts.
- Part 8: DNAI-112 teaching text and visual brief approved and preserved; its named v01 artwork is wrong-topic DNAI-018 Algorithms content, preserved but excluded; reader page remains blocked pending correct artwork. DNAI-113–122 are unwritten.
- Part 9: DNAI-123–132 are unwritten.
- Part pages: Parts 1–6 overview/recap approved; Part 7 pages draft; Parts 8–9 pages planned.
- Visual production is a separate gated workstream. This editorial plan does not release image generation or change artwork approval/publication states.

## 3. Editorial completion sequence and author gates

### Stage A — Part 7 close-out (DNAI-103–111)

**Objective:** Complete and approve the already drafted sequence and synthesis pages, with no unnecessary reopening of accepted work.

1. Read DNAI-103–110 as a connected journey: prompting → decoding → retrieval → vector search → RAG → limitations → evaluation → inference/cost.
2. Review each concept against its neighbour for prerequisites, one primary teaching responsibility, exact boundaries, example quality, beginner comprehension, uncertainty/limits and avoidable duplication.
3. Reconcile the three architecture watchpoints in the relevant topic reviews: DNAI-075/064 essential-vs-helpful classification, DNAI-076 broad prerequisite classification, DNAI-105/091 retrieval-versus-embedding dependency. These are book-wide follow-ups; resolve them when their concepts are in scope rather than forcing them into Part 7's sequence.
4. Confirm DNAI-110 → DNAI-111 hand-off: inference mechanics, latency/throughput/cost vs controlled release, serving, monitoring, incident response and safe change. Preserve DNAI-111's approval; reopen only if an integrated review finds a substantive defect.
5. Review Part 7 overview and recap together with the concept sequence. The overview should orient the reader; the recap should reconstruct the model-to-system mental model and preserve the distinctions; neither should become a duplicate contents list.
6. Confirm the hand-off from DNAI-111 to DNAI-112: operating a generative system → designing the human interaction with an AI application.
7. Present a single author checkpoint covering DNAI-103–110 and the Part 7 overview/recap, with a concise issue log and proposed edits. Keep all files in draft/review state until explicit author acceptance. DNAI-111's approval remains unchanged.

**Exit gate:** DNAI-103–110 and both Part 7 pages author-approved; DNAI-111 approval preserved; Part 7 scope/sequence and next-Part hand-off reviewed; status and links aligned.

### Stage B — Part 8 authoring and closure (DNAI-112–122)

**Objective:** Develop the approved human-centred opening into a coherent, bounded introduction to agents and AI applications.

Preserve DNAI-112 as the Part's entry point and author-approved teaching/visual brief. Its incorrect v01 image is an asset integrity exception—not a reason to rewrite its concept or claim the reader page is publishable.

Suggested drafting/review order follows the canonical sequence:

| Concept | Editorial focus and boundary |
|---|---|
| DNAI-113 AI agents and agentic systems | Define the system that pursues a goal through inputs, model-based decisions and actions. Distinguish an agentic application from an ordinary model call, a deterministic workflow and reinforcement-learning agents. |
| DNAI-114 Observe–reason–act feedback loop | Teach the recurring loop and feedback as the agent's control structure; avoid re-defining the whole agent architecture. |
| DNAI-115 Tool use and function calling | Explain how a model/application requests an external capability and how the application executes/returns results; distinguish the model's proposal from trusted execution. |
| DNAI-116 Planning and task decomposition | Explain breaking a goal into steps and adapting a plan; distinguish adaptive planning from fixed workflow orchestration. |
| DNAI-117 State, context and memory | Explain task state and information retained/retrieved across steps or interactions; distinguish persistent application memory from DNAI-102's model context window. |
| DNAI-118 Workflows, orchestration and automation | Coordinate steps, triggers, dependencies and execution; distinguish predefined workflow orchestration from agent planning and from data pipelines. |
| DNAI-119 Multi-agent systems | Explain multiple interacting agents, role/coordination patterns and added failure/communication complexity; avoid implying that multiple agents always improve performance. |
| DNAI-120 MCP and tool connections | Introduce MCP as a protocol for connecting AI clients and tool/data providers; preserve broader tool integration concepts from DNAI-115 and avoid presenting one protocol as universal. |
| DNAI-121 Permissions, sandboxes and human approval | Constrain capabilities and execution, isolate risk and require human approval for consequential actions; build on DNAI-026 identity/access without repeating authentication fundamentals. |
| DNAI-122 Agent evaluation, reliability and failure recovery | Evaluate end-to-end task outcomes, tool/action correctness, control, robustness and recovery; distinguish agent evaluation from model-only or generative-output evaluation. |

**Part 8 integration checks:**
- Human goal and interaction (112) → agent system (113) → loop (114) → tools (115) → planning (116) → state (117) → workflow coordination (118) → multi-agent patterns (119) → connection protocol (120) → permissions/approval (121) → evaluation/recovery (122).
- Explain that these are distinct building blocks, not a mandatory architecture stack or recipe for every AI application.
- Add examples that are realistic and varied; avoid using one agent scenario to force every concept into identical composition.
- Make human control and safety visible throughout; DNAI-121 is a focused control topic, not the first time the book mentions risk.
- Review the entire Part against DNAI-111 and DNAI-112, DNAI-043, DNAI-022, DNAI-026, DNAI-080, DNAI-102, DNAI-115/120 and DNAI-118 boundaries.
- Draft the Part 8 overview only when the sequence and scope are stable; draft the recap after the concept content passes review.
- Present an author checkpoint for the full Part 8 concept set and both Part pages.

**Exit gate:** DNAI-112–122 teaching content and visual briefs have author-approved editorial status (preserve DNAI-112's existing approval); Part 8 overview/recap accepted; sequence, boundaries and hand-off to Part 9 reviewed. Image approval/publication is tracked separately.

### Stage C — Part 9 authoring and closure (DNAI-123–132)

**Objective:** Teach the disciplines and practical controls that make data and AI systems trustworthy, without reducing trust to a final checklist or conflating adjacent topics.

| Concept | Editorial focus and boundary |
|---|---|
| DNAI-123 Security and threat modelling | Assets, threats, attack surfaces, controls and systematic threat analysis; distinguish security from privacy and AI safety. |
| DNAI-124 Privacy, consent and data minimisation | Purpose, appropriate collection/use, consent where applicable, minimisation, retention and individual safeguards; privacy is not all of data ethics or security. |
| DNAI-125 AI governance | Roles, accountability, policy, oversight and lifecycle decision rights for AI; distinguish governance from concrete risk analysis and external regulation. |
| DNAI-126 Fairness and bias | Affected groups, unequal outcomes, context, measurement and mitigation; distinguish societal/model fairness from Part 5 statistical bias/confounding. |
| DNAI-127 Transparency, interpretability and explainability | What can be made visible or explained to whom, for what purpose and with what limitations; do not imply all models can be fully explained or one explanation suits every audience. |
| DNAI-128 Provenance, auditability and reproducibility | Evidence to trace and reconstruct results and decisions across data, models, prompts, code, configurations and context; distinguish from operational data lineage (DNAI-052). |
| DNAI-129 Robustness, reliability and resilience | Performance under variation, failure, disruption and recovery; distinguish system reliability/resilience from safety and security. |
| DNAI-130 AI safety, misuse and human oversight | Prevent or reduce harmful behaviour and misuse, maintain appropriate oversight and escalation; distinguish safety from general service reliability and regulatory compliance. |
| DNAI-131 AI risk assessment and controls | Identify, analyse, prioritise, mitigate, assign ownership and monitor residual risks; distinguish controls/risk management from governance roles and compliance obligations. |
| DNAI-132 AI regulation and compliance | External legal/standards obligations and organisational compliance, with jurisdiction/time sensitivity carefully qualified; avoid presenting a single universal global regime or giving legal advice as a concept lesson. |

**Part 9 integration checks:**
- Security → privacy → governance → fairness → transparency → traceability → resilience → safety/oversight → risk/control → regulation/compliance forms a useful journey from system threats and affected people to accountable operation and external obligations. Revisit order only if the authored content demonstrates a stronger dependency.
- Make clear that these are connected lenses and controls, not a linear sequence that must be completed before any AI system can be used.
- Show how the Part consolidates earlier design responsibilities: data stewardship/products (Part 4), evidence/bias (Part 5), model risks/evaluation (Part 6), generative limitations/operations (Part 7), agent permissions/recovery (Part 8).
- Avoid duplicate generic “trustworthy AI” summaries on every page. Each concept owns one central responsibility and links to neighbours.
- Draft Part 9 overview and recap only after all ten concept teaching responsibilities are stable and reviewed.
- Present an author checkpoint for the complete Part 9 sequence and both Part pages.

**Exit gate:** DNAI-123–132 teaching content and visual briefs author-approved; Part 9 overview/recap accepted; boundaries, examples, qualifications and whole-Part synthesis reviewed.

## 4. Whole-book integration after Part 9

After Parts 7–9 close, conduct the architecture's planned full integration (editorial Pass 15 / Readiness Pass 21 scope) before claiming the book is editorially complete.

Checklist:
- All 132 canonical IDs have one current blueprint and a clear teaching responsibility.
- Every Part has an author-approved overview and recap; all 18 Part pages exist and are indexed.
- Prerequisites are classified as essential vs helpful context; no hidden dependency on a later topic.
- Previous/next links, Part membership, title, concept ID, TOC and reader-page paths agree.
- Boundaries and examples avoid repetition and contradictions; terminology is stable or intentionally qualified.
- Part transitions explain why the next learning stage follows.
- Responsible collection/use, security, privacy, fairness, human control and accountability are present throughout, with Part 9 providing synthesis rather than first introduction.
- Emerging technology and regulatory claims are durable, dated or appropriately qualified; provider-specific prices and rapidly changing examples are not treated as timeless facts.
- Companion reader pages and visual briefs are checked against approved teaching content; visual production/publication statuses remain separate.
- Current repository links, image paths, status metadata, register counts and reader navigation are validated; historical snapshots are explicitly dated.

**Editorial completion definition:** all nine Parts and all 132 concept blueprints have author-approved teaching content and visual briefs, the 18 Part pages are author-approved, and the whole-book learning journey and boundaries pass integration review. This does not imply all artwork is generated, approved, selected, or all reader pages published.

## 5. Work management, checkpoints and change control

- Use a **Part-level author checkpoint** for Part 7 close-out, Part 8 completion and Part 9 completion. For dense batches, the author may choose concept-level or smaller checkpoints.
- Submit review material as a complete connected sequence, not isolated polished pages; include neighbouring concepts and relevant architecture boundary contracts.
- Maintain a short issue log: issue, affected concept(s), severity (must-fix / clarity / optional), suggested change and author decision.
- Do not mark author approval, visual approval, reader-page publication or production release based on AI review alone.
- Preserve prior accepted teaching text and artwork; version or record substantive revisions without destroying history.
- Complete editorial work in parallel with visual-system evaluation where authorised; image generation must not become a dependency for drafting the remaining concepts.
- No new topic or concept count change is authorised by this planning pass. If a real gap appears during authoring, record evidence and request an architecture decision rather than silently adding a page.
- The roadmap remains the sole current status source; architecture owns sequence; topic blueprints own teaching responsibility/prerequisites; Part pages own synthesis; the Project Bible and production plan own visual standards/gates; `pilot/` remains historical evidence.

## 6. Risk register

| Risk | Prevention / response |
|---|---|
| Part 7 drafts are treated as accepted | Explicit integrated author checkpoint; preserve DNAI-111 approval only. |
| Part 8 becomes a catalogue of agent frameworks/protocols | Teach durable mechanisms and boundaries; keep MCP as one protocol example. |
| Agent concepts repeat one another | Use the sequence and boundary contracts above; review 113–122 as a connected system. |
| Part 9 becomes an abstract principles list | Each page needs a practical mechanism, affected party, example, limit or decision/control. |
| Trust is introduced too late | Add context-specific security/privacy/fairness/control reminders earlier; Part 9 consolidates. |
| Prerequisites block beginners | Classify essential vs helpful; use short refreshers and links rather than hard gates. |
| Authoring waits for image generation | Keep editorial and visual production separate; continue blueprints and Part pages. |
| Status drift across repository | Update Roadmap and handoff at every accepted checkpoint; verify canonical IDs, paths and statuses. |
| Count-driven padding or premature scope growth | Keep 132 as canonical inventory; add/split/merge only with evidence and author decision. |
| Time-sensitive claims age poorly | Prefer durable mechanisms; date/qualify changing regulation, provider examples and protocol ecosystem claims. |

## 7. Repository and source-of-truth audit

The current repository layout is adequate; no new folder, dashboard, template or tracking system is required. Use existing topic blueprint files, Part pages, Roadmap, architecture and pass reports.

The next editorial steps are already described in the Roadmap's legacy Part completion sequence (Pass 12–14). This Readiness Pass 05 adds a clearer completion plan and exit gates; it does not renumber or replace those historical authoring records.

## 8. Pass 05 completion and next checkpoint

**Pass 05 is complete as a planning and dependency audit.** The plan, exit gates, risk register and author checkpoints are established. No concept content was drafted, approved or published in this pass.

**Next:** Whole-Book Readiness Pass 06 — Part 7 completion and author-review checkpoint. Review DNAI-103–110 and the Part 7 overview/recap as one integrated batch, preserve DNAI-111's approval, record author decisions and stop at the checkpoint. Do not proceed into Part 8 authoring until Part 7 review/approval is resolved or the author explicitly chooses a parallel workflow.

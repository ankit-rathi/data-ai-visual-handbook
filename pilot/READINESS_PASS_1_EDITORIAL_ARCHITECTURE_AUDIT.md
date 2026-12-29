# Readiness Programme — Pass 1: Editorial Architecture Audit

**Project:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi  
**Date:** 28 December 2026  
**Branch:** `main`  
**Baseline commit:** `277e659fc1bddacff748dea8df9d563b106a9f27`  
**Status:** Complete — architecture retained; two documentation clarifications integrated

## 1. Purpose and scope

This pass evaluates the 132-concept, nine-Part learning architecture as a connected beginner learning journey. It tests the overall progression, prerequisites and mathematical foundations, concept boundaries, coverage, Part hand-offs, pacing and the distinction between the canonical contents map and supporting editorial evidence.

It also includes the recurring repository audit: findability, source-of-truth clarity, structural simplicity, status integrity and navigation.

This is an architecture-level review. It is not the detailed teaching-quality review of all 112 existing topic blueprints, a technical source audit, a visual-note review or approval of the 20 blueprints not yet authored.

## 2. Evidence reviewed

- Complete `KNOWLEDGE_ARCHITECTURE.md`, including all 132 concept titles, nine Part groupings, mathematics foundations, scope contracts, coverage decisions, hand-offs and pacing guidance.
- Repository inventory confirming topic files DNAI-001–112 and the 132-concept architecture.
- Part overview/recap pages currently present for Parts 1–7, including approved Parts 1–6 and draft Part 7 pages.
- Existing cumulative VCA-04 findings and the Pass 0 repository baseline.
- Current Roadmap, README, Project Bible and Part index as source-of-truth and status context.

Parts 8 and 9 have not yet had their overview/recap pages completed. Their architecture was reviewed from the canonical map and existing scope contracts; their future synthesis pages remain a later validation opportunity.

## 3. Overall architecture finding

The nine-Part progression is coherent and should be retained:

1. **Understanding the world and data** — move from reality, events and observation to representation, information, context, knowledge and shared meaning.
2. **Understanding computers and software** — explain how digital systems encode, store and process representations.
3. **Working with data** — apply computing mechanisms to data storage, modelling, movement, transformation, processing, testing and operation.
4. **Organising data** — move from individual systems to organisational ownership, products, contracts, discovery, quality, lineage and governance.
5. **Learning from data** — establish analytics, measurement, mathematics, probability, statistics, causal reasoning, forecasting and decision analysis.
6. **Machine learning** — frame learning tasks, understand learning approaches, train models, evaluate generalisation and operate predictive systems.
7. **Generative AI** — explain neural networks, sequence models, generation, retrieval, limitations, evaluation, inference and generative-system operation.
8. **Agents and AI applications** — move from model capability to human interaction, tool use, planning, state, orchestration, autonomy and controls.
9. **Trustworthy data and AI** — bring together security, privacy, governance, fairness, transparency, provenance, robustness, safety, risk and compliance.

The transitions are conceptually justified. The book progresses from the world and its representations to systems that process them, organisational use, evidence, learning systems, generative systems, applications and the responsibilities created by their use.

**Decision:** No Part reorder, split, merge, addition or removal is justified by the evidence reviewed in this pass.

## 4. Prerequisites and mathematical foundations

The four explicit mathematical foundation concepts in Part 5 are a necessary improvement for a beginner-facing book:

- Mathematical thinking, algebra and notation.
- Functions, graphs and change.
- Vectors and matrices.
- Calculus, gradients and optimisation.

They establish language and mental models that probability, statistics and machine learning can subsequently use. Their placement before probability and the later ML sequence is reasonable.

The architecture correctly distinguishes mathematical vectors and matrices (DNAI-063) from learned vector representations and embeddings (DNAI-091). The latter should apply the former rather than repeat linear algebra instruction.

**Watchpoint for Pass 2:** verify that DNAI-061–64 contain enough accessible explanation for the later concepts that rely on them. In particular, check that probability, distributions, sampling, estimation, regression, optimisation and embeddings do not assume unintroduced notation or operations. Do not expand the mathematics pages merely to teach formal derivations that the later material does not require.

## 5. Coverage and concept-boundary findings

The architecture already records useful distinctions. This pass confirms the need to preserve the following boundaries during blueprint review:

- Observation and measurement versus formal data types, values and units.
- Data versus its representation, formats and encoding.
- Information versus context and meaning.
- Structured content, metadata, schemas and semantics.
- Data quality versus data observability.
- Data lineage versus broader AI provenance and reproducibility.
- Statistical bias/confounding versus fairness and societal/model bias.
- Predictive model evaluation versus generative output evaluation versus end-to-end agent evaluation.
- Data-system operations versus predictive-model operations versus generative-system operations.
- Model context windows versus application/agent state and persistent memory.
- Tool use/function calling versus MCP as one connection protocol.
- Agent planning versus workflow orchestration.
- Human-centred AI application design versus agent architecture.
- AI governance, risk controls and external regulation/compliance.

### Cross-cutting responsibilities

No additional standalone concepts are recommended for these areas:

- **Data ethics and responsible use:** integrate into stewardship, privacy, fairness, AI governance and risk controls.
- **Data-product consumer value:** make the consumer's problem, usefulness, fitness for purpose, discoverability, usability, trust and adoption explicit in Data Products, with supporting links to quality, contracts and observability.
- **Security and privacy by design:** show them as considerations throughout system design and operation, while Part 9 teaches the deeper disciplines.
- **Human control and calibrated trust:** address them in human-centred applications, permissions/human approval, AI safety and oversight, and governance as appropriate.

The architecture's existing decisions to add DNAI-111 (generative AI system operations) and DNAI-112 (human-centred AI applications) remain justified. They address distinct teaching responsibilities rather than adding pages for fashionable terminology.

## 6. Part 8 and Part 9 assessment

### Part 8 — Agents and AI applications

The sequence from human-centred interaction to agents, feedback loops, tools, planning, state, workflows, multi-agent systems, MCP, permissions and evaluation is defensible.

The placement of DNAI-112 before DNAI-113 is useful: the reader first considers the human/application relationship, then the autonomous system architecture. The sequence should not imply that every AI application is an agent or that every agent needs multiple agents, MCP or a particular orchestration framework.

DNAI-114's observe–reason–act loop is a useful mental model, but should be presented as a common abstraction rather than a universal implementation sequence. Tool use, planning, memory and workflow orchestration should remain distinct responsibilities.

### Part 9 — Trustworthy data and AI

The sequence from security and privacy through governance, fairness, explainability, provenance, robustness, safety, risk and regulation is coherent as a final synthesis of trust responsibilities.

One watchpoint: Part 9 must not imply that trustworthiness can be postponed until a final stage. Security, privacy, fairness, human oversight and accountability should appear as design considerations in earlier Parts; Part 9 consolidates and deepens them.

The Part 9 title is retained. Its visual series label remains subject to the Project Bible's explicit confirmation gate; no label is invented in this pass.

## 7. Pacing and concept count

The Parts do not need equal numbers of concepts. Engineering, mathematical/statistical, ML and generative AI sections naturally carry different levels of technical density. The current architecture appropriately avoids adding filler to Parts 8 or 9 merely to balance counts.

The 132 concepts remain a planning inventory, not a fixed page quota. Any future merge, split or removal must be justified by the detailed teaching responsibilities and actual visual-page constraints, not by page-count targets.

## 8. Repository usability and documentation findings

### R1 — Historical statement in the canonical architecture is stale

The architecture's Pass 5 note says detailed topic blueprints currently exist only through DNAI-017. The live repository now contains DNAI-001–112. This historical statement can mislead anyone treating the contents map as current guidance.

**Action:** Reworded it as a historical explanation of the earlier audit, with an explicit pointer to the current blueprint inventory and Roadmap.

### R2 — Architecture status wording needs to reflect the completed structural review

The closing status said the learning map had not been exhaustively audited. That was accurate before this programme pass but is now ambiguous.

**Action:** Updated it to say the architecture has passed a structural review, while detailed teaching blueprints, visual notes and reader pages remain subject to their own audits.

### R3 — Source-of-truth structure remains appropriate

The architecture is the single contents map. The Roadmap owns current progress. Topic files own detailed teaching responsibilities. The Part pages explain and synthesise the journey. The historical audit records preserve evidence.

**Decision:** No new folder, dashboard, index or template is warranted. The existing structure is adequate and easier to maintain than a parallel project-management system.

## 9. Changes made

1. Clarified the historical nature of the old Pass 5 blueprint-availability statement.
2. Updated the architecture's closing status to distinguish structural review from detailed topic, visual and reader-page audits.
3. Created this Pass 1 completion record.
4. Updated the Roadmap to record completion and identify Pass 2 as the next readiness-programme activity.

No concept was added, removed, renamed or reordered. No approved topic text, artwork or reader page was changed.

## 10. Open watchpoints for later passes

- Pass 2 must inspect the actual teaching blueprints, including the remaining DNAI-113–132 drafts when authored, for hidden prerequisite gaps and duplicated explanation.
- Part 8 and Part 9 overview/recap pages must test whether the architecture's transitions are understandable to readers.
- Verify the mathematical foundations against the actual later use of notation and concepts.
- Confirm the Part 9 visual series label before visual production.
- Continue cross-cutting security, privacy, fairness, responsible use and human oversight without creating redundant concept pages.
- Visual independence and companion-text complementarity are assessed formally in the dedicated visual-storytelling and production passes.

## 11. Completion decision

**Pass 1 is complete.** The 132-concept, nine-Part architecture is retained. The current evidence does not justify structural reorganisation. Two documentation clarifications were integrated to keep the canonical map accurate and useful.

This is an architecture-level approval for the next stage of the readiness programme, not final approval of every individual blueprint or the complete book.

**Next:** Readiness Programme Pass 2 — concept-level teaching quality audit. Review the 112 existing blueprints in coherent batches, then apply the same standards to DNAI-113–132 as those topics are authored. Include the recurring repository usability audit.

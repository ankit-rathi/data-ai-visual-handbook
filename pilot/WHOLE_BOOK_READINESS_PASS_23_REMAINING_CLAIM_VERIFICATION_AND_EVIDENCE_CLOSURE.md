# Whole-Book Readiness Pass 23 — Remaining Claim Verification and Evidence Closure (DNAI-001–132)

**Date:** 30 December 2026  
**Repository:** https://github.com/ankit-rathi/data-ai-visual-handbook  
**Scope:** Close the remaining source/evidence-readiness audit after Passes 16, 20 and 21; re-establish primary-source anchors; classify claim families and unresolved verification; define defensible evidence closure without implying a sentence-level fact-check.  
**Status:** Pass 23 audit/report completed. The manuscript's external claim verification is **not certified complete**; the evidence-readiness inventory and closure criteria are reconciled.

## 1. Executive finding

The whole-book audit trail now has a clear evidence closure decision: **the source-readiness audit can be closed as an inventory and control review, but the manuscript's exact claim-to-source verification remains an open editorial release gate.** This distinction is necessary because the repo contains 132 approved concept blueprints, but not a consistent, claim-level source ledger mapping every factual, quantitative, legal, versioned or empirical assertion to a source that directly supports its exact wording.

Pass 16 identified this gap; Pass 20 carried it as G2; Pass 21 routed the author clarification decisions; Pass 22 was planned for high-risk claim extraction but is not present as a committed report in the live tree. Pass 23 does not silently mark Pass 22 complete or treat its intended coverage as evidence. It records the current evidence closure and primary-source anchors, with the remaining work accurately scoped.

## 2. Audit basis and direct blueprint checks

Re-fetched the live recursive Git tree (SHA `8db418371bba35a5cca9879e5cba35536b21f0f2`, 305 entries, not truncated), current Project Bible, Knowledge Architecture, Roadmap, Context Handoff, Pass 21 decision register, and selected live concept blueprints. Directly checked the central definitions and boundary/caveat language in DNAI-001, 018, 021, 028, 035, 054, 071, 081, 092 and 123. These examples show generally bounded, concept-led teaching, not proof of every sentence in all 132 topics.

Examples of defensible wording already present:
- DNAI-001 distinguishes world/reality, events and partial observations and warns that observations may be incomplete or biased.
- DNAI-018 describes an algorithm as a finite procedure and keeps correctness/efficiency distinct from computer speed.
- DNAI-021 defines networks, internet and protocols at conceptual level and distinguishes the Web from the Internet.
- DNAI-028 distinguishes the database (organised data) from DBMS software and qualifies capabilities by system/configuration.
- DNAI-035 explains ETL/ELT transformation placement while explicitly rejecting universal superiority and allowing mixed patterns.
- DNAI-054 separates operational data signals from lineage/dependency context and distinguishes alert/detection from root cause.
- DNAI-071 separates association, regression and causal effect, noting design/assumptions and confounding.
- DNAI-081 describes train/validation/test roles and warns that test-set reuse, time/group splitting and leakage compromise independence.
- DNAI-092 distinguishes task metrics from calibration and avoids individual-level probability guarantees.
- DNAI-123 treats threat modelling as a useful abstraction, not an exhaustive checklist.

These are content-level observations from the selected blueprints, not external verification certificates.

## 3. Evidence closure matrix by claim family

| Claim family / concept coverage | Evidence basis / preferred primary source | Closure disposition |
|---|---|---|
| Reality, observation, measurement, data/information, types/units, representation, encoding, schemas, algorithms and computing foundations (DNAI-001–026) | Stable concepts; authoritative standards, protocol specifications, established textbooks and official technical documentation where claims are implementation-specific | Conceptual definitions generally low volatility; exact terminology, unit conventions, protocol behaviour and examples still require per-claim matching where normative or numeric |
| Files, databases, modelling, SQL, ingestion/transformation, ETL/ELT, batch/stream/CDC, orchestration, warehouses/lakes, testing and operations (DNAI-027–043) | ISO/IEC SQL/database standards; vendor-neutral architecture references; protocol and platform documentation; source-system specifications for CDC/stream semantics | Avoid universal feature guarantees across DBMS/platforms. Implementation examples/version claims are version-sensitive. ETL/ELT are patterns, not mutually exclusive product categories |
| Architecture, domains, products, Mesh/Fabric, contracts, catalogues, lineage, quality, observability, MDM, retention, stewardship/governance (DNAI-044–057) | Current primary vendor-neutral specifications and organizational definitions; platform documentation only for named implementation behaviour | Terms with overlapping industry usage need explicit local definitions. Mesh/Fabric and “observability” are not universal standardized product taxonomies; source claims should be framed as patterns/practices, not settled universal definitions |
| Analytics, metrics, maths, probability, distributions, sampling, estimation, tests, causal reasoning, experiments, bias, forecasting, decisions (DNAI-058–075) | Established statistical/causal-inference textbooks, peer-reviewed methods, official statistical agency guidance; exact theorem/assumption sources for quantitative statements | High sensitivity to assumptions, sample design, estimand, multiple testing, dependence, uncertainty and time horizon. A concept definition may be stable; numeric claims, rules of thumb and causal conclusions need exact evidence and scope |
| AI/ML framing, learning paradigms, splits, objectives, training, generalisation, regularisation, leakage, shift/drift, model families, embeddings, evaluation/calibration, deployment (DNAI-076–093) | Peer-reviewed research, standard ML textbooks, official framework/documentation for named tools, and empirical benchmark papers with dataset/model/version details | General definitions can be sourced from textbooks; empirical performance, “best” method, benchmark, calibration, drift detection and deployment claims need specific evidence and date/version. Never imply held-out performance guarantees real-world generalisation |
| Neural/sequence models, tokens, language models, attention, transformers, foundation models, pretraining, fine-tuning/alignment, context, prompting, decoding, retrieval, vector search, RAG, limitations, evaluation, inference/cost, deployment and human interaction (DNAI-094–112) | Model/provider technical papers and docs for exact model claims; original research papers; current protocol/implementation specs; OWASP/NIST for risk patterns; primary benchmark/method papers | Highly version-sensitive. Parameter sizes, context limits, token behavior, cost, benchmark rank, model capability, decoding effects and “alignment” claims require model/version/date and evaluation context. General RAG/retrieval claims must retain lexical/metadata/hybrid alternatives and avoid guarantee language |
| Agents, loops, tools, planning, state/memory, orchestration, multi-agent, MCP, permissions, evaluation/recovery (DNAI-113–122) | Protocol specs (MCP), official tool/API docs, peer-reviewed or primary technical reports, OWASP/CERT-IN security guidance and empirical agent evaluations | Version and transport specific; protocol support is not a security guarantee. Agent capability and reliability are empirical. Permission/approval claims should describe enforcement outside model reasoning and state implementation requirements, not assert that a framework inherently protects actions |
| Security, privacy, governance, fairness, explainability, provenance, robustness, safety, risk and regulation (DNAI-123–132) | NIST AI RMF and GenAI Profile; ISO/IEC 42001; OWASP LLM/agent security; UNESCO/OECD recommendations; CERT-In guidance; official India DPDP Act/Rules; official consolidated EU AI Act and regulator guidance | Scope-sensitive. Separate voluntary frameworks/standards/recommendations from binding law. State jurisdiction, actor, use, system classification, version and effective date. Fairness, transparency, safety and robustness are context-dependent goals/measurements, not absolute guarantees. Legal/compliance statements require legal review |

## 4. Primary-source anchors reviewed for the evidence workflow

The following are high-quality starting points, not blanket citations for every blueprint sentence:

1. **NIST AI RMF 1.0** — https://www.nist.gov/itl/ai-risk-management-framework  
   Voluntary risk-management framework, lifecycle/context-based. NIST's live page states that AI RMF 1.0 is being revised; cite the version and check current status at manuscript freeze. Reference: NIST AI 100-1 (2023), https://doi.org/10.6028/NIST.AI.100-1
2. **NIST Generative AI Profile** — https://doi.org/10.6028/NIST.AI.600-1  
   NIST AI 600-1 (26 July 2024); risk profile and suggested actions, not universal safety/compliance guarantee.
3. **EU AI Act consolidated official text** — https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng  
   Legal statements must match current consolidated text, applicable actor/system/use, classification and staged application. Verify effective dates at the time of publication; don't reuse an old timeline uncritically.
4. **India Digital Personal Data Protection Act, 2023** — official MeitY / Gazette text: https://www.meity.gov.in/data-protection-framework  
   Distinguish Act provisions, notified Rules, commencement and phased effective dates; avoid saying every provision is currently applicable without checking commencement notifications and scope.
5. **ISO/IEC 42001:2023** — https://www.iso.org/standard/81230.html  
   AI management system standard; not itself a statute and certification alone does not prove an AI system safe, fair or legally compliant.
6. **UNESCO Recommendation on the Ethics of AI** — https://www.unesco.org/en/artificial-intelligence/recommendation-ethics  
   Ethical/human-rights guidance; distinguish recommendation from enforceable local law.
7. **OWASP LLM Application Security Top 10** — https://owasp.org/www-project-top-10-for-large-language-model-applications/  
   Security risk taxonomy and practical guidance; not exhaustive coverage or a guarantee of secure deployment.
8. **OWASP Agent Security guidance** — https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html  
   Least privilege, external authorization, tool/output validation, approval binding and audit controls; recommendations should be presented as design controls, not intrinsic model properties.
9. **MCP specification and authorization docs** — https://modelcontextprotocol.io/specification/ and https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization  
   Cite exact protocol version, transport and optional/required feature. MCP enables integration; it does not itself certify connected tools, server trust or application security.
10. **RFC 9110 HTTP Semantics** — https://www.rfc-editor.org/rfc/rfc9110  
    Normative basis for HTTP's stateless application-level request/response semantics; avoid extrapolating protocol guarantees to implementation internals.
11. **RFC 1122 Internet Host Requirements** — https://www.rfc-editor.org/rfc/rfc1122  
    Primary protocol basis for TCP/UDP layer-level descriptions; exact modern protocol claims may need newer RFCs.
12. **NIST SP 800-190 Container Security Guide** — https://doi.org/10.6028/NIST.SP.800-190  
    Containers as OS-level virtualization/application packaging, plus security risks; does not imply containers are a complete VM-equivalent isolation boundary.
13. **NIST SP 800-209 Storage Infrastructure Security** — https://doi.org/10.6028/NIST.SP.800-209  
    Database/storage and infrastructure security context; not a generic DBMS feature promise.
14. **OECD Due Diligence Guidance for Responsible AI** — https://www.oecd.org/en/publications/oecd-due-diligence-guidance-for-responsible-ai_41671712-en.html  
    Responsible-AI due diligence and lifecycle practice; guidance must be distinguished from statutory requirements.
15. **CERT-In AI Security Auditing Guidelines (2026)** — https://www.cert-in.org.in/  
    India-focused security audit guidance; confirm exact publication, version and applicability before manuscript citation.

## 5. Required claim ledger statuses

Use one controlled status per exact claim:
- **VERIFIED** — source directly supports the precise statement, with claim scope and context recorded.
- **SUPPORTED_WITH_SCOPE** — supported after explicit limitation (jurisdiction, version, role, use case, assumptions or timeframe).
- **NEEDS_QUALIFICATION** — current wording is broader, more absolute or less precise than the evidence.
- **VERSION_SENSITIVE** — tied to model, provider, protocol, benchmark, pricing, software release or date.
- **SOURCE_MISSING** — no suitable source yet.
- **CONFLICT_OR_UNCLEAR** — sources conflict or claim is too underspecified to adjudicate.
- **SME_OR_LEGAL_REVIEW** — technically/legally consequential wording needs qualified review.
- **AUTHOR_DECISION_REQUIRED** — proposed wording changes affect approved teaching; do not edit without author approval.

No claim may be marked VERIFIED merely because an authoritative source discusses the same subject. Record the exact claim, exact supporting passage/section/page, URL, version/date, scope, counterevidence, reviewer and editorial disposition.

## 6. Remaining evidence work / release blockers

- Extract each precise factual, quantitative, normative, legal, empirical, model/version and implementation claim from all 132 approved blueprints and all companion reader pages; assign claim IDs and source records.
- Match sources to exact claims rather than topic names; record direct support, scope and conflicting evidence.
- Verify statistical/causal examples and numbers against assumptions and reproducible calculations.
- Review every legal, regulatory, standard, privacy/security and compliance statement for jurisdiction, role, classification, effective date and whether the source is binding or advisory.
- Freeze and recheck versioned GenAI/agent/MCP/model/benchmark/cost statements near publication.
- Obtain author disposition for any meaning-changing edit and qualified legal/SME review for consequential claims.
- Add bibliography/source notes to companion text where helpful; keep visual pages uncluttered.
- Re-run source checks at manuscript freeze; establish review dates for fast-changing claims.

## 7. Changes and boundaries

- Added this Pass 23 evidence closure report and updated the live Roadmap and Context Handoff.
- No concept architecture, approved teaching text, examples, prerequisites, visual briefs, Part pages, artwork, selected assets, author approval or reader-page publication status changed.
- No image generated, edited or released.
- This is a **source/evidence audit closure record**, not a claim-by-claim external fact-check, legal opinion, technical certification, copy-edit, proof, image QA, print proof or beginner validation.

## 8. Outcome

**Pass 23 complete as an evidence-readiness closure audit.** The book's evidence risk inventory and source policy are now consolidated and current primary-source anchors recorded. The manuscript remains **not fact-check-complete or publication-ready on evidence grounds** until the claim ledger is populated and exact claims are independently matched, reviewed and resolved.

**Next action:** execute claim-by-claim source matching in a controlled ledger, prioritising DNAI-123–132 and fast-changing DNAI-094–122, then statistical/empirical DNAI-061–093, then stable technical claims; preserve author approval and legal/SME review gates.

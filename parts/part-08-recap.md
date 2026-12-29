# Part 8 — Agents and AI Applications

## A bounded system pursuing a goal

An AI agent is best understood as a system operating toward a task—not as a model alone. It observes available information, chooses a next step, may invoke a tool, receives a result, updates its state and decides whether to continue, revise, stop or hand off. The loop is useful because real tasks unfold in changing conditions; it is risky because feedback may be incomplete and actions can have consequences.

Planning breaks a broad goal into steps and dependencies. Workflows and orchestration coordinate execution, often through predefined triggers and paths. They can include agent decisions, but adaptive planning and a defined workflow are not the same thing. Tool use is the mechanism for requesting an external operation; function calling describes a structured way to express such a request. MCP is one protocol approach to connecting clients and tool providers, not a synonym for all tool use and not a grant of permission.

State tracks the current task and progress. Context is information available for a decision. Memory may retain or retrieve information across steps or sessions. None is identical to the model's bounded context window, and persistence alone does not guarantee accurate recall or appropriate use.

Multiple agents can divide work, but more agents do not automatically mean better results. Coordination, reconciliation, privacy, cost and correlated mistakes all matter. The system needs a clear shared goal, bounded roles and a way to verify combined output.

## Distinctions worth keeping

| Do not confuse | Key difference |
|---|---|
| Model vs agent | A model produces predictions/outputs; an agentic application uses a decision process, state and actions to pursue a task |
| Observe–reason–act vs fixed workflow | A feedback loop adapts to results; a workflow coordinates defined steps, though it may contain AI decisions |
| Tool call vs tool execution | A model may propose a structured call; application policy validates and actually executes it |
| Tool use vs MCP | Tool use is a capability pattern; MCP is one protocol for standardised connections |
| Plan vs guarantee | A plan is a tentative route, subject to feasibility, new information and constraints |
| Context vs state vs memory | Information supplied for a step, current task records, and retained/retrieved information are related but distinct |
| More agents vs better outcome | Parallel roles can help but add coordination, cost and failure modes |
| Approval click vs meaningful oversight | A person needs context, authority, time and a real ability to refuse or intervene |
| Single response score vs agent evaluation | Agent tests must examine task outcome, steps, tool behaviour, constraints, failures and recovery |

## What good agentic design requires

A system needs a defined goal, narrow capabilities, valid inputs, trustworthy tool boundaries, state that is fit for purpose, explicit stop conditions and proportionate approval for consequential actions. Tests should include normal tasks, missing information, unavailable tools, conflicting results, retries, cancellations and unsafe requests. Evaluate task success alongside policy adherence, reliability, recovery, latency and cost. Production monitoring and governance remain necessary after evaluation.

A benchmark, simulation or successful demo cannot prove real-world reliability. Tools may fail or return untrusted information; memory may be stale; workflows may repeat side effects; agent loops may continue without progress. Build verification, limits, logs, rollback or recovery and clear human hand-offs.

## Ready for Part 9

Part 8 explains how AI applications can pursue tasks and take actions. Part 9 examines how data and AI systems should be protected, governed and assessed for privacy, fairness, security, safety and risk throughout their lifecycle.


---

**Editorial status:** Author-approved 29 December 2026 following explicit approval of Pass 07. This approval covers Part 8 teaching synthesis only; it does not release artwork generation or reader-page publication.

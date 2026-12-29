# Part 8 — Agents and AI Applications

## From an AI response to an AI system that takes steps

Part 7 introduced generative models and the systems that serve them. Part 8 asks what happens when an AI application goes further: it pursues a task across multiple steps, uses external capabilities, keeps track of progress and coordinates actions. The challenge is not simply making a model answer. It is designing a useful system that can act within a clear goal, capability boundary and human context.

## The questions this Part answers

- What makes an AI system agentic, and how does it differ from a model or a simple response interface?
- How does an agent observe a situation, choose a step, act and learn from the result?
- How can models use tools, functions and shared protocols to interact with other systems?
- How are broad goals decomposed into plans, and how do workflows coordinate execution?
- What information must an application retain as state, context or memory?
- When do multiple agents help, and what coordination problems do they create?
- How should permissions, execution environments and human approval constrain actions?
- How can an agent be evaluated across tasks, tools, failure conditions and recovery—not just a single generated answer?

## The route through Part 8

1. **Understand the agentic system:** DNAI-113 defines AI agents and agentic systems; DNAI-114 introduces the observe–reason–act feedback loop.
2. **Connect capability to action:** DNAI-115 explains tool use and function calling; DNAI-116 covers planning and task decomposition; DNAI-117 distinguishes application state, context and memory.
3. **Coordinate work:** DNAI-118 explains workflows, orchestration and automation; DNAI-119 considers systems with multiple cooperating agents; DNAI-120 introduces MCP and standardised tool connections.
4. **Constrain and evaluate:** DNAI-121 covers permissions, sandboxes and proportionate human approval; DNAI-122 evaluates task success, reliability and failure recovery.

## By the end

You should be able to explain why an agent is more than a language model making a response; trace a feedback loop; distinguish tools, protocols, plans, workflows and persistent state; recognise the trade-offs of multiple agents; and identify controls and tests needed before an AI system is trusted to take consequential steps.

Agents are not automatically autonomous, dependable or safe. Capability, authority and oversight are design choices. Part 9 follows by examining security, privacy, governance, fairness, safety and risk controls across data and AI systems.


---

**Editorial status:** Author-approved 29 December 2026 following explicit approval of Pass 07. This approval covers Part 8 teaching synthesis only; it does not release artwork generation or reader-page publication.

# DNAI-080 — Reinforcement Learning

## 1. Identity and place in the book
- **Part / position:** Part 6 — Machine Learning; fifth concept.
- **Slug:** reinforcement-learning
- **Required visual header label:** `MACHINE LEARNING • DNAI-080`.
- **Prerequisites:** DNAI-018 Algorithms; DNAI-065 Probability; DNAI-076 Artificial Intelligence, Machine Learning and Deep Learning.
- **Previous and next:** DNAI-079 → DNAI-080 → DNAI-081.

## 2. Teaching responsibility
- **Teaching shape:** Process / system.
- **Why this concept needs its own page:** Reinforcement learning differs from learning from labelled examples or discovering structure in a static dataset. It learns through actions and feedback over time.
- **Central idea:** Reinforcement learning studies how an agent can learn a policy for choosing actions by interacting with an environment and receiving rewards or penalties.
- **Beginner-friendly explanation:** An **agent** observes a situation (the state or observation available to it), chooses an **action**, and the **environment** changes in response. The agent receives feedback, often represented as a **reward**, and may observe a new situation. By repeating this interaction, it can learn a **policy**—a way of choosing actions—that aims to achieve higher cumulative reward over time. A reward is a designed signal that guides learning; it is not automatically the same as human wellbeing or the true goal.
- **Why it matters:** Some problems involve sequences of actions where an early choice affects later possibilities, such as robot movement, resource allocation or game playing.
- **Example:** A simulated warehouse robot learns routes by trying actions in a controlled environment. It receives positive feedback for reaching a destination efficiently and negative feedback for collisions or delays. The reward design and simulation quality strongly influence what it learns.
- **Limits / common confusion:** Reinforcement learning can require many interactions and careful environment design. A poorly designed reward can encourage unwanted behaviour. Learning in simulation may not transfer to the real world. Exploration can be costly or unsafe, so real-world systems need constraints and safeguards. Not every sequential decision problem requires reinforcement learning.
- **Remember:** Reinforcement learning improves action choices through interaction and feedback over time; the reward signal is only a proxy for what matters.

### Conceptual completeness check
- Identify agent, environment, state/observation, action, reward and policy.
- Explain the repeated interaction loop.
- Understand cumulative outcomes and delayed consequences at an intuitive level.
- Recognise reward design and safe exploration limits.
- Distinguish learning a policy from ordinary supervised prediction.

## 3. Boundaries and coherence
- **This page teaches:** The agent–environment interaction loop, reward feedback and policy learning.
- **It does not teach:** Deep reinforcement learning architectures, detailed Markov decision processes, planning algorithms or production agentic AI systems.
- **Earlier ideas:** Algorithms, probability and the broad ML map.
- **Later ideas:** DNAI-081 moves to how ML data is separated for development and evaluation; Part 8 later studies application agents and tool-using agentic systems.
- **Related boundaries:** DNAI-113 AI Agents and Agentic Systems describes AI applications that pursue tasks through reasoning and actions. Reinforcement-learning agent is a technical learning role interacting with an environment; an agentic application need not use reinforcement learning. Do not conflate the terms. DNAI-080 also differs from supervised learning: feedback is often evaluative and delayed, not a correct label for every action.
- **Sequence hand-off:** Having compared learning approaches, the reader now examines how data is separated so that model development and evaluation provide credible evidence.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** A repeated loop: agent observes → acts → environment changes → reward/feedback → agent updates its policy.
- **Main visual:** A small warehouse robot in a simple grid environment, with one action arrow, a changed environment state and a reward signal returning to the agent.
- **Reading path:** AGENT → ACTION → ENVIRONMENT → OUTCOME/REWARD → LEARNING → next action.
- **Essential labels:** AGENT; ENVIRONMENT; OBSERVATION; ACTION; REWARD; POLICY.
- **Takeaway:** The agent learns which actions work through repeated interaction and feedback.
- **Must show:** Feedback comes from interaction, and reward is a designed proxy.
- **Must not imply:** Reward equals human values, the agent always learns safely, or reinforcement learning is the same as agentic AI.
- **Omit:** Equations, Q-learning details, neural networks and agent frameworks.
- **Density:** One legible feedback loop with one concrete environment.

## 5. Companion reader page
Explain reward, policy, delayed consequences, exploration versus exploitation at an intuitive level, and why reward design and simulation matter. Distinguish reinforcement-learning agents from agentic AI applications. Link DNAI-076, DNAI-113 and DNAI-130.

## 6. Review and approval
- Teaching text: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Architecture and boundary review: Reviewed in the integrated Pass 9–10 Part 6 audit on 28 December 2026.
- Visual brief: Author-approved after integrated Pass 9–10 Part 6 review on 28 December 2026.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved after integrated Part 6 review. The Part 6 label is confirmed centrally as `MACHINE LEARNING • DNAI-080`; image generation remains subject to the separate book-wide production gates.

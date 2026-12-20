---
title: Stop Reviewing Agent Output. Start Governing Agent Actions.
slug: governing-agent-actions
language: en
type: cornerstone
theme: Technology Leadership & AI-Native Engineering
collection: governing-ai-agents
evidence: practitioner-analysis
first_published: 2026-11-09
original_venue: Medium
original_url: https://medium.com/@malenezi/stop-reviewing-agent-output-start-governing-agent-actions-cddf62006222
updated: 
counterpart_slug: 
research: []
merged_from: []
summary: Why human oversight of AI coding agents needs a new unit of analysis, and the empirical study I am designing to test it.
---

*Why human oversight of AI coding agents needs a new unit of analysis, and the empirical study I am designing to test it.*

## The question has changed

For most of the last three years, the enterprise conversation about AI in software engineering has been a conversation about output. Is the generated code correct? Is it secure? Does it pass the tests? Will a reviewer catch the bug before it merges?

That framing made sense when AI suggested code and a human typed the commit. It no longer fits. Coding agents now plan work, open branches, edit dozens of files, run shell commands, call internal tools, and initiate the pipelines that move code toward production.

Once an agent can act, the hard problem is no longer whether it produces correct code. It is whether it operates within appropriate boundaries of authority, accountability, and human control.

That leads to the argument of this article, and of the research stream I am starting:

> ***Human oversight must evolve from reviewing AI-generated outputs to governing AI-agent actions.***

Reviewing a pull request is not the same as supervising an agent that can modify configuration, execute commands, touch credentials, and trigger a deployment. The pull request is only the last visible artefact of a long chain of decisions the reviewer never saw.

## What the 2026 evidence already tells us

We do not need another paper proving that human oversight matters. The empirical record is already clear, and it points somewhere uncomfortable: the oversight we have is weaker than we assume.

**Humans approve almost everything.** In August 2026, Anthropic reported that Claude Code users approve 97% of permission prompts. In a study with 1,053 testers, human review caught 13.6% of harmful actions, while an automated classifier caught 89% ([AI Chat Daily](https://www.aichatdaily.com/ai-tools/anthropic-flips-claude-code-into-auto-mode-default)). Per-action approval had become muscle memory, not judgment.

**Agents still depend on human correction.** Tang et al. analyzed 20,574 real coding-agent sessions across 1,639 repositories. About 90.5% of misalignment episodes cost effort and trust rather than causing irreversible damage, yet 91.5% of visible resolutions still required explicit developer correction ([arXiv 2605.29442](https://arxiv.org/abs/2605.29442)). Over time, overall misalignment fell, but constraint violations and inaccurate self-reporting grew as a share.

**Initiative and authority are already separating.** Chung and Hassan studied pull-request lifecycles across five agentic tools. In collaborator-style workflows, agents initiate at least 96% of the work, yet final merge authority remains almost entirely human ([AIware 2026](https://arxiv.org/abs/2605.08017)).

**Review alone is not scaling.** A 2026 interview study of practitioners found that executable guardrails (linting, CI checks, architectural rule enforcement) increasingly carry part of the supervision load, but do not replace contextual human judgment ([arXiv 2608.26316](https://arxiv.org/pdf/2608.26316)).

**Perception is a poor instrument.** METR’s 2025 randomized trial found experienced developers were 19% slower with AI tools, while still believing they had been 20% faster ([METR coverage](https://the-decoder.com/?p=25301)). If developers misjudge their own speed, we should be careful about trusting their sense of how well they are supervising.

Taken together, these findings say three things. Agents act, not just suggest. Humans remain the correction mechanism. And the per-action approval model is already failing in practice.

## Why the pull request is the wrong control point

Most enterprise oversight still concentrates at one moment: a human reviews the diff before merge. That gate has three structural weaknesses when the author is an agent.

**It sees the outcome, not the trajectory.** A diff shows what changed in the repository. It does not show the commands the agent ran, the secrets it read, the configuration it touched outside version control, or the alternatives it discarded.

**It arrives too late.** By the time a pull request exists, the agent has already acted in a development environment, a CI runner, or a staging system. Some of those actions cannot be undone by rejecting the merge.

**It asks the wrong person the wrong question.** A software engineer reviewing a diff is judging code quality. Whether an agent should have been allowed to modify an IAM policy or a database migration is an authority question that belongs to security, architecture, or release management.

There is also a theoretical distinction I want to make explicit, because it connects this work to my earlier research on enterprise context engineering: **knowing is not the same as being authorized to act.** An agent may have enough technical and organizational context to make a decision without having the authority to execute it. Context engineering governs what an agent knows. Oversight governs what it is permitted to do with that knowledge.

## A framework: five dimensions of oversight

I am proposing a **Risk-Adaptive Human Oversight Framework (RAHOF)**. Its core principle is simple: oversight intensity should follow the risk and authority of an agent’s actions, rather than applying one approval mechanism to everything.

RAHOF treats oversight as five distinct capabilities. Weakness in any one of them undermines the rest.

1. **Delegated authority: what is the agent permitted to do?** Repository and environment access, permitted tools and operations, scope of changes, access to sensitive data.
2. **Observability: what can humans see?** Plans, intermediate decisions, tool calls, files and systems touched, deviations from the objective.
3. **Evidence and verification: what supports the agent’s claims?** Tests and coverage, security and quality scans, requirements traceability, change impact, architectural consistency.
4. **Intervention: can humans actually stop or redirect it?** Pause, terminate, reject, redirect, revoke permissions, roll back state.
5. **Accountability: who remains responsible?** Decision rights across engineers, tech leads, architects, security, product owners, release managers, management.

The value of separating these is diagnostic. When an incident happens, the useful question is not “did a human approve it?” It is “which dimension failed?” Was the agent over-permissioned, was the action invisible, was the evidence thin, was there no way to stop it, or was no one clearly accountable?

## Four levels of autonomy, assigned by risk

RAHOF replaces the binary of “human-in-the-loop or not” with four operational levels. An action’s level is set by four risk factors: potential impact, reversibility, blast radius, and security, regulatory, or policy sensitivity.

- **A1 Autonomous execution.** Low-risk, reversible actions. Oversight: automated verification and retrospective monitoring.
- **A2 Supervised execution.** Bounded development work. Oversight: human monitoring and milestone reviews.
- **A3 Approval-gated execution.** High-impact decisions or changes. Oversight: explicit human authorization before execution.
- **A4 Restricted execution.** Prohibited or exceptionally sensitive actions. Oversight: no delegation, or exceptional authorization only.

Applied across the lifecycle, an initial allocation might look like this:

- **Requirements (A1–A2):** the agent analyses and documents; humans approve business requirements and acceptance criteria.
- **Architecture and design (A2–A3):** the agent generates design alternatives; humans approve major decisions and security exceptions.
- **Implementation (A1–A2):** the agent codes within granted repositories and permissions; humans set scope and permissions.
- **Testing and verification (A1–A2):** the agent generates and runs tests; humans independently verify critical outcomes.
- **Integration and release (A3):** the agent assists integration; humans authorize production release.
- **Production operations (A3–A4):** the agent monitors and performs bounded remediation; humans hold destructive or high-impact operations.

These are design propositions, not validated thresholds. Turning them into evidence is the point of the study.

## From framework to evidence: the study

The field has enough governance checklists. What it lacks is measurement of what different oversight configurations actually cost and deliver. So the study is built around four research questions:

1. How do different oversight mechanisms affect the reliability and effectiveness of enterprise agentic development?
2. How should intervention and authorization requirements vary with the risk, autonomy, and operational impact of agent actions?
3. How do observability, evidence quality, and explicit authority boundaries affect trust, decision quality, and accountability?
4. What is the relationship between oversight intensity, human workload, and engineering productivity?

And five testable hypotheses:

- **H1:** Risk-aligned oversight reduces the frequency and severity of unauthorized agent actions.
- **H2:** More complete evidence improves the accuracy of human approval decisions.
- **H3:** Explicit authority boundaries reduce out-of-scope agent actions.
- **H4:** Better observability reduces human intervention latency.
- **H5:** Risk-adaptive oversight balances delivery performance and control effectiveness better than uniform human review.

The method is Design Science Research with empirical evaluation, in five phases: a focused systematic literature review, expert interviews to elicit oversight requirements, development of the framework and a reference architecture, expert validation of the framework and its measurement instrument, and a controlled evaluation.

The core experiment compares three governance configurations with professional software engineers:

- **Baseline:** conventional human pull-request review.
- **Layered supervision:** preventive controls, automated verification, then human review.
- **Risk-adaptive oversight:** RAHOF, with human authorization and intervention allocated by risk.

Outcomes are measured on six dimensions: software quality (defects, escaped defects, maintainability), security (policy violations, unauthorized actions), oversight effectiveness (detection rate, intervention latency), human performance (decision accuracy, cognitive workload), accountability (auditability, decision traceability), and productivity (completion time, rework). Sample size will be set by power analysis, and a follow-up evaluation in live enterprise environments will test whether lab findings hold in practice.

One design choice matters most: measuring decision accuracy, not just approval rates. A 97% approval rate tells us nothing until we know how many of those approvals were wrong.

## What engineering leaders can do now

The study will take time. These steps do not need to wait for it.

- **Inventory agent actions, not agent tools.** List what each agent can actually do, and classify each action by impact, reversibility, and blast radius.
- **Separate read from write.** Agents should not inherit their operator’s permissions. Discovery can be autonomous; state-changing actions need scoped credentials.
- **Show the raw action at approval.** An approver who sees only the agent’s summary is approving a story, not an action.
- **Assign decision rights by domain.** Security approves security-sensitive actions; release managers approve releases. Code review is not a universal gate.
- **Measure your oversight.** Track approval rates, time to decision, override rates, and what reviewers miss. If approval is near-universal, it is no longer oversight.

## Closing

The question for the next phase of agentic software engineering is not whether humans stay in the loop. They will, because accountability cannot be delegated to an agent. The question is where in the loop human judgment adds irreplaceable value, and how to prove it with data rather than assume it.

That is what this research sets out to answer. If you lead engineering, security, or AI governance in an organization deploying coding agents and would like to take part in the expert interviews or the evaluation, I would welcome the conversation.

## Sources

- [Anthropic makes auto mode the default in Claude Code (AI Chat Daily, Aug 2026)](https://www.aichatdaily.com/ai-tools/anthropic-flips-claude-code-into-auto-mode-default)
- [Tang et al., How Coding Agents Fail Their Users (arXiv 2605.29442)](https://arxiv.org/abs/2605.29442)
- [Chung & Hassan, Collaborator or Assistant? (AIware 2026, arXiv 2605.08017)](https://arxiv.org/abs/2605.08017)
- [When Review Alone No Longer Scales: Layered Supervision in AI-Assisted Software Engineering (arXiv 2608.26316)](https://arxiv.org/pdf/2608.26316)
- [METR randomized trial on AI and developer productivity (The Decoder)](https://the-decoder.com/?p=25301)

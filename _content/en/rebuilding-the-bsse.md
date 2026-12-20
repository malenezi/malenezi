---
title: From Code Producers to System Stewards: Rebuilding the BSSE for the Agentic AI Era
slug: rebuilding-the-bsse
language: en
type: essay
theme: Institutional & Human Capability
collection: evidence-and-verification
evidence: practitioner-analysis
first_published: 2026-08-30
original_venue: Medium
original_url: https://medium.com/@malenezi/from-code-producers-to-system-stewards-rebuilding-the-bsse-for-the-agentic-ai-era-ca846735978b
updated: 
counterpart_slug: 
research: []
merged_from: []
summary: Software engineering education should not become “AI education.” It should prepare graduates to engineer trustworthy systems when implementation is abundant, fast, partially autonomous — and still capable of being wrong.
---

*Software engineering education should not become “AI education.” It should prepare graduates to engineer trustworthy systems when implementation is abundant, fast, partially autonomous — and still capable of being wrong.*

For most of computing history, writing code was the expensive part.

A programmer translated a requirement into logic, then translated that logic into syntax, line by line. Software engineering education grew around that constraint. Students spent years learning to produce implementations, while requirements, architecture, testing, operations, and governance often appeared later in the degree — or in a single course.

Agentic AI changes the constraint.

A modern coding agent can inspect a repository, search across files, propose a plan, modify several components, run commands, interpret test failures, revise its work, and prepare a patch. It does not merely complete the next line. It can perform a bounded software-engineering task.

That does not make software engineering obsolete. It changes where the engineering value sits.

The graduate entering industry around 2030 may write less code personally while being accountable for far more code produced by people and machines. The central curriculum question is therefore no longer only, “Can this student build software?” It is also:

Can this student specify, supervise, verify, secure, integrate, and take responsibility for software produced with autonomous assistance?

That is a different educational target — and universities should start designing for it now.

## Adoption is rising faster than trust

The strongest case for curriculum change is not a speculative claim that AI will replace programmers. The evidence points to a subtler and more consequential transition: AI use is becoming normal while confidence in its output remains limited.

In the [2025 Stack Overflow Developer Survey](https://survey.stackoverflow.co/2025/ai), 84% of respondents said they were using or planning to use AI tools in development, and 51% of professional developers reported daily use. Yet only 33% trusted the accuracy of AI output, while 46% distrusted it. The most common frustration, reported by 66%, was that AI solutions were “almost right, but not quite”; 45% said debugging AI-generated code could take more time.

Those figures describe the emerging job with unusual clarity. Generation is easy to access. Verification is not.

The productivity evidence reinforces the point. In a controlled GitHub experiment, developers using Copilot completed a bounded JavaScript HTTP-server task [55.8% faster](https://github.blog/wp-content/uploads/2023/06/Sea-Change-in-Software-Dev.pdf). But a 2025 randomized controlled trial by METR studied 16 experienced open-source developers completing 246 real tasks in repositories they knew well. With then-current AI tools, they took [19% longer](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/). Before the trial, they expected a 24% speedup; afterward, they still believed they had been 20% faster.

These findings are not contradictory. They show that “AI productivity” is not one variable. It depends on the task, codebase, developer expertise, quality bar, and cost of reviewing plausible mistakes. A tool can accelerate a short, greenfield implementation while slowing a high-context maintenance task.

That distinction belongs in a software engineering degree. Graduates should learn to measure productivity and quality, not infer them from how quickly code appears on screen.

## The object of software engineering is changing

The purpose of software engineering has never been to maximize code production. It is to create and evolve software that satisfies human needs under real constraints.

Agentic AI makes that definition more important. When implementation becomes cheaper, the bottleneck moves upstream to intent and downstream to assurance:

Programming remains fundamental. A student who does not understand state, control flow, data structures, memory, concurrency, complexity, networking, databases, and operating systems cannot reliably review what an agent generates.

The change is not “programming out, prompting in.” It is a rebalancing: less curriculum time spent on repetitive syntax production after mastery has been demonstrated, and more time spent on specification, architecture, diagnosis, verification, security, and engineering judgment.

This direction is compatible with existing professional expectations. The [ABET 2025–2026 criteria for software engineering programs](https://www.abet.org/wp-content/uploads/2024/11/2025-2026_EAC_Criteria.pdf) already require computing fundamentals, software design and construction, requirements analysis, security, verification and validation, and processes appropriate to complex systems. Agentic AI does not invalidate that foundation. It makes the neglected parts of it more urgent.

## The durable skill is specification — not prompting

It is tempting to respond by adding a course called “Prompt Engineering.” That would solve the wrong problem.

Prompts are an interface. Interfaces change. The durable capability is expressing intent precisely enough that work can be delegated and objectively evaluated.

Students should become unusually good at turning ambiguity into:

· requirements and constraints;

· domain models and architecture decisions;

· interface contracts and schemas;

· invariants, preconditions, and postconditions;

· acceptance criteria and executable examples;

· test oracles and measurable quality attributes;

· explicit non-goals and failure behavior.

An agent can generate a large amount of locally plausible code from a weak specification. That is precisely the danger. Ambiguity no longer produces one developer’s misunderstanding at human speed; it can produce system-wide inconsistency at machine speed.

Specification should therefore become a studio practice across the degree, not a document students write once in a requirements course. Before delegating a change, students should have to define how success will be observed. After the agent completes it, they should have to show evidence that the implementation satisfies the intent.

## Architecture becomes more important, not less

Coding agents are often impressive inside a well-bounded local context. Real systems are governed by relationships beyond that context: domain rules, security boundaries, deployment assumptions, data contracts, service-level objectives, historical decisions, and organizational ownership.

This creates the risk of **local correctness with global incoherence**.

An agent may produce a working component while increasing coupling, duplicating domain logic, weakening authorization, changing a public contract, or creating an operational failure that no unit test detects. The faster code is produced, the faster architectural drift can accumulate.

[DORA’s 2025 research](https://dora.dev/research/2025/dora-report/) describes AI as an amplifier of an organization’s existing strengths and weaknesses. Its platform-engineering analysis warns that individual coding gains can disappear into downstream disorder in testing, security, and deployment. High-quality internal platforms and clear feedback loops help convert local speed into system performance; weak delivery systems absorb or reverse the gain.

A modern BSSE should therefore give architecture more practice, not merely more lecture hours. Students need repeated experience making and defending decisions about modularity, coupling, interfaces, data ownership, failure isolation, deployment, observability, security, and technical debt. They should also learn “architecture as context”: structuring repositories, documentation, decision records, and interfaces so that humans and agents can navigate them safely.

## Verification becomes the defining engineering discipline

When code is scarce, producing it feels like the main event. When code is abundant, evidence becomes scarce.

The agentic-era engineer must answer:

· What claim is this change making?

· What evidence would falsify it?

· Which tests are independent of the generated implementation?

· What important behavior is not captured by the test suite?

· What happens under malformed input, concurrency, partial failure, or adversarial use?

· What changed beyond the requested scope?

· Can the change be traced, monitored, and reversed?

This requires a curriculum that extends beyond conventional unit testing. Graduates should be comfortable with property-based and metamorphic testing, mutation testing, fuzzing, static and dynamic analysis, differential testing, performance testing, security testing, runtime assertions, observability, and regression analysis.

They also need to understand a new failure pattern: an agent can generate the implementation and the tests from the same mistaken interpretation. A green test suite is weak evidence when the code and its oracle share a blind spot. Strong assignments should require independent test design, adversarial cases, and explicit evaluation of test quality.

The scarce engineering capability is shifting from code generation to **confidence generation**.

## Debugging should move to the center of the degree

Many programming assignments begin with a blank file and a cleanly stated problem. Professional software engineering rarely does.

Agentic-era assignments should increasingly begin with an unfamiliar repository and an imperfect change:

An agent modified this 4,000-line system. The feature appears to work, but one architectural constraint has been violated and a failure occurs only under a particular sequence of events. Find the defect, explain the causal chain, repair it, and demonstrate that the repair is sufficient.

This format assesses whether a student can build a mental model, navigate evidence, form hypotheses, use tools, isolate a fault, and justify a correction. It also resists superficial outsourcing: generating more code does not substitute for explaining why the system failed.

Reading, reviewing, debugging, and refactoring unfamiliar code should receive at least as much deliberate practice as greenfield construction.

## A 2030-ready BSSE: eight competency pillars

The answer is not to add “Generative AI 101” to an unchanged degree. The curriculum should be organized around enduring competencies that remain valuable as tools evolve.

Students do not all need the mathematical depth of machine-learning specialists. But every software engineering graduate should understand how probabilistic components behave in a deterministic system: context limits, structured output, retrieval, tool calling, model selection, latency, cost, caching, evaluation, guardrails, fallbacks, permissions, and human approval.

The [Software Engineering Institute](https://www.sei.cmu.edu/artificial-intelligence-engineering/) frames AI engineering as the combination of systems engineering, software engineering, computer science, and human-centered design needed to create robust, secure, scalable AI systems. That is the right educational lens: AI is not a magic layer placed above software engineering. It is another difficult component that must be engineered.

## A practical four-year progression

Universities can introduce this model without allowing AI to hollow out foundational learning.

## Year 1 — Understand

Use AI-restricted assessments where independent mastery matters. Students build mental models of programming, data structures, algorithms, state, debugging, and basic systems. Oral explanation, code tracing, and live diagnosis help establish that the understanding is the student’s own.

## Year 2 — Collaborate

Permit AI with disclosure. Students compare human- and AI-produced solutions, review generated code, design independent tests, refactor weak implementations, and document where AI helped or misled them. Requirements, design, version control, teamwork, and software quality become the center of assignments.

## Year 3 — Delegate

Introduce repository-scale agents and tool-enabled workflows. Students decompose work, prepare context, define acceptance tests, set permissions, inspect diffs, manage rollbacks, and evaluate cost and quality. Courses in architecture, DevSecOps, distributed systems, and verification share a common project environment.

## Year 4 — Orchestrate

Capstones become human–AI engineering projects with production-style accountability. Teams may use multiple agents, but they are assessed on requirements traceability, architecture, verification evidence, security, reliability, operational readiness, and the quality of their delegation decisions — not on lines of code.

The progression is deliberate:

**Coder → AI-assisted engineer → agent supervisor → software-system steward.**

## Assessment must change before the course catalog does

Curriculum reform often begins by inventing new course titles. A faster and more powerful intervention is to change what existing courses reward.

A working program is no longer sufficient evidence of competence. An agent can often produce one. Assessment should require a portfolio of accountability:

\1. problem formulation and assumptions;

\2. specification and acceptance criteria;

\3. architecture decisions and trade-offs;

\4. a record of delegated work and material agent interactions;

\5. review of generated changes;

\6. independent verification evidence;

\7. security and privacy analysis;

\8. failure and rollback analysis;

\9. performance, latency, and cost analysis;

\10. reflection on what should — and should not — have been delegated.

This is not surveillance of students’ prompts. It is engineering traceability. In professional practice, consequential decisions need a rationale and evidence trail regardless of whether the implementation was written by a person, generated by an agent, or assembled by both.

Three assignment patterns are especially useful:

**The adversarial handoff.** One team specifies and builds a system; another reviews it, attacks its assumptions, and produces evidence of failure.

**The independent oracle.** An agent may implement the feature, but students must design the test strategy before seeing the generated code and explain why the tests are capable of detecting plausible faults.

**The maintenance capstone.** Students inherit a substantial existing codebase, make a constrained change, preserve its architecture, and operate it. This values code comprehension and system evolution over greenfield spectacle.

## What to reduce — and what not to remove

Curriculum time is finite. More architecture, verification, security, and agentic practice means reducing something else.

Programs should reduce, but not necessarily eliminate:

· repeated syntax drills after fluency is demonstrated;

· predictable greenfield CRUD assignments;

· framework-specific trivia;

· manual reproduction of standard algorithms after conceptual mastery;

· assignments whose only artifact is working code;

· documentation exercises that reward volume rather than precision and usefulness.

They should not reduce foundational computer science. The probabilistic nature of AI makes deterministic reasoning more valuable. Students still need concurrency, memory models, algorithmic complexity, type systems, networking, databases, operating systems, and distributed-systems failure modes. These are the tools that let a human recognize when a plausible implementation is unsound.

The right principle is: **fundamentals first, then deliberate amplification**.

## Why this matters for Saudi Arabia

The case for reform is particularly strong in fast-digitizing economies.

The [World Economic Forum’s Future of Jobs Report 2025](https://www.weforum.org/publications/the-future-of-jobs-report-2025/in-full/5-region-economy-and-industry-insights/) found that more than 70% of surveyed employers in Saudi Arabia identified technological literacy as a rising skill, followed by networks and cybersecurity and AI and big data. These employers projected that technology could perform 45% of work tasks predominantly autonomously by 2030 — above the global average.

This is not evidence that software engineering graduates will be unnecessary. Globally, software and applications developers remain among the [fastest-growing roles](https://www.weforum.org/stories/2025/01/future-of-jobs-report-2025-the-fastest-growing-and-declining-jobs/), while 39% of workers’ key skills are expected to change by 2030. The regional opportunity is to graduate engineers who can build and govern the systems driving that transformation, not merely consume tools produced elsewhere.

For Saudi universities, capstones can be tied to real national-scale domains — digital government, health, logistics, energy, finance, and Arabic-language services — where reliability, security, localization, and accountability are not optional. Industry partners should supply realistic repositories, constraints, and failure scenarios, not only project ideas.

## Design for the capabilities students will face at graduation

Curricula move slowly; agent capability does not.

METR’s research uses a “task-completion time horizon”: the length of software task, measured by human expert completion time, at which an agent is predicted to succeed 50% of the time. Its historical results estimated that this horizon doubled roughly every six to seven months. METR also stresses an essential caveat: a 50% horizon does **not** mean tasks below that length can safely be delegated, especially where high reliability or difficult-to-verify outcomes are required. The benchmark tasks are cleaner and more objectively scored than most real work. See METR’s [current methodology](https://metr.org/time-horizons/) and [limitations](https://metr.org/notes/2026-01-22-time-horizon-limitations/).

That caveat is the curriculum argument in miniature. Capability is advancing; reliability and accountability remain engineering problems.

A student who begins a four-year degree in 2026 enters the workforce around 2030. Designing the program around the limitations of today’s chatbot is as shortsighted as designing an earlier software degree around one programming language. Universities should anchor the curriculum in capabilities that become more valuable as automation improves: abstraction, specification, decomposition, architecture, verification, debugging, security, systems thinking, trade-off analysis, human communication, and professional accountability.

## The graduate we should be producing

The agentic era does not reduce software engineering to prompt writing. It reveals what software engineering was supposed to be all along.

In the past, students learned to communicate with machines through syntax. Now they must also learn to communicate intent through specifications, provide context without losing control, and hold machine-produced work to an engineering standard.

The BSSE graduate of 2030 should be able to open an unfamiliar system, understand its boundaries, translate an ambiguous need into a verifiable change, decide what to delegate, constrain an agent’s access, evaluate the resulting implementation, detect subtle failures, defend architectural coherence, and produce evidence that the software is safe enough to release.

That graduate may type fewer lines of code.

But they will exercise more judgment over more code, more complex systems, and more capable autonomous tools than any previous generation of software engineer.

That is not the end of software engineering. It is the moment the discipline becomes indispensable.

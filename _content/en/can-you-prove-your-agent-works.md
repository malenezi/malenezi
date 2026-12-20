---
title: Your AI Agent Works. Can You Prove It?
slug: can-you-prove-your-agent-works
language: en
type: essay
theme: Technology Leadership & AI-Native Engineering
collection: evidence-and-verification
evidence: practitioner-analysis
first_published: 2026-12-09
original_venue: Medium
original_url: https://medium.com/@malenezi/your-ai-agent-works-can-you-prove-it-6192c6b48757
updated: 
counterpart_slug: 
research: []
merged_from: []
summary: Why validation became the bottleneck of AI engineering, and what it takes to fix it
---

*Why validation became the bottleneck of AI engineering, and what it takes to fix it*

Building an AI feature has never been cheaper. Knowing whether it works has never been more expensive.

Most teams shipping LLM applications and agents have felt this. A prompt change takes ten minutes. Confirming that the change did not break something else takes the rest of the week. Engineers reread outputs, domain experts grade spreadsheets of responses, and every model upgrade restarts the cycle.

The usual diagnosis is that the team needs more testers or more time. I think the diagnosis is wrong. Validation is slow because we are applying the habits of deterministic software to systems that are probabilistic, context-dependent, and constantly changing. The fix is to redesign how trust gets established, and that starts with two words we tend to use as if they meant the same thing.

## Evaluation measures. Validation earns trust.

**AI evaluation** is measurement. You give the system an input, apply grading logic to what it produces, and record the result. Does the answer hold up against the source material? Did the agent call the right tool with the right arguments? Did it finish the task? The output of evaluation is evidence: scores, pass rates, and a catalog of failures.

**Validation** asks a harder question: is this system fit for its purpose in the place where it will run, and can I trust the evidence that says so? An agent can score 95% on a benchmark and still fail in production because it mishandles unusual requests, misreads company policy, or produces answers that are technically correct and operationally useless.

Validation also has a second job that teams routinely skip. It covers the evaluators themselves. A rigid string-match test will fail a perfectly good answer. An LLM judge will approve a fluent, confident, wrong one. If you have not checked your graders against expert judgment, your scores are numbers without meaning.

Two neighboring activities complete the picture. **Verification** checks that the system was built to specification. **Monitoring** checks that it keeps performing after release. The four are a loop, and every production failure should travel back around it as a new test case.

Here is the practical consequence. When validation swallows your team’s week, it is usually because automated evaluation is missing or uncalibrated. Nobody trusts the scores, so people become the test runner.

## Why validation eats the week

The typical loop looks like this. A developer builds a feature and tries a few prompts. Something odd appears. The prompt changes. Someone retests the earlier scenarios by hand, finds a new problem, and the loop starts over. Nothing accumulates. Every cycle begins almost from zero and depends on whoever happens to be reviewing that day.

Seven causes show up again and again:

- **Unclear requirements.** Nobody has written down what success means, so every review becomes a debate.
- **No evaluation dataset.** Test scenarios live in people’s heads and chat histories.
- **Manual assessment of checkable things.** Humans confirm JSON structure, citations, and tool arguments that code could verify in milliseconds.
- **Weak criteria.** Two reviewers read “helpful and accurate” and reach different verdicts.
- **Unvalidated LLM judges.** The grader is as inconsistent as the system it grades.
- **No regression testing.** Every change forces a full manual recheck.
- **Testing at the wrong level.** Teams inspect individual responses while the real failures hide in multistep workflows.

That last cause deserves a number. Agents chain decisions, and reliability compounds. An agent that gets each step right 95% of the time completes a 10-step task only about 60% of the time. At 20 steps it falls to roughly 36%. Spot-checking single responses will never reveal this, because each response looks fine.

There is also a subtler trap: confusing the quality of the system with the quality of the evaluation. Anthropic’s engineering team describes [a benchmark run where a model scored 42% until grading bugs were fixed, after which it scored about 95%](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). The agent was fine. The grader was broken. Their advice is to read the transcripts until failures look fair.

## Six shifts in how we think

Moving from manual to automated testing is only the surface of the change. Underneath it is a different engineering philosophy.

**1. From testing at the end to evaluating from day one.** Write the success criteria before the prompt. A feature without a measurable definition of “working” cannot be validated at any price.

**2. From perfect answers to reliable outcomes.** Stop expecting identical outputs. Ask whether different acceptable answers reach the intended result, and grade what the agent produced, not the route it took.

**3. From inspecting every output to calibrating the judge.** Human experts are too valuable to spend on reading everything. Use them to label a small, high-signal set of real cases, then tune an automated grader until it agrees with them. After that, people audit edge cases and drift.

**4. From testing prompts to testing systems.** Retrieval, reasoning, tool selection, permissions, execution, and the final state of the world all belong in scope.

**5. From a release gate to a continuous loop.** Every meaningful change triggers the relevant evaluations. Every production incident becomes a regression test.

**6. From chasing a score to managing risk.** A 95% pass rate says little until you know what sits in the other 5%, what those failures cost, and which safeguards catch them.

A note on one popular debate. Some practitioners argue for nuanced quality scales; others insist on binary pass/fail. In my experience the two are compatible. A 1-to-5 rating invites endless argument about the difference between a 3 and a 4. A set of specific binary checks, such as “Does the response cite a source that is absent from the retrieved context?”, gives you nuance through the number of criteria and clarity within each one.

The principle I would put above all six: do not try to prove the AI never fails. Understand how it fails, measure the consequences, and engineer the system to contain them. This is the risk-based stance of the [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), which treats test, evaluation, verification, and validation as work that runs across the entire AI lifecycle.

## Spend human attention where it counts

Automating everything is the wrong goal. The goal is to route each check to the cheapest grader that can be trusted with it. Three layers do the job.

**Layer 1: Deterministic checks.** Format, schema, permissions, calculations, tool parameters, execution results, latency and token budgets. These are code assertions: fast, nearly free, reproducible. Their weakness is brittleness, so use them for properties that have one right answer.

**Layer 2: Model-based grading.** Relevance, groundedness, completeness, instruction following. An LLM judge handles open-ended output well, but it is non-deterministic and must be calibrated against human labels before anyone relies on it. Give each quality dimension its own focused judge, and let the judge answer “unknown” when the evidence is thin.

**Layer 3: Expert human review.** Ambiguity, ethical weight, high-impact decisions, and disputed or low-confidence cases escalated from the layers below.

Picture 1,000 evaluation cases. Perhaps 700 are settled by deterministic checks, 250 go to a calibrated judge, and 50 reach an expert. Those proportions are illustrative, and the right split depends on risk and task type. The point is the shape: human hours concentrate on the 50 cases where judgment changes the outcome.

The open-source and commercial tooling for this is mature. DeepEval and Promptfoo cover test-style evaluation and red teaming, Ragas targets retrieval-augmented systems, Langfuse handles tracing and production monitoring, and OpenAI Evals offers graders and datasets. Choose the tool after you have defined what you need to measure. Teams that pick the platform first tend to measure whatever the platform makes easy.

## The skills behind the shift

Evaluation is a hybrid discipline. It borrows from software engineering, statistics, quality engineering, and domain expertise. Five capabilities matter most.

**Evaluation design.** Translating a vague requirement like “helpful and safe” into criteria a grader can apply: rubrics, acceptance thresholds, and datasets that mix normal cases, edge cases, and adversarial inputs. The core skill is deciding what deserves to be measured at all.

**Error analysis.** Reading raw traces, clustering failures into named categories (wrong tool call, hallucinated context, instruction drift), and defining each in one sentence. Aggregate scores tell you that something is wrong. Traces tell you what.

**Judge engineering.** Writing focused grader prompts anchored with boundary examples, then measuring agreement with human experts using precision, recall, or Cohen’s kappa. Equally important is knowing when an LLM judge is the wrong instrument and a regex or a human is the right one.

**Statistical reasoning.** Small test sets produce noisy conclusions. With 100 test cases and an 85% pass rate, the 95% confidence interval spans roughly plus or minus 7 points. A prompt change that moves the score from 85% to 88% has demonstrated nothing yet. Engineers who understand sample size, uncertainty, and distribution shift avoid weeks of chasing noise.

**Evaluation engineering.** Building reproducible harnesses and wiring them into CI/CD so that a regression fails the build automatically. This is what converts evaluation from a meeting into infrastructure.

For systems that act, add a sixth: **governance and risk judgment**. Once an agent can modify records or execute transactions, someone must classify risks, define escalation paths, and set release criteria proportionate to the damage a failure could cause.

These skills are reshaping job descriptions. The AI engineer who can connect a model to an application is becoming the baseline. The scarce profile is the engineer who can build, measure, and establish trust, and in small teams that has to be one person.

## What I would do in the next 30 days

If I were leading an AI engineering team with a validation problem, I would run four one-week sprints.

**Week 1: Find where the time goes.** Log every hour spent on validation and what it was spent on. Most teams discover that a large share goes to checks a script could perform. Deliverable: a bottleneck assessment.

**Week 2: Define success and build the first dataset.** Write binary criteria for each feature. Collect 20 to 50 cases from real failures, which Anthropic’s team describes as a great start; you do not need hundreds. Deliverable: an initial evaluation suite.

**Week 3: Automate.** Implement the deterministic checks first, then add model-based graders for what remains. Deliverable: an evaluation pipeline that runs on every change.

**Week 4: Calibrate and gate.** Compare judge verdicts with expert labels, fix the disagreements, and connect the suite to CI as a regression gate. Deliverable: an operating model the team can sustain.

Track five indicators along the way:

- Human validation hours per release
- Share of evaluation cases that run automatically
- Agreement between automated graders and human experts
- Regression detection rate
- Production failure rate and severity

The fifth keeps the first honest. Cutting validation hours while production failures climb is not progress. The objective is to lower the cost of reliable evidence while holding the quality bar where it is.

## Engineering trust

Traditional software assumes the developer defines the logic and the machine executes it. AI systems behave in ways that are partly probabilistic and sometimes surprising, so pass/fail testing of code alone no longer tells us what we need to know. We are moving from code correctness to behavioral correctness, from test cases to evaluation datasets, from one-time QA to continuous evidence, and from confidence in the developer to measurable confidence in the system.

That is why I would stop treating evaluation and validation as things that happen after development. They are core engineering capabilities, to be designed, built, automated, and maintained like any other part of the product.

The advantage in the coming years may not go to the team that ships an agent first. It may go to the team that can show, with the least effort and the greatest confidence, that its agent works.

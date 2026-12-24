---
title: When AI Writes the Code, Govern the Specification
slug: brief-specification-governance-ai-native-engineering
language: en
type: brief
theme: Technology Leadership & AI-Native Engineering
collection: evidence-and-verification
evidence: working-paper
first_published: 2026-12-23
original_venue: 
original_url: 
updated: 
counterpart_slug: brief-specification-governance-ai-native-engineering
research: ["P-05"]
merged_from: []
summary: Why reviewing AI-generated code after the fact does not scale, and how a specification that governs generation and verification gives enterprise systems the controls they need.
---

**Paper.** Mamdouh Alenezi, “Specification-Driven Development as the Foundation of AI-Native Enterprise Software Engineering.” arXiv:2607.16680, July 18, 2026. [Abstract](https://arxiv.org/abs/2607.16680) · [PDF](https://arxiv.org/pdf/2607.16680v1)

**Status.** Working paper on arXiv. It has not been peer reviewed.

## The question

AI now writes a large share of new code. Teams use it in two ways. In one, often called vibe coding, a developer talks to the AI and accepts the result if it appears to work. In the other, specification-driven development, the team writes a structured specification first, and code is generated from it and checked against it. Which of the two should an organization rely on for systems that must be secure, maintainable and auditable?

## The finding

Conversational generation without controls fails in four recurring ways, and all four have the same cause: the AI is judged by whether its output seems to work, which is a weaker test than the qualities an enterprise system needs.

- **Speed without reliability.** AI assistance makes developers faster. One experiment measured a task completed 55.8% faster, and another a 30.7% median reduction in completion time. Code that passes simple tests, though, often fails rigorous ones.
- **Architectural erosion.** A model optimizes the piece in front of it. Properties that span the whole system, such as scaling and consistency, are invisible from inside a single prompt, and local errors compound.
- **Security exposure.** In one benchmark study about 40% of generated programs were vulnerable. People using an AI assistant wrote less secure code while believing it was more secure.
- **Technical debt.** The reasoning behind generated code is never written down, so intent and implementation drift apart.

The paper’s answer is a reference model with four layers:

1. **Specification.** A versioned, machine-readable statement of what the system must do, the quality levels it must meet, the security and regulatory rules it may never break, and its architecture. This is the source of truth.
2. **Generation.** AI models and agents produce candidate code from the specification.
3. **Verification.** Automated checks accept or reject each candidate: static analysis, tests derived from the specification, interface contracts and architecture conformance. Failures go back to the generator as corrections.
4. **Governance.** People review specifications, hold the release gates, keep the audit trail and take over when the automated loop cannot produce an acceptable result.

The practical consequence concerns where human judgment goes. Reviewing generated code at the speed it is generated does not scale. The model places people at the two points of highest leverage, writing the specification and handling escalations, and leaves the volume checking to automation.

The claim is conditional. The paper treats vibe coding as legitimate and valuable for ideation, prototyping and learning, and sets out three levels of rigor so that effort matches risk.

## What a decision-maker should do

- **Decide where the discipline sits.** The choice is between a specification that governs generation and after-the-fact review of a growing volume of code. Review alone will not keep up.
- **Match rigor to risk.** Leave prototypes and exploration free. Use light specifications checked once for small internal tools. Require continuous validation for products that several developers maintain over time, and add fixed security and compliance rules for regulated or safety-critical systems.
- **Adopt in steps.** Start with specification templates and tests derived from them. Then wire validation into the integration pipeline. Keep full regeneration from specifications for components where it pays.
- **Write security and compliance rules into the specification.** Rules that a machine checks on every change are stronger than rules a reviewer is expected to remember.
- **Develop the people who can specify and verify.** The paper’s reading of the enterprise evidence is that AI multiplies the output of engineers who can specify, steer and check, and offers less to those who cannot yet do so.

## What the paper contributes

- A consolidated account of the four failure modes, each admitted only when at least two independent sources supported it, with counter-evidence recorded.
- The Specification Governance Reference Model: formal definitions, three rigor tiers, the four-layer architecture, a closed generate-and-verify loop, and six propositions stated so that they can be tested and refuted.
- An assessment of the model against the ISO/IEC 25010 software quality standard, with the maturity of each piece of evidence stated.
- A research agenda that names the weakest points in its own argument.

## Method and limits

- **No new data.** The paper builds a model from 44 verified sources and evaluates it by argument against a published standard. None of its causal claims was tested by an experiment run for the paper.
- **The central inference is a hypothesis.** One controlled experiment found no maintainability penalty when developers later evolved code written with AI assistance. The paper reconciles this with the debt evidence by proposing that governance, not the presence of AI, makes the difference. It says plainly that this is consistent with the evidence and not isolated by it.
- **The strongest numbers come from single cases.** A 73% reduction in security defects in a banking-microservices case, and delivery in half the planned time by one engineer with four AI agents at a Brazilian financial institution, both come from unreplicated case studies on preprint servers. The paper states that its argument does not rest on them.
- **Narrow settings.** The evidence over-represents controlled tasks with professional developers, security benchmarks and two financial-sector cases.
- **Specifications have a cost.** The model moves cost from implementation to specification, and the field has no established way to measure specification effort.
- **A fast-moving field.** Several of the sources are preprints, and conclusions may change as replications arrive.

## Related on this site

- [AI Makes Code Cheap and Judgment Scarce](../brief-ai-native-software-engineering-review/)
- [What Holds Back DevOps in Saudi Software Teams](../brief-devops-adoption-saudi-software-teams/)
- [The Future of Software Engineering in the Age of AI](../future-of-software-engineering-saudi-arabia/)

## Cite the paper

Alenezi, M. (2026). Specification-Driven Development as the Foundation of AI-Native Enterprise Software Engineering. arXiv:2607.16680. https://arxiv.org/abs/2607.16680

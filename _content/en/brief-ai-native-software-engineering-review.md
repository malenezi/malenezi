---
title: AI Makes Code Cheap and Judgment Scarce
slug: brief-ai-native-software-engineering-review
language: en
type: brief
theme: Technology Leadership & AI-Native Engineering
collection: evidence-and-verification
evidence: working-paper
first_published: 2026-12-23
original_venue: 
original_url: 
updated: 
counterpart_slug: brief-ai-native-software-engineering-review
research: ["P-07"]
merged_from: []
summary: What a review of 48 studies says about AI in software engineering, and what leaders of engineering teams and university programs should do about it.
---

**Paper.** Mamdouh Alenezi, “The Rise of AI-Native Software Engineering: Implications for Practice, Education, and the Future Workforce.” arXiv:2606.12986, June 11, 2026. [Abstract](https://arxiv.org/abs/2606.12986) · [PDF](https://arxiv.org/pdf/2606.12986v1)

**Status.** Working paper on arXiv. It has not been peer reviewed.

## The question

Generative AI and coding agents spread through software teams in about three years. What does the published evidence say they have changed, in practice, in education and in the workforce, and what should universities and employers do about it?

## The finding

The evidence agrees on direction and disagrees on size. Human effort is moving away from writing code and toward specifying intent, supervising AI, and verifying what it produces. How much faster or better the work gets is a different matter: the studies contradict one another.

- **Large gains exist.** One controlled experiment found a 55.8% speed-up on a bounded task. Three company trials covering 4,867 developers found about 26% more completed tasks, with the least experienced gaining most.
- **So do losses.** A 2025 trial found experienced developers about 19% slower with AI on mature codebases, while believing they were faster.
- **Quality suffers when nobody checks.** About 40% of AI-generated programs in security-sensitive scenarios were vulnerable, and people using AI assistance wrote less secure code while feeling more confident.
- **Adoption is rising as trust falls.** Reported use of AI tools grew from about 76% of developers in 2024 to 84% in 2025, while self-reported trust in the output declined.

The paper names three tensions that explain the pattern:

1. **Productivity paradox.** The same tool speeds a novice on a small task and slows an expert on a mature system, because the value of a suggestion depends on what it costs to verify.
2. **Competence paradox.** Tools that lift a beginner’s output can remove the practice through which expertise forms.
3. **Trust paradox.** People use the tools more while trusting them less, so the skill that matters is knowing when to rely on AI and when to check it.

Its summary line is the one to remember: AI magnifies the quality of the process around it. It does not replace that process.

## What a decision-maker should do

**If you lead engineering teams**

- Do not plan on a single productivity number. Measure your own teams, and count the time spent checking AI output, not only the time saved writing code.
- Set different rules for different people. Juniors need verification and systems understanding first. Seniors need to know when not to delegate.
- Strengthen testing and code review before buying more AI tools. Teams with strong practices gain; teams without them accumulate rework.
- Make secure-by-default AI workflows a requirement, given the security findings.

**If you lead a university program**

- Change assessment first. Code-writing tasks are now solvable by AI, so grade the process, the specification, the evaluation and the oral defense of the work.
- Protect early practice. The paper’s four-phase roadmap restricts AI in first-year fundamentals, then opens it progressively until the capstone runs on real, repository-scale projects with AI agents.
- Treat faculty development as a design problem: shared assessment banks and communities of practice, not one-off tool training.

## What the paper contributes

A framework built on three pillars (intent, collaboration, verification) resting on computer-science fundamentals; a model of nine competencies; a four-phase curriculum roadmap; and an agenda of eleven research gaps.

## Method and limits

- **Method.** A systematic review of 48 studies published from 2016 to 2026. About 74 candidate records were found through four search streams, reduced to 48 after de-duplication, screening and checking each record against its primary source.
- **Selection is partly subjective.** The 48 were chosen as the most influential and representative, and the paper says so. Other relevant work is left out.
- **Not all sources are peer reviewed.** The corpus includes established preprints and economics working papers, because several key productivity results first appeared that way.
- **The evidence is narrow in places.** Many studies use small, bounded tasks or a single institution. The education evidence concentrates on introductory programming and a few research groups.
- **The field moves faster than publication.** Some figures may already be out of date.
- **The framework, competencies and roadmap are proposals** derived from the review. They have not been tested in a program.

## Related on this site

- [The Future of Software Engineering in the Age of AI](../future-of-software-engineering-saudi-arabia/)
- [Software Engineering Was About Coding](../software-engineering-was-about-coding/)
- [From Code Producers to System Stewards](../rebuilding-the-bsse/)

## Cite the paper

Alenezi, M. (2026). The Rise of AI-Native Software Engineering: Implications for Practice, Education, and the Future Workforce. arXiv:2606.12986.

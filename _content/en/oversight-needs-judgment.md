---
title: Oversight Needs Judgment
slug: oversight-needs-judgment
language: en
type: essay
theme: AI Strategy & Transformation
collection: ai-adoption-to-institutional-value
evidence: practitioner-analysis
first_published: 2026-12-27
original_venue: 
original_url: 
updated: 
counterpart_slug: oversight-needs-judgment
research: []
merged_from: []
summary: An institution can name the person accountable for an AI decision in an afternoon. Whether that person can exercise the judgment the role assumes is a separate question, and it belongs to the institution’s leadership.
---

## The signature that decides nothing

Consider a composite, hypothetical scene. It describes no real institution and no real event.

A senior official has been named as the person accountable for approving an AI system that will rank applications. The approval paper arrives with the supplier’s performance summary and the project team’s recommendation to proceed. The official reads both, asks whether the system was tested, is told that it was, and signs.

Nothing improper has happened. The governance model was followed: a named person, an approval, a record. Yet the decision was made earlier, by the people who prepared the paper. The official had the authority to refuse and no basis on which to do so. The signature recorded an approval. It did not record a judgment.

## What oversight assumes

Assigning an AI decision to a person does not, by itself, make that person capable of making it. Human oversight is meaningful only when the person exercising it can question a system’s fitness for purpose, examine the evidence behind it, recognize what is missing, and exercise the authority to restrict or refuse its use. An organization cannot assume these qualities because it has named an accountable person. They are institutional capabilities that leadership must deliberately build, enable and sustain.

Three different things are being assumed at once. Competence is the knowledge and ability to understand the system. Judgment is the assessment of whether the system is appropriate for its purpose and context, including what the evidence does not establish. Institutional enablement is having the information, time, authority, independence and organizational support to exercise that judgment. A person can have the first without the second, and both without the third.

In earlier essays I asked [who holds each decision about an AI system](../who-decides-on-what-evidence-and-for-how-long/) and [how an approved governance model begins to operate](../approved-is-not-operating/). This essay asks a third question: whether the person who holds the decision is equipped to make it.

The published references already describe a capable human. The Saudi National AI Risk Management Framework, which is advisory, describes clarifying a system’s level of automation and the human role in the decision cycle, including the cases in which human intervention is mandatory. The NIST AI Risk Management Framework, which is voluntary, includes among its outcomes that personnel receive AI risk management training that enables them to perform their duties.

The European Union’s AI Act is a binding legal instrument within the Union. I cite it as an example of what a regulator expects, not as an obligation on Saudi institutions. Its provisions on high-risk systems take effect in stages, and they divide the matter in two. Article 26(2) addresses the deployer, the organization that uses the system: it is to assign human oversight to persons who have “the necessary competence, training and authority, as well as the necessary support.” Article 14(4) addresses how the system is designed and provided. The persons assigned to oversight are to be enabled, among other things, to understand the system’s capacities and limitations, to remain aware of the possible tendency to over-rely on its output, which the regulation calls automation bias, to interpret that output correctly, to disregard or override it, and to intervene in the system’s operation or interrupt it.

Each of these texts describes the overseer an institution needs. None of them can supply one. And none of them prescribes the abilities and obligations set out below, which are my interpretation.

Research gives reason to take the assumption seriously, within limits. A systematic review of 74 studies, focused on clinical decision support and not on institutional AI systems in general, identified workload, task complexity and time constraints among the conditions associated with over-reliance on automated advice, and training and an emphasis on the user’s accountability among the factors that mitigated it. Its authors note that the evidence was often indirect and that the studies varied widely. Separately, Ben Green analyzed 41 policies that prescribe human oversight of government algorithms and argues that they rest on an unexamined assumption that people are able to oversee algorithmic decisions effectively. His article is an analysis of policies, not an experiment measuring how overseers perform, and his remedy concerns public agencies; I cite him for the assumption he identifies. Neither source establishes that over-reliance is inevitable or universal. Both suggest that naming a human is where the work starts.

## Three things the overseer must be able to do

**Question the system’s fitness for this purpose.** The useful question is narrower than whether the system performs well. It is what the system is for here, on whom it will be used, and what happens to them when it is wrong.

**Examine the evidence and notice what is missing.** Who produced the evidence, on what population, how long ago, and what was left untested. An absence in the file is information. An overseer who reads only what is presented is reviewing the presentation.

**Restrict or refuse, and be heard.** Authority on paper matters only when exercising it does not expose the overseer to professional or institutional retaliation. An overseer who has never said no, and has never seen a colleague refuse a system without being penalized, has learned what the institution actually expects.

Technical expertise is useful for the first two abilities, and an overseer with no access to it is at a disadvantage. It is not sufficient by itself. The first two abilities are matters of competence and judgment, which the person brings and the institution can develop. The third is a matter of authority, which only the institution can give. The official does not need to be an engineer. They need to know what to ask, whom to consult independently of the sponsor, and that the institution expects the question to be asked.

This is institutional oversight of AI decisions. The technical oversight of AI agents that take actions raises different questions, which I take up in [“Stop Reviewing Agent Output. Start Governing Agent Actions.”](../governing-agent-actions/)

## Contract and judgment

Software engineering has a precise way of stating what a component must do. Design by Contract, the method Bertrand Meyer described in a 1992 article, specifies three things: preconditions, which a caller must satisfy before using a component; postconditions, which the component guarantees in return; and class invariants, properties that must hold before and after each public operation on an object. The word “contract” is a term of software design, not a legal agreement. If the preconditions are met and the postconditions and invariants hold, the component is correct with respect to its specification.

That is a strong form of assurance, and it has a boundary. A contract establishes whether a system satisfies its specified obligations under stated conditions. Human judgment asks whether those conditions, obligations and assumptions remain appropriate for the actual purpose and context. The second question is not a property of the system. It concerns the setting the system is placed in.

The distinction carries over to the oversight of AI. Test results, validation reports and supplier assurances answer the first question: does the system do what was specified? The overseer’s task is the second: is what was specified what this institution, this population and this decision require? A system may satisfy every specified condition and still be the wrong system for the purpose. No test reports that. A person has to see it.

## What I saw, and its limit

From August 2024 to March 2026 I served at a national technology company in two roles at once. I directed its AI academy, which developed people’s AI capabilities through programs and certifications. I was also acting director of technology governance, which built the frameworks, processes and accountability that guide how technology is adopted. They were separate responsibilities. Holding both gave me a wider view of how developing people’s capabilities and building the governance to use those capabilities well depend on each other.

From March to November 2026 I led SDAIA Academy, where the work was AI capability development and included engagement with senior leaders.

Both periods reinforced a conviction: developing people’s ability to make AI-related decisions and assigning them responsibility for those decisions are often treated as separate efforts. They should be designed together. This is a professional belief, not an empirical finding.

The limit should be stated plainly. I have not run operational AI oversight. The recommendations in this essay are professional interpretation, not a report of oversight practices I implemented.

## What the institution owes the overseer

If judgment is an institutional capability, the institution has obligations to the person it names. I would list six.

- **Time.** Reading evidence is work. An approval added to a full agenda is likely to become a signature.
- **Access to evidence.** The underlying material, directly, and not only the summary prepared by the sponsor.
- **Independent expertise.** Someone technically able to advise who has no stake in the approval.
- **Real authority.** The power to restrict or refuse, written down, with a route to escalate.
- **Preparation aimed at the decision.** Learning built around the decisions this person will actually take, not general awareness of AI.
- **Support when the judgment is inconvenient.** The first refusal is watched closely. How leadership responds decides whether there will be a second.

One consequence follows. I state it as my professional interpretation, not as a regulatory requirement and not as a fact drawn from my own experience. An institution cannot fairly transfer responsibility for a system’s failure to an overseer whom it did not equip with the information, authority, independence and support needed to exercise oversight. Assigning accountability without providing these conditions creates formal responsibility, not effective oversight.

The fifth item connects to an argument I have made elsewhere. Investment in people should be measured by what they have become able to do, not by the training they received, as I set out in [“From the Training Economy to the Capability Economy.”](../training-economy-to-capability-economy/) And AI makes it easy to appear to possess capabilities beyond one’s actual ability, the subject of my Arabic essay [«القدرة المستعارة»](../../ar/ideas/borrowed-capability/). Both apply to the overseer. Completing a course on AI governance and being able to judge an AI system are different things.

## Questions for the executive who appointed them

These are professional recommendations, not regulatory requirements.

1. Can this person state, in their own words, what the system is for and what it must not be used for?
2. Does this person have protected time for oversight, or has it been added to an already full workload?
3. Before approving a system, what evidence would this person require, who should produce it, what might be missing from it, and what would they do if it were insufficient?
4. Whom can they consult who is technically able and has no stake in the outcome?
5. Would they challenge an assurance from a supplier or a project team, and what would happen next?
6. Is their authority to restrict or refuse a system written down, and has it ever been used?
7. If they refuse a system the institution wants, what will you do?

An institution that names an accountable person has decided who will answer. Whether there will be a judgment to answer for depends on what the institution then builds around that person.

## Evidence and limits

**Personal experience.** The account of the national technology company covers August 2024 to March 2026 and is limited to the two roles described. The reference to SDAIA Academy is general. I attribute no statement, concern or opinion to any minister, executive or colleague, and I report no internal figures. I have not run operational AI oversight.

**Published references.** The Saudi National AI Risk Management Framework is advisory and the NIST framework is voluntary. The EU AI Act is binding law within the European Union; its provisions on high-risk systems take effect in stages, and I cite them as an example of regulatory expectations, not as a legal obligation on institutions elsewhere. None of the three prescribes the three abilities or the six obligations in this essay. Design by Contract is described from Bertrand Meyer’s 1992 article.

**Research.** The systematic review concerns clinical decision support, not all institutional AI systems, and its authors describe the evidence as often indirect and heterogeneous. Green’s article is an analysis of policies on government algorithms, not an empirical experiment measuring overseer performance. Neither establishes that automation bias is inevitable or universal, and I do not generalize either beyond its context.

**Professional interpretation.** The distinction between competence, judgment and institutional enablement, the three abilities, the six obligations, the statement on the fair transfer of responsibility and the seven questions are my interpretation and recommendation. The conviction stated in “What I saw” is a professional belief, not an empirical finding.

*Disclosure: The author served as General Manager of SDAIA Academy in 2026. The views expressed in this article are his own.*

## Sources

- SDAIA, National AI Risk Management Framework (الإطار الوطني لإدارة مخاطر الذكاء الاصطناعي), SDAIA-P145, version 1, April 2026: page 17.
- National Institute of Standards and Technology, [AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) (NIST AI 100-1), January 2023: Govern 2.2.
- European Union, [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf) (Artificial Intelligence Act), consolidated text of July 27, 2026: Article 14(4) and Article 26(2).
- Kate Goddard, Abdul Roudsari and Jeremy C. Wyatt, [“Automation bias: a systematic review of frequency, effect mediators, and mitigators”](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751/), Journal of the American Medical Informatics Association 19(1), 2012, 121–127.
- Ben Green, [“The flaws of policies requiring human oversight of government algorithms”](https://arxiv.org/abs/2109.05067), Computer Law & Security Review 45, 2022, 105681.
- Bertrand Meyer, [“Applying ‘Design by Contract’”](https://doi.org/10.1109/2.161279), Computer 25(10), October 1992, 40–51.

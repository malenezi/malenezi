---
title: Who Decides, on What Evidence, and for How Long
slug: who-decides-on-what-evidence-and-for-how-long
language: en
type: cornerstone
theme: AI Strategy & Transformation
collection: ai-adoption-to-institutional-value
evidence: practitioner-analysis
first_published: 2026-12-24
original_venue: 
original_url: 
updated: 
counterpart_slug: 
research: []
merged_from: []
summary: An AI policy records what an institution intends. Governing AI means being able to say who holds each decision about a system, what they rely on, and whether the permission they gave still stands.
---

## Three questions

Choose one AI system your institution uses today. It need not be the most advanced one. Take the one that touches the most decisions: a model that ranks applications, flags transactions, drafts replies to citizens or schedules inspections.

Now ask three questions about it.

Who could withdraw it tomorrow, on their own authority, if they concluded it should no longer be used?

What evidence did its approval rest on, and who produced that evidence?

When did anyone last ask whether that approval still holds?

An approved AI policy does not answer these questions, and it was never meant to. A policy states principles, assigns broad responsibilities and sets a direction. The three questions ask whether particular people hold particular decisions, whether what they relied on would satisfy an outsider, and whether the decision has an owner today, as it did on the day it was signed.

My argument in this essay is that those three things are what governing AI consists of. An institution governs AI when it can clearly establish who has the authority and accountability to approve, deploy, monitor, challenge, restrict and withdraw each AI system, what evidence supports those decisions, and how those decisions are reviewed as the system, its risks and the institutional context evolve.

## The question behind the three

The three questions come from a larger one. How does an institution keep its ability to exercise sound judgment when consequential decisions are increasingly supported or carried out by AI systems?

Earlier generations of technology did not press this question as hard. A conventional system largely executed rules that people had written. Once it was tested and approved, it behaved the same way until someone changed it, so an approval could reasonably be treated as lasting.

AI weakens that assumption. When Saudi Arabia’s data and AI authority, SDAIA, launched the National AI Risk Management Framework in July 2026, its announcement explained why AI risk differs from the risk of conventional software: the risks can appear in unexpected ways during operation, a system’s performance can change over time, and its behavior is hard to explain and to reproduce. An approval given to such a system describes the system as it was on the day of approval.

A second difference deserves attention. My own earlier essays on AI governance mostly concern agents: systems that take actions. Many consequential uses of AI are quieter. The system recommends and a person decides. If the person routinely accepts the recommendation, the system is shaping the decision whether or not anyone calls it autonomous. Governance that covers only AI that acts will miss much of the AI that matters.

## Three stages that are easy to mistake for one

I find it useful to separate three stages.

**Governance design** is the work of deciding how AI should be governed: the principles, the risk categories, the roles, the policy.

**Executive authorization** is the moment the institution’s leadership approves that design and makes it official.

**Operational governance** is what happens afterward: named people taking decisions about real systems, on evidence, and revisiting them.

My own experience illustrates the difference. From August 2024 to March 2026 I served at a national technology company, where one of my roles was acting director of technology governance. I supervised an external consultancy engagement that developed the company’s enterprise AI strategy and oversaw the development of the AI governance policy that accompanied it. My priority was to settle direction and governance before implementation. Both documents received executive approval. Neither had entered operational implementation by the time I left in March 2026. This account covers that period only.

Design and authorization were complete. Operational governance had not begun. The interpretation I draw from it: an institution can design its AI governance well, have it authorized at the highest level, and still not be governing AI. The first two stages produce documents and dates, which are easy to report. The third produces decisions, which are harder to show on a slide.

## Authority and accountability: six decisions

Over the life of an AI system, someone has to take at least six kinds of decision.

- **Approve:** this system may be used, for this purpose, under these conditions.
- **Deploy:** it goes into real operation, in this setting, now.
- **Monitor:** this is what we will watch, and this is who watches.
- **Challenge:** someone with standing may question the system or its results and must be answered.
- **Restrict:** its use is narrowed, paused or placed under added conditions.
- **Withdraw:** it stops being used.

None of this is missing from the established references, and I want to be accurate about that. The Saudi National AI Risk Management Framework, which is advisory, describes a scoping step in which the entity states the system’s level of automation and defines the human role in the decision cycle, including the points of approval, review, objection or stopping. It describes responsibilities being set out among developers, operators and decision owners, with formal approval paths. It describes high risks being escalated to the appropriate level of governance, which may restrict use or stop it temporarily or permanently. International references point the same way. The NIST AI Risk Management Framework, which is voluntary, includes among its outcomes that executive leadership takes responsibility for decisions about AI risk and that mechanisms exist to deactivate a system. ISO/IEC 42001, as I read it in a national adoption, has top management assign roles, responsibilities and authorities.

So the method exists. What a framework cannot do is hold the authority for you. The question for an institution is whether that authority is assigned, exercised and sustained.

**Assigned** means a name and an office for each decision. “The AI office” or “the committee” is a forum. A forum can advise. Accountability needs a person.

**Exercised** means the right has been used. If no one has ever challenged a system, restricted one or declined to approve one, the institution cannot yet tell whether those rights are real.

**Sustained** means the authority survives the people. When the accountable executive moves on, the decision rights should pass to a named successor on the same day, with the record of what was decided and why.

Two further points belong here. The first is independence. The person who may challenge, restrict or withdraw a system should not be only the team that built it or the sponsor whose targets depend on it. Bank supervisors have a good phrase for the standard: effective challenge, carried out by people with the expertise, the independence and the organizational standing to bring about change. The second is that authority and accountability travel together. Whoever can withdraw a system is also answerable for leaving it in place.

For AI that supports a human decision, the official who decides remains accountable for the decision. Someone must still own the separate question of whether that tool should be informing the decision at all.

## Evidence: what the decision rests on

A decision right without defined evidence turns into a signature. The approver signs because the paper arrived, the builders are confident and the deadline is close.

For each of the six decisions, an institution can state in advance what the decision-maker must be shown. I ask four things of that evidence. Does it address the use we actually intend, in our setting, and not a general claim about the technology? Who produced it, and do they have a stake in the answer? Would an informed outsider accept it? And what is its date?

The last question is easy to overlook. Evidence describes a system, a population and a set of conditions at a point in time. I have written elsewhere about how to build such evidence at the engineering level, in [“Your AI Agent Works. Can You Prove It?”](../can-you-prove-your-agent-works/) and [“Stop Reviewing Agent Output. Start Governing Agent Actions.”](../governing-agent-actions/) The point for a board is simpler. Ask what the approval rested on, and how old that evidence is.

## For how long: review, and a proposal

I am a software engineer by training, and I taught a discipline called Design by Contract. Every component states what it requires, what it guarantees and what must always hold. If the conditions are met, the component owes its result.

An approval of an AI system is a contract of that kind. Under these conditions, for this purpose, with these controls, this system may be used. Design by Contract can tell you whether the contract was met. It was never designed to tell you whether the contract is still the right one.

Three questions are worth keeping apart here, because they are often asked as one.

| Question | What it examines | Where it is usually answered |
| --- | --- | --- |
| **System validity** | Does the system still do what it is supposed to do? | Testing, validation, monitoring in operation |
| **Governance effectiveness** | Are our governance arrangements working as designed? | Internal audit, management review |
| **Authorization validity** | Does our decision to permit this system, for this purpose, on these grounds, under this owner, still stand? | In the frameworks below, through reassessment, review and re-authorization |

**What already exists**

The third question is not new, and the idea that an authorization must be kept current is well established. A clear statement of it is in US federal information security. NIST Special Publication 800-37, the Risk Management Framework for information systems, makes a senior official, the authorizing official, responsible for explicitly accepting the risk of operating a system. It then defines ongoing authorization: later risk determinations and risk acceptance decisions, taken at agreed frequencies, driven by time or by events. When the authorizing official changes, the new official reviews the authorization and signs a new or updated decision, which formally transfers responsibility and accountability. In that field the decision itself, and the person who holds it, are already the object of review.

The AI references carry much of the same machinery.

- The **Saudi National AI Risk Management Framework** describes continuous monitoring in operation, periodic review of the risk register in light of operational, regulatory or technical developments, and reassessment of risk after substantial changes.
- The **EU AI Act** describes risk management for high-risk systems as a continuous process across the lifecycle (Article 9) and provides for providers to monitor continuing compliance after a system is on the market (Article 72). Under Article 43(4), a substantial modification, which by the Act’s definition includes a change to the intended purpose, calls for a new conformity assessment. As amended in 2026, the Act’s requirements for high-risk systems are scheduled to apply from December 2027 and August 2028.
- **ISO/IEC 42001**, as I read it in a national adoption, has top management review the AI management system at planned intervals to confirm that it remains suitable, adequate and effective, and has risk assessments repeated at planned intervals or when significant changes occur.
- The **NIST AI Risk Management Framework**, which is voluntary, includes among its outcomes a determination of whether a system achieves its intended purposes and whether its deployment should proceed, and mechanisms to disengage or deactivate a system.
- The **revised model risk guidance** issued by the US banking agencies in April 2026 says that extending a model beyond its original application calls for additional analysis. The agencies place generative and agentic AI outside its scope.

So reassessment, monitoring, review, re-authorization and the power to stop are all established. Changes in context and in risk are squarely within what these documents ask institutions to review.

**What I propose**

My proposal is narrow. It is to carry the logic of ongoing authorization into the governance of AI, and to be explicit about the grounds on which an AI authorization rests. In information security, the authorizing official accepts security and privacy risk on the strength of the controls in place. An institution that authorizes an AI system is relying on more than that: a stated purpose, evidence that the system is fit for that purpose in this setting, a set of conditions, an accepted level of risk, and a named person who answers for the decision.

I use a plain phrase for this: **the continuing validity of an AI authorization**. The question it asks is whether the institution’s decision to authorize a system remains justified as the system’s purpose, context, risks, evidence or accountable ownership change.

This is a framing and a piece of terminology that I am proposing. It is not an established discipline, it replaces none of the frameworks above, and it does not claim that keeping an authorization current is a new idea. I compared it with the sources named in this section. I have not surveyed the wider literature, and others may have described the same thing in other words.

**Three applications**

Three applications of these established principles seem to me especially useful for AI, because a system can perform exactly as specified while any one of them gives way. They are illustrations, not reported cases.

- **The evidence has aged.** The evaluation that supported approval was sound when it was done. It was run some time ago, on data and conditions that may no longer resemble today’s.
- **Accountability has lapsed or changed hands.** The executive who accepted the risk has moved on. Information security practice expects the successor to review the authorization and sign for it. An institution should ask whether anyone did the same for its AI systems.
- **Actual use has diverged from approved use.** For illustration, a tool approved to prioritize cases for human review comes, through habit, to settle them. Nothing in the system changed. Its purpose did.

None of the three is a gap in the frameworks above. Each is a place where an institution applying them should look with particular care, because performance indicators alone may not show the change.

In practice this asks for three modest things. Record, at approval, the grounds of the authorization: purpose, conditions, evidence relied on, risks accepted and the accountable owner. Say in advance what would reopen it, so that a change in any of those grounds can do so, as well as the calendar. And give the review real outcomes: reaffirm, restrict, re-authorize on new grounds, or withdraw.

## The Saudi setting

Saudi institutions work with a growing set of national documents on AI, and the documents differ in status. The descriptions below follow the published texts.

The **AI Ethics Principles** (SDAIA, version 1, May 2025) state that they apply to all AI stakeholders in the Kingdom. They set out seven principles and define roles inside an entity, including a Responsible AI Officer and an AI System Assessor. Registration with SDAIA under the principles is optional.

The **AI Adoption Framework** (SDAIA, version 2, May 2025) is a guiding reference for government and private entities. Among other things it describes a dedicated AI office as a strategic step.

The **National AI Risk Management Framework** (SDAIA, version 1, April 2026) is advisory. It gives a five-step method, from defining context and scope to follow-up and review, and it is the document that speaks most directly to this essay: decision owners, points of approval, review, objection and stopping, a change plan, and reassessment after substantial change.

The **Responsible AI Policy** is a draft. SDAIA published it for public consultation in April 2026, and I have found no announcement of its approval as of late December 2026. As drafted, it proposes that the AI office in each government entity write an internal governance policy, register AI products and run regular internal assessments, and that every AI agent have a named responsible party. Those are proposals in a draft and may change before adoption.

Alongside these, the Personal Data Protection Law is binding, and it governs the processing of personal data within its scope, including processing by AI systems.

Taken together, the documents set out what an institution should define: roles, risk levels, decision points, reviews. They leave to each institution what only it can settle. Which named officials hold each of the six decisions. What evidence is sufficient in its own setting. What would reopen an authorization. And they leave to it the work that follows definition, which is to exercise those decisions and keep a record that it did. A national framework can describe a decision owner. Only the institution can appoint one and stand behind what that person decides.

## What governance is for

None of this is an argument for more control. I have argued in [“Technology Leadership in the Age of AI”](../technology-leadership-in-the-age-of-ai/) that good governance speeds work up, because it settles in advance the questions that would otherwise be argued on every project. The purpose here is the same: an institution that can use AI with confidence because it knows who decided, on what, and whether that still holds.

## Seven questions for a board

1. For our most consequential AI system, who, by name, may approve, deploy, monitor, challenge, restrict and withdraw it?
2. Which of those rights has been used in the past year, and where is that recorded?
3. Is the person who may challenge or withdraw the system independent of those who built or sponsored it?
4. What evidence did its approval rest on, who produced it, and would an outside reviewer accept it?
5. On what grounds was it authorized (purpose, conditions, risks accepted, owner), and where are they written down?
6. Which of those grounds has changed since, and who decided that the authorization still stands?
7. If the accountable owner left tomorrow, who would hold these decisions the next morning?

## Evidence and limits

This essay mixes four kinds of statement, and they should not be confused.

**Personal experience.** The account of the national technology company is my own, covers August 2024 to March 2026 only, and says nothing about that organization before or since. My teaching of Design by Contract is likewise my own account.

**Published facts.** Descriptions of the Saudi documents, the EU AI Act, the two NIST publications and the US banking guidance follow the published texts listed below. ISO/IEC 42001 is a paid standard. I relied on the identical national adoption published by the Bureau of Indian Standards and did not consult every annex.

**Professional interpretation.** The three stages, the six decisions, the tests of assigned, exercised and sustained, and the three applications in the review section are my reading of what governing AI requires. They are not findings from a study.

**A proposed framing.** The continuing validity of an AI authorization is terminology I propose for applying an established idea, ongoing authorization, to the grounds on which AI systems are approved. It has not been tested in practice, and I make no claim that it is new to the literature.

*Disclosure: I served as General Manager of the SDAIA Academy from March to November 2026. This essay describes SDAIA’s published documents and does not evaluate them. Nothing here draws on internal information.*

## Sources

- SDAIA, National AI Risk Management Framework (الإطار الوطني لإدارة مخاطر الذكاء الاصطناعي), SDAIA-P145, version 1, April 2026; and the announcement of its launch, July 14, 2026, as carried by the Saudi Press Agency.
- SDAIA, [AI Ethics Principles](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf), SDAIA-P114E, version 1, May 2025.
- SDAIA, [AI Adoption Framework](https://sdaia.gov.sa/en/SDAIA/about/Files/AIAdoptionFramework.pdf), SDAIA-P121, version 2, May 2025.
- SDAIA, [draft Responsible AI Policy](https://istitlaa.ncc.gov.sa/ar/Transportation/NDMO/ResponsibleAIPolicy/Pages/default.aspx), Istitlaa public consultation platform, 2026.
- European Union, [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng/pdf) (Artificial Intelligence Act), consolidated text of July 27, 2026: Articles 3(23), 9, 43(4) and 72.
- National Institute of Standards and Technology, [AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) (NIST AI 100-1), January 2023.
- ISO/IEC 42001:2023, Information technology, Artificial intelligence, Management system; consulted through the identical Indian Standard IS/ISO/IEC 42001:2023.
- Board of Governors of the Federal Reserve System, Office of the Comptroller of the Currency and Federal Deposit Insurance Corporation, [Revised Guidance on Model Risk Management](https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf), SR 26-2, April 17, 2026.
- National Institute of Standards and Technology, [Risk Management Framework for Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-37r2.pdf), Special Publication 800-37, Revision 2, December 2018: the authorizing official, ongoing authorization (Appendix F).

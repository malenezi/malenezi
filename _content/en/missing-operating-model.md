---
title: From AI Adoption to Enterprise Transformation: The Missing Operating Model
slug: missing-operating-model
language: en
type: cornerstone
theme: AI Strategy & Transformation
collection: ai-adoption-to-institutional-value
evidence: practitioner-analysis
first_published: 2026-12-29
original_venue: 
original_url: 
updated: 
counterpart_slug: 
research: []
merged_from: []
pillars: [enterprise-ai-and-transformation]
summary: Eight in ten people say AI has made them more productive. Fewer than four in ten organizations can find it in their earnings. What sits between those two numbers is an operating model, and most enterprises have not built one.
---

McKinsey has surveyed companies on their use of AI for a decade. Its 2026 edition, fielded in May and June across 97 countries, contains two numbers that belong side by side. [Eighty percent of respondents say AI has improved their individual productivity](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai). And 37% say AI has contributed positively to their organization's earnings before interest and taxes, a share the authors describe as essentially unchanged from the year before.

Everything else in the survey moved. The share reporting that AI is scaling across the enterprise rose from 38% to 44%. Use in three or more business functions rose from 51% to 56%. Among large organizations, the share scaling AI agents rose from 27% to 40%. The one line that stayed flat is the one a board cares about.

::: evidence
figure: 37%
measures: Share of survey respondents who say AI use contributed positively to their organization's EBIT, essentially unchanged from 2025
source: McKinsey & Company, The State of AI in 2026: On the Road to ROI
url: https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai
year: 2026
caveat: Online survey of 1,719 participants in 97 countries, fielded May 4 to June 8, 2026, weighted by each country's share of global GDP. Responses are self-reported perceptions, not audited financial results, and respondents are not a census of enterprises. Only 6% attribute 5% or more of EBIT to AI and call the impact significant.
reading: Adoption, scaling and personal productivity all rose in a year while reported enterprise earnings impact did not. Whatever converts individual gains into institutional results is not being supplied by adoption itself.
:::

I have written about parts of this gap before. [The Absorption Problem](../absorption-problem/) argued that the constraint had moved from what individuals know to what organizations can absorb. [Who Decides, on What Evidence, and for How Long](../who-decides-on-what-evidence-and-for-how-long/) set out the decisions that governing an AI system requires. A more recent essay argued that [the organization chart itself](https://medium.com/@malenezi/your-org-chart-is-killing-your-ai-strategy-5d9b8f106b51) is designed for a way of working that AI is replacing.

This essay is about the piece that connects them. Between an AI strategy and an AI result there has to be a standing arrangement that says who owns the outcome, who pays for it, who may decide, and how anyone will know it worked. That arrangement is an operating model. My argument is that most enterprises have adopted AI without building one, and that this, more than any technical limit, explains the flat line.

## Where the productivity goes

Start with what the 80% figure means. A person finishes a draft faster, summarizes a document in a minute, writes code with fewer false starts. The gain is real and it belongs, in the first instance, to that person. They may use it to do more work, to do the same work with less strain, or to do something else.

For the gain to reach the institution, several things have to happen that no individual can arrange. The workflow around the task has to change so that the faster step does not simply wait at the next slow one. Capacity that is released has to be redirected by someone with the authority to redirect it. The cost of the tools has to be set against a result. And someone has to be answerable for whether any of this occurred.

The survey points the same way. Nearly three-quarters of McKinsey's high performers report fundamentally redesigning workflows, against about one-quarter of everyone else, and high performers are twice as likely to have defined processes for measuring impact. These are self-reported associations in a small group, 6% of respondents, and they do not prove cause. But they describe organizations that treat AI as a change to how work is arranged, and that have someone in a position to arrange it.

Without that, an enterprise gets what I would call private productivity: thousands of individual improvements that are genuine, unrecorded, and invisible in the accounts.

## What an operating model is

The term is used loosely, so I will be specific about what I mean.

An AI strategy states what the institution wants AI to achieve. A governance policy states the rules. A center of excellence is a team. A platform is a set of shared technology. An enterprise can have all four and still have no answer to a plain question from its chief executive: for this particular workflow, who owns the result, whose budget carries the running cost, who can change or stop the system, and what evidence will show that it is working?

An operating model is the set of standing answers to those questions, applied the same way across the enterprise so that each new use of AI does not have to negotiate them from the beginning. It has four parts.

## 1. Ownership: the outcome belongs to the business

The most common arrangement I see described is that AI belongs to the technology function or to a dedicated AI team, and the business is its customer. That places accountability for a business result with people who control neither the workflow nor the staff who perform it.

In a working model, each AI-enabled workflow has a named owner in the line of business, accountable for the outcome in the same way they are accountable for the rest of their operation. The AI function is accountable for something different: that the platforms, data access, standards and evaluation the owner depends on exist and work.

The rise of the chief AI officer is the visible sign that enterprises feel this gap. A study by the IBM Institute for Business Value with the Dubai Future Foundation and Oxford Economics, fielded in early 2025, found that [26% of organizations had a CAIO, up from 11% in 2023](https://www.ibm.com/downloads/documents/us-en/1379d32d7fdaec18), that 57% of CAIOs report to the chief executive or the board, and that 61% control the organization's AI budget. A [later IBM article](https://www.ibm.com/think/news/rise-chief-ai-officer) cites a 2026 study putting the share with a CAIO at 76%. The two figures come from different surveys, and the article does not give the sample or method for the second, so I would not read the jump as a measured trend.

A title is not a model. A CAIO who owns every AI outcome becomes the place where business accountability goes to rest. A CAIO who owns the conditions for success, and holds business owners to their outcomes, is doing the job the role exists for.

## 2. Structure: what sits at the center and what does not

The second question is where the work is done. There are three broad answers: centralized in one team, decentralized across business units, or a hub-and-spoke arrangement in which a central function sets shared foundations and business units carry delivery.

The IBM study offers one of the few published comparisons. CAIOs who lead centralized or hub-and-spoke models report 36% higher return on AI investment than those in decentralized models, and say they move about twice as many pilots into production. The same study found that 60% of organizations were still investing primarily in pilots and that only 25% of AI initiatives had delivered the return expected of them since 2023. These are self-reported figures from 624 respondents, the study does not publish definitions of the models, and a vendor with an interest in the answer conducted it. I treat it as an indication and nothing firmer.

It does fit a pattern that is easy to reason through. Fully decentralized AI produces duplicated platforms, inconsistent controls and pilots that cannot be compared. Fully centralized AI produces a queue, and a team that is distant from the work it is supposed to change. The useful question is therefore which things must be held in common and which must be held close to the work.

My reading is this. The center should hold what is expensive to duplicate and dangerous to vary: platforms and model access, the governed route to enterprise data, standards for evaluation and security, the register of systems in use, and the rules for what an agent may do. The business units should hold what cannot be understood from the center: the workflow, the outcome, the people, and the decision to adopt or withdraw. Whether an enterprise calls this hub-and-spoke or federated matters less than whether the two lists are written down.

## 3. Funding: from projects to running costs

Pilots are funded as projects. A sum is approved, a team is assembled, a demonstration is delivered. This suits experiments and it is badly suited to operations, for two reasons.

The first is that an AI system in production has a running cost that grows with use. McKinsey's 2026 survey finds that about one in five respondents say AI operating costs, including the cost of tokens, already constrain their use, and that 28% spend more than a tenth of their technology budget on AI. An enterprise that has budgeted for building and not for running discovers this after adoption succeeds, which is the worst moment to discover it.

The second is that project funding ends when the project does, and so does attention. Nobody is funded to redesign the workflow, retrain the people or track the benefit, because those were never in the project.

The economic logic of an operating model is simple to state. Fund workflows, not tools. Put the running cost in the budget of the person who owns the outcome, so that cost and benefit meet in one place. Record the expected benefit before the money is spent and review it on a fixed date. Where a benefit is claimed, say whether it is a cost avoided, revenue gained, quality improved or risk reduced, and what evidence would show it. I have set out a simple benefits register for this purpose in the workbook that accompanies [From Digital Transformation to Institutional Capability](../../ai-strategy/institutional-capability/).

I am deliberately not offering a figure for what share of an AI budget should go to change as against technology. Published ratios exist, they differ, and I have not seen one whose method I could examine closely enough to repeat.

## 4. Accountability and proof

The fourth part is the one that makes the other three hold. For each AI system that touches a consequential decision, someone must be able to approve it, someone must be able to withdraw it, and the grounds for both must be recorded. I described these decisions in detail in [Who Decides, on What Evidence, and for How Long](../who-decides-on-what-evidence-and-for-how-long/), and a one-page version is in [Six Decisions, One Page](../six-decisions-one-page/).

Proof is the half that is usually missing. An enterprise that cannot show what changed after an AI system went into use has activity and no evidence of value. The measure does not need to be elaborate. It needs to exist before deployment, to be owned by the outcome owner, and to be looked at on a date that was set in advance.

## A test for the executive committee

Choose one AI use that is already in production and ask five questions.

1. Who, by name, is accountable for the business result of this use?
2. Whose budget carries its running cost, and do they also hold the benefit?
3. What does the central function provide for it, and what has the business unit kept?
4. Who can withdraw it tomorrow, and on what evidence would they?
5. What did we say it would achieve, when did we last check, and what did we find?

If the answers come quickly and agree with each other, there is an operating model, whatever it is called. If each answer comes from a different person, or does not come, the enterprise has adoption without one.

## Evidence and limits

**Evidence.** The adoption, productivity, earnings and cost figures are from one survey, McKinsey's 2026 State of AI. It records what 1,719 respondents report about their own organizations. It is not an audit, and "contributed positively to EBIT" is a low bar. The figures on chief AI officers and operating models are from an IBM Institute for Business Value study of 624 respondents in 22 countries, fielded in the first quarter of 2025. Both sources are published by firms that sell AI services.

**Analytical reading.** The idea of private productivity, the four parts of an operating model, and the division between what the center and the business units should hold are my interpretation of that evidence and of my own work in technology governance. They are not findings from a study.

**Proposition.** The funding rules and the five questions are recommendations. They have not been evaluated as a set in an institution.

**What I am not claiming.** I am not claiming that a centralized structure causes higher returns, that appointing a chief AI officer improves results, or that an operating model guarantees value. The published evidence supports association at most.

## Sources

- McKinsey & Company (2026). [The State of AI in 2026: On the Road to ROI](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai). McKinsey Global Survey, fielded May 4 to June 8, 2026; 1,719 participants in 97 countries.
- IBM Institute for Business Value, Dubai Future Foundation and Oxford Economics (2025). [Solving the AI ROI Puzzle: How Chief AI Officers Cut Through Complexity to Create New Paths to Value](https://www.ibm.com/downloads/documents/us-en/1379d32d7fdaec18). Published July 2025; 624 respondents in 22 countries and 21 industries, fielded in the first quarter of 2025.
- IBM (2026). [The rise and ROI of the chief AI officer](https://www.ibm.com/think/news/rise-chief-ai-officer). IBM Think, April 27, 2026. Cited for the 76% figure only; sample and method are not stated in the article.

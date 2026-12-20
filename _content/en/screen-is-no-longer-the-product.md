---
title: The Screen Is No Longer the Product
slug: screen-is-no-longer-the-product
language: en
type: essay
theme: AI Strategy & Transformation
collection: governing-ai-agents
evidence: practitioner-analysis
first_published: 2026-12-06
original_venue: Medium
original_url: https://medium.com/@malenezi/the-screen-is-no-longer-the-product-924eb58b5593
updated: 
counterpart_slug: 
research: []
merged_from: []
summary: Agentic AI is not killing enterprise software. It is moving the value somewhere most organizations are not yet looking.
---

*Agentic AI is not killing enterprise software. It is moving the value somewhere most organizations are not yet looking.*

For twenty years, enterprise software competed on the screen. The vendor with the cleaner dashboard, the smarter form, and the longer feature list won the deal. Users logged in, clicked through workflows, and the seat count grew with headcount.

That bargain is coming apart. When an agent can read a ticket, query the CRM, update the ERP, and draft the customer reply without anyone opening an application, the screen stops being where work happens. In July 2026, Gartner put a number on it: up to **$234 billion** of enterprise application spending exposed to what it calls *agentic arbitrage* by 2030, roughly 20% of enterprise SaaS spending.

The popular reading is that SaaS is dying. I think that reading is wrong, and acting on it is expensive. Systems of record are not going away. What is changing is who controls the layer above them: the layer that decides what an agent knows, what it is allowed to do, and who answers for the result.

That layer is the **agentic control plane**, and it is where the next decade of enterprise software will be won or lost.

## From systems of record to systems of action

Enterprise software has already been through three generations, and each one moved a little more of the work from people to software.

Systems of record digitized transactions but left every step to a human. Cloud SaaS made those systems accessible and automated the predictable paths. The copilot wave added language and recommendations, yet a person still had to read the suggestion and click the button.

Systems of action break that pattern. An agent receives an objective, plans the steps, calls the tools, checks the result, and escalates only what needs human authority. The work itself changes hands.

The shift is already in vendor roadmaps. In 2025, Gartner predicted that 40% of enterprise applications would include task-specific agents by the end of 2026, up from less than 5% at the time.

Notice what stays constant across all four columns: the system of record. Agents do not replace the general ledger or the employee master file. They need them more than ever, because an agent acting on bad data does damage at machine speed.

## The interface stops being the product

Traditional SaaS is built on deterministic CRUD workflows, relational schemas, and a person navigating screens. Agentic AI adds a probabilistic execution layer on top of that deterministic core. The forms do not disappear, but they stop being the main way work gets done.

In practice, three interaction modes replace most of the clicking:

- **Intent:** a person states a goal in plain language and the agent works out the steps.
- **Events:** a background trigger, such as a late shipment or a failed payment, starts the work with no human prompt at all.
- **Exception queues:** people review only the cases the agent could not or should not resolve alone.

This is what people mean by *headless SaaS*. When agents read and write through APIs, the application’s interface loses its monopoly on user attention. A vendor that does not expose rich, granular, low-latency APIs risks becoming a database behind someone else’s orchestration layer.

The resulting architecture is a stack, and the important question is which layers the enterprise owns.

Three layers matter most. The context layer decides what an agent knows. The orchestration layer decides which agent does what, and in what order. The governance plane decides what any agent may touch, and records what it did. If a vendor owns all three, the vendor owns your operating model. If you own them, vendors become interchangeable execution engines.

## Context, not features, is the moat

Earlier this year the *SaaS-pocalypse* became a popular story: if coding agents can rebuild any feature on demand, application software collapses into a commodity. The story contains a real insight wrapped in a wrong conclusion.

The real insight is that features are cheap now. A product that is a thin wrapper around one capability, whether a form builder, a report generator, or a routing rule, can be replicated in an afternoon. Vendors whose value is a pile of disconnected features are genuinely exposed.

The wrong conclusion is that everything else is cheap too. Three things are not:

- **Operational context.** Clean, permission-aware enterprise state: historical decisions, domain ontologies, and entity graphs that link a customer in the CRM to the same customer in billing and support. Models are converging in capability. Your context is not available to your competitors.
- **Ownership of the workflow.** The vendor that runs an end-to-end outcome, from intake to resolution to audit, is hard to displace. The one that owns a single step is easy to route around.
- **Trust infrastructure.** Compliance, permissions, audit trails, and accountability are slow to build and painful to migrate. They do not come with a model.

This is why domain-bound agents are winning over general-purpose ones in critical workflows. A procurement agent that knows your approval matrix, supplier history, and contract terms is useful on day one. A general assistant with broad access and no grounding is a liability.

The practical test for any SaaS product, yours or a vendor’s, is simple: if an agent could reach every one of its functions through an API, what would still be worth paying for? Whatever survives that question is the moat.

## Seats do not fit agents

Per-seat pricing assumed that more users meant more value. Agents break that assumption from both ends.

If one supervisor and ten agents can do the work of fifty operators, a seat-based vendor either loses most of its revenue or charges for agents as if they were people. Neither holds for long. Gartner’s Brocklehurst put it plainly when the $234 billion estimate came out: agentic systems break tThree layers matter most. The context layer decides what an agent knows. The orchestration layer decides which agent does what, and in what order. The governance plane decides what any agent may touch, and records what it did. If a vendor owns all three, the vendor owns your operating model. If you own them, vendors become interchangeable execution engines.he link between user growth and revenue growth.

The market is answering with a mix rather than a single replacement: a platform subscription, plus agent capacity or consumption, plus transaction fees, plus outcome-based arrangements for work that can be measured cleanly, such as a resolved support case.

Outcome pricing sounds like the obvious winner, but it carries a hard operational problem. Someone has to define what counts as a “resolution,” count it, attribute it, and audit it. Most billing stacks were built to count logins, not verified outcomes. Until both sides trust that measurement, outcome pricing stays a negotiation rather than a model.

For CIOs, this shifts the forecasting problem. Seat licenses were predictable and wasteful. Consumption is efficient and volatile. Budget caps per agent, per workflow, and per vendor will become as important as the contract itself.

## Capability is not authority

The most dangerous assumption in agentic AI is that an agent able to do something is therefore allowed to do it. Two short rules capture the problem:

**Capability is not authority.** An agent may have the technical access to post a journal entry. That does not mean the organization has delegated it the right to.

**Confidence is not evidence.** An agent’s certainty about a recommendation says nothing about whether the data underneath it is reliable.

Identity frameworks such as OAuth and SAML were designed around people with fairly static permissions. Agents are non-human actors whose access needs to change task by task. Running them on broad service accounts with admin rights is the agentic version of sharing one password across the whole department.

The pattern that works keeps the model’s judgment and the organization’s authority in separate places.

Three engineering rules follow from this design:

1. **Least-privilege delegation.** Every tool call carries a scoped, short-lived token that inherits the requesting user’s role- and attribute-based permissions, never more. Agents get their own identities, with traceable actions and a revocation path.
2. **Deterministic gates around probabilistic plans.** Financial postings, HR actions, and customer communications pass hard checks, such as schema validation, spend thresholds, idempotency keys, and mandatory sign-off, enforced by code the model cannot talk its way past.
3. **End-to-end lineage.** An audit must show not just which API fired, but which retrieved document, prompt state, and reasoning step led the agent to change an enterprise record.

Zero-trust thinking applies directly: treat every agent action as an identity event evaluated before execution, with outcomes that include allow, deny, degrade, review, and quarantine. Trust in an agent is not granted once at onboarding. It is earned continuously, against evidence.

## The maturity gap

The adoption headlines and the production reality tell two different stories, and the distance between them is mostly a governance problem.

The top of the chart is experimentation. McKinsey found that 88% of organizations use AI in at least one function, and Gartner found that 75% of IT application leaders are piloting or deploying some form of agent. The bottom is where real autonomy lives, and it is thin: only 23% are scaling an agentic system anywhere, usually in one or two functions.

The reasons are not about model capability. In the same Gartner survey, 74% of leaders said agents represent a new attack vector, only 19% had high trust in their vendors’ hallucination protection, and just 14% reported real alignment between IT, business users, and leadership on what AI should solve.

Gartner’s earlier warning puts a price on the gap: it expects over 40% of agentic AI projects to be canceled by the end of 2027, citing escalating costs, unclear business value, and inadequate risk controls. Those three causes map almost exactly onto the economics, context, and governance problems in this article.

## Five moves for enterprise technology leaders

None of this requires a big-bang replacement program. It requires deciding, deliberately, which parts of the stack you will own.

**1. Map your portfolio by function, not by vendor.** For each major system, separate the part that is a genuine system of record from the part that is a workflow wrapper. The record is durable. The wrapper is where agents will compete, and where you should expect to pay less over time.

**2. Make API and MCP exposure a procurement requirement.** Any new SaaS contract should guarantee granular, documented, low-latency access through APIs and standard tool protocols such as the Model Context Protocol. A vendor whose capabilities are reachable only through its own screens or its own embedded agent is building a walled garden around your data.

**3. Invest in context before agents.** Clean entity resolution, permission-aware retrieval, documented business rules, and a record of past decisions will outlast any agent framework you choose this year. Agents without trustworthy context automate confusion.

**4. Stand up one control plane before agent sprawl sets in.** Every major vendor now ships its own embedded copilot or agent, and each one arrives with its own identity model and its own logs. Centralize agent identity, policy enforcement, observability, cost attribution, and budget caps in a single plane that sits above the vendors, while leaving teams free to choose execution tools.

**5. Start with bounded, measurable outcomes.** Pick high-volume work with a clear definition of done, such as tier-1 service resolution, invoice matching, or data stewardship. Grade the business process, not the model. Expand autonomy only as the evidence supports it, and keep human sign-off wherever money, employment, or customers are involved.

## From Software as a Service to Software as an Agentic Service

SaaS is not dying. It is being demoted from the place where work happens to the place where work is recorded and executed. That is a less glamorous role, and for many vendors a less profitable one, but it is not a disappearance.

What replaces the screen as the center of gravity is a trusted execution layer: the combination of context, orchestration, identity, and policy that connects enterprise knowledge, applications, agents, and human authority. Enterprises will increasingly buy intelligent execution rather than application functionality. Call it *Software as an Agentic Service*.

This is a direction, not a finished transition. Work that depends on human judgment, regulated approvals, and real collaboration will keep substantial human-facing software for years. But the strategic question has already changed.

It is no longer “which vendor has the best embedded AI?” It is this:

> ***Who owns the context, the identity, and the control plane that our agents run on?***

If the answer is “our vendors,” you are renting your operating model. If the answer is “we do,” every vendor becomes a replaceable engine, and the enterprise keeps the one asset that agents cannot commoditize: knowing what should be done, and who is allowed to do it.

## Sources

- Gartner, [“Gartner Says $234 Billion in Enterprise Application Software Spend Is at Risk from Agentic AI”](https://www.gartner.com/en/newsroom/press-releases/2026-07-01-gartner-says-us-dollars-234-billion-in-enterprise-application-software-spend-is-at-risk-from-agentic-artificial-intelligence), July 1, 2026.
- Gartner, [“Gartner Survey Finds Just 15% of IT Application Leaders Are Considering, Piloting, or Deploying Fully Autonomous AI Agents”](https://www.gartner.com/en/newsroom/press-releases/2025-09-30-gartner-survey-finds-just-15-percent-of-it-application-leaders-are-considering-piloting-or-deploying-fully-autonomous-ai-agents), September 30, 2025.
- Gartner, [“Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027”](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027), June 25, 2025.
- Gartner, [“Gartner Predicts 40% of Enterprise Apps Will Feature Task-Specific AI Agents by 2026”](https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025), August 26, 2025.
- McKinsey & Company, [“The State of AI in 2025: Agents, Innovation, and Transformation”](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai), November 2025.

---
title: The Future of Software Engineering in the Age of AI: Rethinking Talent, Engineering and Innovation in Saudi Arabia
slug: future-of-software-engineering-saudi-arabia
language: en
type: essay
theme: Institutional & Human Capability
collection: institutional-and-national-capabilities
evidence: practitioner-analysis
first_published: 2026-12-22
original_venue: 
original_url: 
updated: 
counterpart_slug: future-of-software-engineering-saudi-arabia
research: []
merged_from: []
summary: Code is becoming cheap. The Kingdom's opportunity lies in engineers and institutions that can specify, verify and own what intelligent systems produce.
---

In April 2024, I published an essay on the future of software engineering in Saudi Arabia. Its diagnosis was sound: a shortage of skilled engineers, insufficient investment in research and development, limited venture funding, and considerable dependence on technologies developed elsewhere. Its recommendations were equally familiar: expand training, establish innovation hubs, strengthen partnerships, and increase investment.

Two and a half years later, I would retain much of that diagnosis but fundamentally change the prescription.

The emergence of generative Artificial Intelligence (AI), large language models (LLMs), and increasingly capable AI agents has changed the economics and practice of software development. The production of code is becoming faster, cheaper, and increasingly automated. Yet the ability to determine precisely what a system should do, establish whether it actually does it, and take responsibility for its behavior remains difficult and valuable.

This distinction changes how we should think about software engineering and, more importantly, how Saudi Arabia should develop its software engineering capabilities.

The challenge is no longer simply to produce more programmers. It is to develop engineers, organizations, and institutions capable of directing intelligent systems and owning the outcomes they produce.

This essay examines three interconnected dimensions: talent, engineering, and innovation. It distinguishes between evidence from published research, observations drawn from my professional experience, and recommendations concerning the future direction of Saudi Arabia.

## The profession is changing shape, not disappearing

There is considerable discussion about whether AI will replace software engineers. I believe this question is framed too narrowly.

The more important question is how the nature and distribution of engineering work are changing.

In my recent essay, [Software Engineering Was About Coding](../software-engineering-was-about-coding/), I challenged the familiar argument that software engineering was never really about coding. Coding was a substantial part of the profession. It consumed significant working hours and provided an essential means through which engineers developed their understanding of systems, debugging, architecture, and software quality.

AI is changing this reality. Developers increasingly delegate implementation activities to intelligent tools while retaining responsibility for reviewing, integrating, and validating their outputs.

My review of 48 influential peer-reviewed studies published between 2016 and 2026 reached a cautious conclusion: evidence concerning AI's impact on software engineering productivity remains contradictory, both in magnitude and direction. Benefits depend heavily on the task, developer experience, organizational context, and engineering practices ([Alenezi, 2026](https://arxiv.org/abs/2606.12986)).

Consequently, quoting a single productivity improvement as representative of the entire software engineering profession is misleading.

Nevertheless, an important transition is becoming visible. Engineering work increasingly involves specifying intent, coordinating AI systems, evaluating generated outputs, and verifying system behavior.

The engineer's value is therefore shifting from code authorship alone toward engineering judgment and accountability for outcomes.

Employers are reaching the same view. In the World Economic Forum’s Future of Jobs Report 2027, about a quarter of employers (24%) expect the use of programming skills to fall by 2032. Asked which new kinds of work AI will create, 28% describe directing and supervising AI agents, and 19% describe verifying, testing and correcting what AI produces ([World Economic Forum, Future of Jobs Report 2027](https://www.weforum.org/publications/the-future-of-jobs-report-2027), pp. 7 and 93).

## The emerging apprenticeship problem

One consequence deserves particular attention.

Senior engineering judgment is developed through experience. Engineers learn by implementing small features, fixing defects, reviewing code, understanding production failures, and gradually taking responsibility for increasingly complex systems.

AI is increasingly capable of performing many of these entry-level activities.

This creates a potential apprenticeship problem. If organizations substantially reduce junior recruitment because AI can perform routine programming tasks, they may undermine the development pipeline that produces future senior engineers.

The same report shows the tension clearly. Early-career talent is the pool employers most often name as growing in strategic importance, cited by 49%. Yet more than one in three young workers worldwide are in occupations with medium-to-high exposure to AI-driven change in their tasks ([World Economic Forum, Future of Jobs Report 2027](https://www.weforum.org/publications/the-future-of-jobs-report-2027), pp. 7 and 94). Employers want the next generation and are automating the work that used to train it.

For a country still strengthening its engineering workforce, this challenge deserves particular attention. Saudi Arabia needs experienced engineers who can direct and evaluate increasingly autonomous systems, but it must also preserve the opportunities through which the next generation develops that expertise.

The profession is not disappearing. However, its career pathways, skills, responsibilities, and mechanisms for developing expertise must be reconsidered.

## Education: the curriculum was behind before AI arrived

AI has exposed weaknesses in software engineering education that existed long before generative AI became widely available.

In research conducted with two colleagues, we evaluated a software engineering program against version 4 of the Software Engineering Body of Knowledge (SWEBOK).

Our case study identified underrepresentation of several important knowledge areas, including software maintenance, software processes, configuration management, software construction, and software engineering economics. We also found limited course coverage of emerging areas such as software security and software engineering operations ([Zarour, Alenezi and Akour, 2025](https://doi.org/10.24138/jcomss-2024-0088)).

This was a case study of a particular program, not a national assessment. Nevertheless, its findings raise an important question about the structure of software engineering education.

The areas that were underrepresented are precisely those that become increasingly important when code production becomes inexpensive. Software systems succeed or fail not simply because they are implemented, but because they are maintained, operated, secured, governed, and managed economically.

During my years as department chair and subsequently as dean responsible for quality assurance at Prince Sultan University, I observed that accreditation cycles and curriculum review processes often encourage adding new subjects without sufficiently reconsidering existing content. The result can be a curriculum that emphasizes constructing programs while giving insufficient attention to verification, operation, maintenance, and economics.

Adding AI courses to an existing software engineering degree will not solve this problem.

In a 2026 paper on educating engineers for agentic AI, I proposed a competency-based approach that emphasizes specification, critical evaluation, AI-agent orchestration, collaboration, and ethical judgment ([Alenezi, 2026](https://arxiv.org/abs/2607.29610)).

These competencies should complement, not replace, foundational knowledge in algorithms, data structures, software architecture, databases, operating systems, and software quality.

That paper is a conceptual synthesis, not an experiment, and I present it as a proposal. A year-by-year version of the curriculum is in [From Code Producers to System Stewards](../rebuilding-the-bsse/).

However, curriculum transformation must begin with assessment.

If students can demonstrate competence simply by submitting code generated by AI, universities cannot confidently establish what those students actually understand or can independently accomplish.

Assessment must therefore emphasize problem formulation, design reasoning, code comprehension, verification, oral defense, and the ability to explain and justify engineering decisions.

Employers are already acting on their doubts. The share who treat a university degree as a relevant way to assess skills has fallen to 23%, about half its 2023 level, while apprenticeships have returned as a source of talent ([World Economic Forum, Future of Jobs Report 2027](https://www.weforum.org/publications/the-future-of-jobs-report-2027), p. 7). A degree that cannot show what its holder can do without assistance will keep losing ground.

The objective is to graduate engineers who can build, direct, evaluate, and take responsibility for intelligent software systems.

## Practice: the main constraint was not the tools

Before AI, the clearest test of engineering maturity in a software organization was whether it could deliver changes quickly and safely, the set of practices known as DevOps. I have studied its adoption in the Kingdom twice.

In 2022, through a literature review and interviews, I found that the main obstacles were weak support from management and the absence of supporting regulation ([Alenezi, 2022](https://arxiv.org/abs/2204.09638)). In 2025, with two co-authors, I surveyed 308 members of software teams in Saudi Arabia. Most understood the concepts. About half said their organization had adopted the practices, and many did not know whether it had. The barriers they named were gaps in knowledge, reluctance to change, and too little training ([Alfawzan, Alenezi and Akour, 2025](https://doi.org/10.63332/joph.v5i4.1130)).

Most of those barriers are not technical. The tools were already in common use. What was missing was leadership attention, shared knowledge of the organization’s own practices, and time to learn.

This matters for what comes next. AI-assisted and agentic development places more weight on exactly the disciplines that DevOps demands: automated testing, traceable changes, clear ownership, and fast feedback. An organization that could not adopt them when humans wrote all the code will not acquire them by buying AI tools. It will produce more code, faster, with the same weak controls. I describe the engineering response, which starts from written specifications instead of prompts, in a separate paper ([Alenezi, 2026](https://arxiv.org/abs/2607.16680)).

The model in that paper treats the specification as the authoritative source: a structured statement of what the system must do, against which AI generates code and automated checks validate the result. It defines levels of rigor, so that a prototype is not held to the standard of a payment system, and it ties generation, verification and governance into one loop. It is a reference framework drawn from the literature, not a field trial. I offer it because it turns the lesson of the DevOps studies into practice: discipline first, tools second.

For a team lead, the practical test is short. Can the team state, in writing, what the system must do? Can it show evidence that the system does it? Can it trace any line of code, human or machine-written, to a requirement and an owner? A team that answers yes will gain from AI. A team that cannot will produce defects faster.

## Institutions: maturity before headcount

The 2024 essay named a shortage of skilled professionals as the first challenge. I would now put it differently. The binding shortage is of organizations that can use engineers well.

I have seen this from three seats. As chief information officer of a university, I learned that most of what a technology function delivers depends on decisions made before any code is written: what to build, what to buy, who owns the result. In technology governance at Tahakom, I saw that enterprise architecture and clear decision rights determined how much value the same engineers could produce. At the SDAIA Academy, I saw strong demand from institutions for trained people, and far less clarity about the roles those people would fill when they returned.

Four capabilities separate an institution that owns its software from one that rents it:

- **Architecture.** Someone inside the institution who can decide how systems fit together and say no to a vendor.
- **Specification.** The ability to write down what a system must do in terms precise enough to test.
- **Verification.** Independent evidence that the system does it, held by the institution and not only by the supplier.
- **Technical leadership.** Senior engineers with the authority to stop a release.

AI makes each of these more valuable, because it lowers the cost of everything else. I make the wider argument about leadership in [Technology Leadership in the Age of AI](../technology-leadership-in-the-age-of-ai/).

The employer data point the same way. In the Saudi Arabia profile of the Future of Jobs Report 2027, 65% of employers expect their workforce to grow by 2032, against 49% globally, and 75% rate human-capital constraints as of high or very high importance. Asked how they will turn AI adoption into productivity, they most often name building workforce skills (46%), and 40% name improving the quality of products and services, twice the global share ([World Economic Forum, Future of Jobs Report 2027](https://www.weforum.org/publications/the-future-of-jobs-report-2027), pp. 201-202). Demand for people is not the problem. The open question is whether organizations are built to convert skilled people into reliable systems.

## The Kingdom’s opportunity: from consumer to creator

The ambition in the 2024 essay was right: the Kingdom should create software and intellectual property that compete globally, not only consume them. What has changed is the route.

The starting position is strong. The National Strategy for Data and AI targets more than 20,000 data and AI specialists and experts by 2030, and SDAIA’s own report places the Kingdom 14th of 93 countries in the 2025 Global AI Index ([SDAIA strategy page](https://sdaia.gov.sa/en/SDAIA/SdaiaStrategies/Pages/NationalStrategyForDataAndAI.aspx); [State of AI in the Kingdom, 2026](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/State-of-AI.pdf)).

The pace of change is also faster here than elsewhere. Employers surveyed in Saudi Arabia expect about 26% of roles to be disrupted by 2032, against 23% globally, and 57% name generative and agentic AI as the trend most likely to transform their business. They expect 37% of workers’ core skills to change over the same period ([World Economic Forum, Future of Jobs Report 2027](https://www.weforum.org/publications/the-future-of-jobs-report-2027), pp. 201-202). An economy changing this quickly cannot wait a full degree cycle for its engineering capability to catch up.

What follows is my judgment, not a research finding. I believe four moves would matter more than any increase in the number of graduates.

**Count capability, not people.** National targets for specialists are useful, but a headcount does not tell you whether institutions can specify, verify and operate what those people build. A measure of engineering maturity in public and private organizations would be a better guide to where investment is needed.

**Protect the apprenticeship.** If organizations stop hiring junior engineers because AI does junior work, there will be no senior engineers in ten years. Government and large employers can treat supervised entry-level roles as a deliberate investment, with juniors assigned to verification, testing and operations, where judgment is formed.

**Buy in a way that builds.** Public procurement is the largest lever available. Contracts that leave the specification, the test evidence and the operational knowledge with the supplier produce dependence. Contracts that require them to be handed over, in a form the institution can use, produce capability. I develop this argument in [Institutional Memory Should Survive Every Model Upgrade](../institutional-memory/).

**Build where the Kingdom has knowledge others lack.** Global products come from deep knowledge of a hard problem. The Kingdom has such problems at national scale: managing the Hajj, digital government for tens of millions of users, energy operations, and services in Arabic. Software built to solve these well, with the evidence to prove it, is exportable. Generic software is not, because AI has made it cheap everywhere.

The other obstacles I listed in 2024 have not disappeared: investment in research and development, venture funding, and the retention of talent. I do not revisit them here, because none of them substitutes for institutional capability. Funding without engineering maturity buys more software that the buyer cannot verify or maintain.

## What I would say to the author of the 2024 essay

The 2024 essay ended by saying that a visionary approach could make Saudi Arabia a leader in the global software industry. I still hold the ambition. I no longer think vision is the scarce ingredient, or that training volume is.

The scarce ingredient is institutional: organizations that know what they want from software, can prove they got it, and keep the knowledge when the vendor or the model changes. AI will write a growing share of the code in every country. The countries that benefit most will be the ones whose institutions can direct it and answer for it. That is an engineering agenda, and it is within reach.

*Disclosure: I served as General Manager of the SDAIA Academy from March to November 2026 and as a professor and dean at Prince Sultan University until August 2024. This essay draws on published sources and my own research, and does not use internal information.*

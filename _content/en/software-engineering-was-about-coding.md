---
title: Software Engineering Was About Coding. Let’s Stop Pretending Otherwise.
slug: software-engineering-was-about-coding
language: en
type: essay
theme: Technology Leadership & AI-Native Engineering
collection: evidence-and-verification
evidence: practitioner-analysis
first_published: 2026-10-22
original_venue: Medium
original_url: https://medium.com/@malenezi/software-engineering-was-about-coding-lets-stop-pretending-otherwise-7aa4fbf85724
updated: 
counterpart_slug: 
research: []
merged_from: []
summary: The uncomfortable truth about AI, the future of our profession, and what the next generation of engineers must understand.
---

*The uncomfortable truth about AI, the future of our profession, and what the next generation of engineers must understand.*

## The comfortable lie

There is a sentence our profession reaches for every time a new AI coding tool arrives: “Software engineering was never about coding.” I have said it myself, in lecture halls and in boardrooms. It sounds wise. Lately, it sounds like anesthesia.

Writing code was never the whole job. But it was a substantial part of it. It consumed most of our working hours, it was how we learned everything else, and it was where much of our professional pride came from.

Today’s frontier models implement features, navigate unfamiliar repositories, propose architectures, and coordinate multi-step engineering work. It is not only graduates who feel the ground moving. Engineers with ten or fifteen years of experience feel it too.

That fear is rational. Rewriting our history to make it go away is not. An honest conversation about where software engineering is heading has to start by admitting what it was.

## What the evidence actually says

The data does not support panic. It does not support complacency either. It supports three uncomfortable observations at once.

**Adoption is near-universal; trust is conditional.** Stack Overflow’s 2026 Developer Survey drew more than 30,000 responses from 169 countries. Only 17.2% of respondents said they do not use AI tools at work. Yet just 6.6% would trust AI with an important decision, while nearly half trust its output when they can easily verify it. Developers have not handed over the job. They have handed over the typing and kept the checking.

**Productivity is real but hard to measure.** In early 2025, METR’s randomized trial found experienced open-source developers took about 19% longer with AI tools, even though they believed they had been sped up. When METR tried to repeat the study in 2026, it could not produce a clean result: too many developers refused to work without AI to serve as a control group. METR now believes developers are likely more sped up than in 2025. The lesson is not that AI is slow. It is that our own sense of speed is an unreliable instrument.

**The profession is growing while its front door narrows.** The U.S. Bureau of Labor Statistics still projects software developer employment to grow about 15% between 2024 and 2034. Indeed reports that software-development postings have recovered since early 2025, but 71% of the increase between May 2025 and May 2026 came from senior roles. In the first quarter of 2026, senior positions made up 69.3% of software-development postings, the highest share of any sector Indeed tracks.

Meanwhile, Stanford’s Digital Economy Lab found that, as of mid-2026, employment of 22-to-25-year-olds in highly AI-exposed occupations sits about 19% below where it would be had it kept pace with less-exposed peers. Experienced workers show no comparable gap. A Harvard study of roughly 62 million workers found the same pattern inside firms that adopted generative AI: junior employment fell relative to non-adopters while senior employment kept rising. In both studies, the mechanism was slower hiring, not layoffs.

These findings are not contradictory. A profession can grow while its entry-level pathway becomes dramatically harder to enter. That is the real story, and it is far more consequential than the headline debate about whether AI “replaces” developers.

## The second cope: “We’ll just move up to design”

Software engineering is the disciplined creation, evolution, and operation of software systems under constraints: technical, economic, and human. It spans understanding requirements, making architectural tradeoffs, implementing, testing, securing, and maintaining software across its life.

Coding sat at the center of that process. It was also the medium through which we learned every other part of it. We discovered why a design was fragile by implementing it. We learned about failure by debugging it at two in the morning.

When implementation started to automate, many of us retreated to a second comforting idea: engineers will simply move up to architecture and system design. That is also a cope. AI now drafts requirements, compares architectural options, generates test suites, and investigates production failures. No layer of the stack is guaranteed to remain exclusively human.

What remains scarce today is not a layer of the stack but a kind of responsibility. Someone has to decide what “correct” means for this system, in this organization, under these constraints, and then own the consequences when it fails. The shift is from personally producing engineering artifacts to defining outcomes, directing automated work, verifying results, and remaining accountable. I would not promise that even this will stay human forever. But it is where the scarcity sits now.

## How the profession will evolve

I expect four overlapping shifts. They are plausible trajectories, not guaranteed timelines.

1. **Implementation becomes cheap.** Boilerplate, standard integrations, routine features, and common refactoring will need far fewer human hours. Code stops being the scarce output.
2. **Specification becomes the interface.** Engineers will increasingly hand agents acceptance criteria, constraints, and curated repository context rather than instructions line by line. The quality of the output will track the precision of the intent.
3. **Verification becomes the bottleneck.** When generating code costs almost nothing, the volume of code explodes. Review, testing, security, and observability become where engineering time goes. The METR perception gap is a warning here: if we cannot trust our sense of our own speed, we certainly cannot trust our sense that unreviewed code is correct.
4. **Smaller teams will run larger systems.** Organizations will operate products with fewer traditional developers, supported by automated workflows and a smaller core of deep expertise.

The pace will differ by sector. A startup building a consumer app will move faster than a bank, a hospital, or a national infrastructure operator, where regulation, legacy systems, and the cost of failure slow everything down. That is not resistance to change. It is the reason engineering exists.

## The real crisis is the apprenticeship, not the job

The most important detail in the Stanford research is easy to miss. The decline for young workers is concentrated in roles built on codified knowledge: procedures that are documented, formal, and easy to check. Experienced workers in the same occupations are protected by tacit knowledge, the judgment that comes from years of seeing things go wrong.

Here is the problem. Tacit knowledge is built by doing codified work. Juniors became seniors by writing the boilerplate, fixing the small bugs, and absorbing hundreds of code reviews. That is exactly the work AI now absorbs first.

For any single company, skipping junior hiring is rational every quarter. For the industry, it is eating the seed corn. Every senior engineer of 2031 is a junior engineer of 2026. If no one hires them, no one will be there to review the agents.

So the right question is not whether AI can do junior work. It clearly can. The question is how we produce senior judgment when the traditional path to it has been automated.

## What young engineers should focus on

My advice is simple to state and hard to follow: learn programming deeply, but do not build your professional identity around writing code.

1. **Learn the fundamentals to judge, not to type.** Algorithms, data structures, operating systems, networks, databases, distributed systems, and security. You need them to recognize when an AI-generated solution is wrong, slow, or dangerous. You cannot verify what you do not understand.
2. **Write code without AI, on purpose.** Pilots still hand-fly the aircraft so that autopilot never becomes a dependency they cannot recover from. Build some systems from scratch. Debug without assistance. This is where your tacit knowledge comes from.
3. **Become fluent in agentic development.** Learn to specify requirements precisely, decompose problems, curate context, orchestrate agents, and build evaluation harnesses that test their output automatically.
4. **Master verification and operations.** Testing, CI/CD, observability, reliability, and secure deployment. In a world of abundant code, the engineer who can prove it works is worth more than the one who can produce it.
5. **Go deep in a domain.** Healthcare, finance, energy, logistics, government. AI is fluent in every framework. It is not fluent in the unwritten rules of your sector.
6. **Show proof of work.** Build systems that real people use. Be able to explain every consequential line, why it is there, and how it fails. That evidence now matters more than a certificate listing the tools you have tried.

## What institutions owe them

Putting the whole burden on twenty-two-year-olds is unfair. If the apprenticeship has broken, the institutions that relied on it have to rebuild it.

- **Universities** should treat specification and verification as core subjects, not electives. They should separate AI-free assessments, which build fundamentals, from AI-permitted ones, which build orchestration skill. And they should move more learning into studio and capstone work with real clients, real constraints, and real failure.
- **Employers** should treat junior hiring as an investment in their future senior bench, not a cost to optimize away. Entry-level roles need redesigning around review, testing, and supervised ownership rather than boilerplate.
- **Training academies and national capability programs** should credential judgment, not tool familiarity. A certificate that says someone used an AI assistant says little. Evidence that they caught its mistakes says a great deal.

## No comforting conclusion

I do not believe software engineering is ending. I also do not believe every software engineer will be fine.

Some responsibilities will disappear. Some positions will become economically hard to justify. New specializations will emerge, but not necessarily fast enough to absorb everyone displaced, and not necessarily in the same places.

We should stop defending the profession by rewriting its history. Software engineering was about coding. It was also about much more. AI is now transforming both.

Our future depends not on protecting yesterday’s job descriptions, but on answering a harder question: what does engineering become when producing code is no longer the scarce capability? That is the conversation our profession needs to have, honestly, and now.

## Sources

- [Stack Overflow 2026 Developer Survey coverage (IT Brief, Oct 2026)](https://itbrief.co.uk/story/stack-overflow-survey-shows-developers-trust-ai-with-caveats)
- [METR, “We are Changing our Developer Productivity Experiment Design” (2026)](https://conffab.com/?p=10163)
- [Stanford Digital Economy Lab, “Canaries in the Coal Mine” August 2026 update](https://digitaleconomy.stanford.edu/news/canariesaug26/)
- [Hosseini & Lichtinger, “Generative AI as Seniority-Biased Technological Change” (Harvard)](https://digitaleconomy.stanford.edu/event/seyed-m-hosseini-and-guy-lichtinger-generative-ai-as-seniority-biased-technological-change-evidence-from-u-s-resume-and-job-posting-data)
- [Indeed Hiring Lab, “The labor market is tilting toward seniority” (Jul 2026)](https://www.hiringlab.org/2026/07/23/the-labor-market-is-tilting-toward-seniority/)
- [Analysis of Indeed Hiring Lab’s July 2026 software postings data](https://www.youngju.dev/blog/2026-07-12-dev-job-market-2026.en)
- [BLS Employment Projections 2024–2034, software developers (summary)](https://wagedex.com/outlook/software-developers)

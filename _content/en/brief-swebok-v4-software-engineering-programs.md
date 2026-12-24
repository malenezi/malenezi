---
title: What Saudi Software Engineering Programs Still Leave Out
slug: brief-swebok-v4-software-engineering-programs
language: en
type: brief
theme: Institutional & Human Capability
collection: institutional-and-national-capabilities
evidence: peer-reviewed
first_published: 2026-12-23
original_venue: 
original_url: 
updated: 
counterpart_slug: brief-swebok-v4-software-engineering-programs
research: ["10.24138/jcomss-2024-0088"]
merged_from: []
summary: A review of nine Saudi software engineering programs against SWEBOK Version 4 finds strong foundations and thin coverage of operations, configuration management and software economics.
---

**Paper.** Mohammad Zarour, Mamdouh Alenezi and Mohammed Akour, “A Framework to Evaluate Software Engineering Program Using SWEBOK Version 4.” *Journal of Communications Software and Systems*, 21(1), 66–76, March 2025. [Article](https://doi.org/10.24138/jcomss-2024-0088)

**Status.** Peer-reviewed journal article.

## The question

The Guide to the Software Engineering Body of Knowledge (SWEBOK), published by the IEEE Computer Society, sets out what a software engineer is expected to know. Version 4 added three knowledge areas: software architecture, software engineering operations and software security. How well do undergraduate software engineering programs in Saudi Arabia cover the guide, and how can a program check itself on a regular basis?

## The finding

The programs teach the foundations and the front of the life cycle well. What they cover least is the knowledge needed to run, change and cost software.

The study found nine dedicated software engineering programs among the Kingdom’s 34 universities, four at public universities and five at private ones. It rated each program’s coverage of the 18 knowledge areas from 0 (no coverage) to 4 (two or more dedicated courses), where 3 means one dedicated course.

- **Foundations are strong.** Computing and mathematical foundations were rated 4 at all nine programs. Requirements and testing each have a dedicated course at eight of the nine.
- **Operations is absent.** Software engineering operations, one of the three new areas, was rated 0 at every program.
- **Configuration management is close behind.** No program has a dedicated course, and six show no coverage at all.
- **Economics, construction and maintenance are uneven.** Four programs show no coverage of software engineering economics and four none of software construction. Three show none of maintenance, while four give it a dedicated course.
- **Process is thin.** Five programs touch software process in a single course only.
- **Security and architecture are present but rarely stand alone.** Every program covers both. Two have a dedicated security course and three a dedicated architecture course.
- **Faculty expertise shows the same pattern.** At the two universities where it could be assessed, expertise in operations and in economics was rated 0 or 1. The authors suggest that the shortage of expertise may be why these areas are not taught.
- **Industry links are unmeasured.** Programs rely on capstone projects and cooperative training to connect students with industry, and the study found no evaluation of whether they succeed.

## What a decision-maker should do

- **Run the check on your own program.** The framework needs only the program’s published documents to start, and the paper recommends regular reviews as the standard changes.
- **Close the operations gap first.** It is the one area missing everywhere, and it is where software meets production.
- **Look at faculty before adding courses.** A new course in operations or economics needs someone qualified to teach it. Where that expertise is missing, bring it in from industry.
- **Reconsider the room given to foundations.** The paper suggests revising how computing and mathematics courses are delivered, including courses designed for software engineering students, to free space for the missing areas.
- **Measure capstones and cooperative training.** Their value is assumed, not shown.
- **Employers should plan for the gap.** On this evidence, graduates are likely to arrive without formal preparation in operations and configuration management.

## Why this matters for AI

This is my reading, not a finding of the study. The areas these programs cover least, operations, configuration management, maintenance and process, are the ones that keep AI-generated code under control: version control, delivery pipelines, automated checks and the discipline of changing a running system. A survey of practitioners in the Kingdom found the same gap from the other side, with lack of expertise the most cited barrier to DevOps adoption; I summarize it in [What Holds Back DevOps in Saudi Software Teams](../brief-devops-adoption-saudi-software-teams/). A program that wants graduates who can direct and verify AI tools should start with these areas.

## What the paper contributes

- A five-step evaluation framework that any program can repeat: understand the standard, define the scope, build the rating tool, conduct and validate the evaluation, and report with recommendations.
- Five aspects a full evaluation should cover over successive rounds: curriculum, teaching methods, faculty expertise, facilities, and student outcomes.
- A first application to the nine Saudi programs, covering curriculum at all nine and faculty expertise at two.

## Method and limits

- **Public documents only.** Ratings rest on university websites, program specifications and course descriptions. Incomplete descriptions may understate what a program teaches.
- **Courses counted, quality not measured.** A rating shows whether an area has a course. It says nothing about how well it is taught or what students learn.
- **Some teaching is outside the ratings.** Senior projects were excluded, and elective courses were left out of the credit-hour analysis.
- **Rater judgment.** The three authors rated the courses. On a sample of five universities their agreement was good for almost every area and only moderate for operations.
- **Faculty expertise at two universities.** Incomplete public information limited this part of the study.
- **Confirmation by the universities is not reported.** The paper describes contacting department chairs as a planned step.
- **A snapshot.** The manuscript was submitted in November 2024, and programs may have changed since. The paper cites the beta release of SWEBOK Version 4.
- **The standard itself has limits.** The authors note that SWEBOK may not fully reflect emerging technologies, so alignment with it is a floor.

## Related on this site

- [What Holds Back DevOps in Saudi Software Teams](../brief-devops-adoption-saudi-software-teams/)
- [From Code Producers to System Stewards: Rebuilding the BSSE for the Agentic AI Era](../rebuilding-the-bsse/)
- [The Future of Software Engineering in the Age of AI](../future-of-software-engineering-saudi-arabia/)

## Cite the paper

Zarour, M., Alenezi, M., & Akour, M. (2025). A Framework to Evaluate Software Engineering Program Using SWEBOK Version 4. *Journal of Communications Software and Systems*, 21(1), 66–76. https://doi.org/10.24138/jcomss-2024-0088

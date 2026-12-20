---
title: Template check: what an article page carries
slug: template-check
language: en
type: essay
theme: Technology Leadership and Strategic Innovation
collection: governing-ai-agents
evidence: practitioner-analysis
first_published: 2026-11-09
original_venue: Medium
original_url: https://medium.com/@malenezi
updated: 2026-12-20
counterpart_slug: template-check
research: [P-01]
summary: A fixture for checking the reading template. It is rendered only in preview builds and is never published.
---

This page exists to test the article template. It is stored under `_content/_samples/` and is rendered only when the build runs with `--samples`.

## What the header shows

The line above the title carries the collection, the type and the evidence label. The byline separates the first publication date and venue from the date of the last update.

## Body elements

A paragraph with a [link](https://example.org), *emphasis* and a footnote.[^1]

- An unordered list item.
- A second item, long enough to wrap onto another line at narrow widths so the spacing can be checked.

> A quotation, set with a bronze rule on the leading edge.

| Element | Checked at | Result |
|---|---|---|
| Table | 390 px | Scrolls inside its own box |
| Code | 1280 px | `inline code` uses the mono face |

### A third-level heading

Text after a third-level heading.

[^1]: Footnotes collect at the end of the body.

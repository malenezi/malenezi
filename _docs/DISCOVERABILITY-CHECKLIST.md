# Discoverability checklist (D07)

A quality check for every new page before release. It is not a traffic promise and carries no target. No page is created to target a search term. The crawler policy stays as set: search and answer-engine crawlers allowed, model-training crawlers disallowed.

## A. Checks that can be run from the repository

| # | Area | Check | How to check |
|---|---|---|---|
| 1 | Indexing readiness | Page returns its own URL as canonical; robots meta is `index, follow`; `robots.txt` does not block it | Read the page head; read `robots.txt` |
| 2 | Titles and descriptions | One `<title>`; one `<h1>`; description present, written for the page, roughly 70 to 160 characters | Read the page head |
| 3 | Canonical URL | Absolute, ends with `/`, matches the sitemap entry exactly | Compare head and `sitemap.xml` |
| 4 | Internal linking | Links to its collection, its pillar section, related research, and one case or tool; the pillar section links back; no orphan page | Read the page body and the Ideas page |
| 5 | Structured data | Article on essays and briefs, scholarly markup on research pages, Person on home and About; dates and headline match what is visible | Parse the JSON-LD |
| 6 | Author information | One name and descriptor; byline with first-published and updated dates; same-person links to ORCID, Google Scholar, LinkedIn | Read the byline and JSON-LD |
| 7 | Source attribution | Every figure linked to its primary source with year; method or caveat stated; references listed | Read the piece and its evidence cards |
| 8 | Sitemap | URL present with a current date | `sitemap.xml` |
| 9 | Feeds and search | Present in `feed.xml` (English) or `ar/feed.xml` (Arabic) and in the search index | Feed and `search/index.json` |
| 10 | `llms.txt` | Listed in the project `llms.txt`; the host-root copy refreshed in the same release | Both files |
| 11 | Bilingual | `lang` and `dir` correct; title and description written natively; `hreflang` pair only for true counterparts, pointing both ways | Page head, both editions |
| 12 | Social sharing | `og:title`, `og:description`, `og:url`, `og:image`, `og:type`, `og:locale`, Twitter card | Page head |
| 13 | Accessibility and crawlability | Skip link; images have alt text; content is in the HTML, not injected by script; no horizontal overflow at 390 px | Read the HTML; render at 390 and 1280 px |
| 14 | Freshness | Visible last-reviewed date on Observatory and indicator pages | Applies from Phase 2 |

## B. Checks that need an external service (owner's access)

| # | Service | Action | Status rule |
|---|---|---|---|
| 15 | Google Search Console | Inspect the URL; request indexing; confirm the sitemap was read | Recorded as done only with the date and the console's confirmation |
| 16 | Bing Webmaster Tools | Submit the URL; confirm the sitemap | Same |
| 17 | Rich Results Test or Schema validator | Validate the page's structured data | Same |
| 18 | LinkedIn Post Inspector | Confirm the share preview | Same; only when distribution is authorized |

## C. Result for the Phase 1 pages (run December 29, 2026, on live commit 126bd96)

Pages: the two cornerstones in English and Arabic, and both Ideas pages.

| Check | 2035 EN | 2035 AR | Operating Model EN | Operating Model AR | Ideas EN | Ideas AR |
|---|---|---|---|---|---|---|
| 1 Indexing readiness | Pass | Pass | Pass | Pass | Pass | Pass |
| 2 Title, h1, description | Pass (150) | Pass (159) | Pass (160) | Pass (155) | Pass (71) | Pass (131) |
| 3 Canonical | Pass | Pass | Pass | Pass | Pass | Pass |
| 4 Internal linking | **Gap** | **Gap** | **Gap** | **Gap** | Pass | Pass |
| 5 Structured data | Pass | Pass | Pass | Pass | Pass | Pass |
| 8 Sitemap | Pass | Pass | Pass | Pass | Pass | Pass |
| 9 Feed and search | Pass | Pass | Pass | Pass | n/a | n/a |
| 10 `llms.txt` | Pass | Pass | Pass | Pass | Pass | Pass |
| 11 Bilingual | Pass, `hreflang` pair | Pass | Pass | Pass | Pass | Pass |
| 12 Social sharing | Pass | Pass | Pass | Pass | Pass | Pass |
| 13 Accessibility | Pass | Pass | Pass | Pass | Pass | Pass |
| 15 to 18 External | **Pending** | **Pending** | **Pending** | **Pending** | **Pending** | **Pending** |

The host-root `llms.txt` was refreshed in the same release.

**The gap in check 4.** The essay pages link to their collection but not to their pillar section, although the pillar sections link to them. Closing it means adding a pillar link to the article template, which would change the generated HTML of every tagged article. That is a change to existing pages and is held for the owner's decision.

**External checks not performed.** Google Search Console inspection and indexing requests, Bing Webmaster Tools submission, structured-data validation in an external validator, and the LinkedIn share preview. None is authorized, and none has been submitted.

Checks 6 and 7 were reviewed by reading the four essays during editorial closure, not by script. This checklist sets no traffic or search target.

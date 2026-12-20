# Acceptance run, 21 December 2026 (branch `platform-v2`)

Run against the full build: 231 pages, 5 redirect stubs, 3 search-engine verification files.

| Gate | Result |
|---|---|
| Desktop 1280 px (all pages) and 1440 px (one page in six) | Pass. No horizontal overflow, no script errors, no failed requests. |
| Mobile 390 px (all pages) | Pass. No overflow. Menu opens. Language switch now sits beside the menu button on the new templates; menu button and switch are 44 px. |
| Arabic | Pass. Every Arabic page carries `lang="ar"` and `dir="rtl"`. |
| Accessibility | Pass on the checks run: one `h1` per page, no skipped heading levels, every image has a text alternative, visible keyboard focus on the sampled pages, text contrast at AA on 35 sampled pages after one fix (the contents label on the AI Strategy rail). |
| SEO | Pass. One canonical per page and self-referencing; titles and descriptions present and unique; `hreflang` pairs reciprocal; all structured data parses. |
| Links | Pass. Every internal link and anchor resolves (five home-page contact anchors were missing and were added to the contact page). |
| Feeds | Pass. English feed 9 entries, Arabic feed 8 entries, both well-formed. |
| Build | Pass. Clean build; a second build of unchanged content produces no differences. |
| Performance | Recorded, not judged: styles 70 kB, scripts 33 kB, fonts 276 kB (ten files, loaded by language); heaviest pages AI Strategy 100 kB and the publication list 93 kB of HTML. |

Not passed or not run:

- External links in migrated pieces: 40 distinct links; 25 answer, 11 refuse automated requests (Gartner, W3C, World Economic Forum, one other), 2 time out, and 2 are dead in the original essays: `conffab.com/?p=10163` (in "Software Engineering Was About Coding") and a `github.blog` PDF (in "From Code Producers to System Stewards"). The owner decides whether to replace or remove them.
- The legacy pages (About, Leadership, Impact, Publications, Speaking, Academy, Contact, Bio) keep the language switch inside the menu on phones.
- Analytics: the GoatCounter script is on the legacy pages only; the new templates load no third-party script.
- Not automated: screen-reader pass, 44 px tap targets beyond the header, real-device checks, and everything in the launch list that depends on the domain.

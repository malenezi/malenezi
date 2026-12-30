# Quality gates and launch acceptance

No merge to `master` until every line is checked and the owner has approved the first release.

## Quality gates (every page type, both languages)

| Gate | Check |
|---|---|
| Desktop | 1280 px and 1440 px: no horizontal overflow, no clipped text |
| Mobile | 390 px: single column, menu works, language switch visible, tap targets at least 44 px |
| Arabic RTL | `lang="ar"` and `dir="rtl"`; layout designed for Arabic, not mirrored by accident; mixed Arabic and English lines read correctly; Latin numerals |
| Accessibility | WCAG AA contrast (small bronze text uses #8A6436 on ivory); keyboard reaches everything; visible focus; one `h1`; headings in order; images have text alternatives |
| SEO | One canonical per page; title and description present and unique; `hreflang` only on true pairs and reciprocal; structured data validates |
| Performance | No framework scripts on reading pages; fonts limited to the approved families; page weight recorded against today's baseline |
| Link integrity | Every internal link and anchor resolves; every manifest URL exists; every external link in migrated pieces answers |
| Build | `python3 _build/build.py` runs clean; no unreplaced placeholders; rebuild of unchanged content produces no diff except dates |

## Launch acceptance (owner's conditions, 20 Dec 2026)

- [ ] Both language editions and their navigation
- [ ] All five collections
- [ ] The initial 20 pieces, as selected and reviewed by the owner
- [ ] The AI Strategy reference layout
- [ ] The research hub and publication links
- [ ] Address and canonical configuration: the site stays at `https://malenezi.github.io/malenezi/` (owner, 21 Dec 2026; no custom domain). Every canonical, feed and sitemap URL uses that address;
- [ ] Existing URLs preserved; redirect stubs work
- [ ] Feeds in both languages; newsletter sign-up works
- [ ] Contact routes
- [ ] Mobile responsiveness and accessibility
- [ ] Sitemap submitted; indexing requested; structured metadata validated
- [ ] Owner's written approval of the completed first release

## Baseline (20 Dec 2026, production commit a9e4d32)

- 15 site pages (11 English, 4 Arabic), 4 legacy stubs, 404 page.
- Sitemap: 18 URLs.
- A clean rebuild reproduces the committed pages; only dates change (`index.html`, `sitemap.xml`).
- Fonts in production: Fraunces, Inter, IBM Plex Sans Arabic, Noto Naskh Arabic. The branch uses IBM Plex Sans, IBM Plex Mono, Markazi Text and IBM Plex Sans Arabic.
- Fonts from 30 Dec 2026 (Editorial Academic typography): Source Serif 4, Inter, Noto Naskh Arabic, Noto Sans Arabic and IBM Plex Mono. Font data transferred per page, measured in the validation preview: English 101 to 130 KB, Arabic 254 to 283 KB, Speaking 194 KB.
- Contrast measured on the branch palette: #8A6436 on ivory 4.79:1; #B58A5A on ivory 2.81:1 (decorative only), on charcoal 5.75:1, on navy 3.92:1 (large text only); slate on ivory 5.70:1.
- Analytics and search baselines: to be exported from GoatCounter and Search Console by the owner before launch.

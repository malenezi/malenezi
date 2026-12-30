# Site structure and build

Technical notes for the personal website served from this repository at [malenezi.github.io/malenezi](https://malenezi.github.io/malenezi/).

## Site structure

| Page | Purpose |
|---|---|
| `index.html` | Home — executive positioning, key results, expertise, selected executive results, academic standing |
| `about.html` | Executive biography, expertise, education, certifications |
| `leadership.html` | Executive experience — scope and results per role, advisory work, teaching, supervision |
| `publications.html` | The 2026 AI-native SE research programme, plus a searchable list of all publications |
| `projects.html` | Impact — six cases, institution building, technology and AI governance, programmes, funded research |
| `speaking.html` | Conference chairing, committees, peer review, workshops, writing |
| `contact.html` | Contact details, profiles, CV downloads |
| `myblog/` | Insights — essays published on Medium and LinkedIn |
| `academy.html`, `academy_arabic.html` | Saudi Agentic AI Entrepreneurship Academy — profile of the independent initiative, English and Arabic (`_build/academy.py`) |
| `ai-strategy/` | AI Strategy executive reference — evidence, frameworks, cases and seven working tools (`_build/ai_strategy.py`, `data/ai-strategy.json`) |


## Design

Deep navy, warm white, charcoal and a restrained brass accent. Typography (Editorial Academic, 30 Dec 2026): Source Serif 4 for English headings and Inter for English text; Noto Naskh Arabic for Arabic display and section headings and Noto Sans Arabic for Arabic lead paragraphs, body, navigation and labels; IBM Plex Mono for labels and figures. Fonts are self-hosted in `assets/fonts/` under the SIL Open Font License. Arabic is never slanted; emphasis is weight 600. Long-form reading width is 42rem in English and 38rem in Arabic. `assets/site.css` uses CSS logical properties, so the Arabic pages mirror automatically; the `[dir="rtl"]` block at the end of the file only sets Arabic typography. Primary navigation has six destinations plus a "More" menu; the language switch sits in its own slot and always points to the equivalent page when one exists.

Build: `python3 _build/build.py` (no dependencies). Never edit generated `.html` files by hand.

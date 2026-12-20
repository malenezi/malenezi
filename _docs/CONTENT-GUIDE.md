# Content layer

Folders that start with an underscore are ignored by GitHub's Jekyll step, so nothing here is published as-is.

- `_content/en/<slug>.md` and `_content/ar/<slug>.md`: one file per piece. Copy `_content/TEMPLATE.md`.
- `data/manifest.json`: one record per existing essay, with original URL, new URL, canonical URL, collection, treatment and migration status. The archive page, the canonical tags and the launch link check read from it.
- Slugs are short English words in both languages. A true counterpart pair shares one slug and sets `counterpart_slug` in both files.
- `first_published` is the date of the first appearance anywhere. `updated` is set only when the site text changes.
- `original_url` credits the first venue. Merged pieces list their sources in `merged_from`.
- Evidence labels: peer-reviewed, working-paper, practitioner-analysis, opinion, case.

Build dependency: `pip install -r requirements.txt`.

## Building

- `python3 _build/publication.py` writes a preview under `_preview/` (ignored by git, never published).
- `python3 _build/publication.py --samples` also renders the template fixtures in `_content/_samples/`.
- `python3 _build/publication.py --publish` writes into the site root. Launch only.
- The build stops on an unknown collection, type or evidence label, on a counterpart that does not exist or does not point back, and on a research reference that is not in `data/publications.json`.

## Adding content

- A new piece: add one Markdown file. Nothing else changes.
- A new collection: add one entry to `data/collections.json`.
- `research` accepts a site ref (`P-01`), a DOI, or an arXiv number.
- Styles for these pages live in `assets/publication.css`; shared tokens live in `assets/site.css`.

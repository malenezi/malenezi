# CV sources

Editable sources for the three documents the website offers for download.

| Source | Output | Pages |
|---|---|---|
| `src/resume.html` | `My_Resume.pdf` (Executive Resume) | 2 |
| `src/cv.html` | `myCV.pdf` (CV) | 6 |
| `src/cv-ar.html` | `myCV-Arabic.pdf` (Arabic CV) | 2 |

`src/cv.css` is the shared stylesheet; `src/fonts/` holds IBM Plex Sans, IBM Plex Sans Arabic, IBM Plex Mono and Markazi Text.

## Build

    pip install pikepdf
    python3 tools/build.py            # all three, written to out/
    python3 tools/build.py resume     # one of: resume, cv, cv-ar

Needs Chrome, Chromium or Edge. Copy the PDFs from `out/` to the repository root under the same names; every link on the site already points to them.

## Rules these files follow

- One column, real text, standard section headings, dates beside each title: readable by applicant tracking systems.
- The Arabic PDF goes through `tools/fix_rtl_text.py`. Without it, Chrome's PDF stores ligatures and vowelled letters so that text extractors return misspelled Arabic words. Check with `pdftotext out/myCV-Arabic.pdf -`.
- Figures (publications, citations, h-index, i10) follow the site's reconciled research record. Update the three files together.
- No internal figures for SDAIA or Tahakom: these are public downloads.
- After editing, confirm the page counts above and that no entry is cut at a page break.

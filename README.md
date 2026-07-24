# pdf-builder

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)

A [Claude Code](https://claude.com/claude-code) skill that turns an HTML
page design into a real, vector PDF — embedded selectable text, vector
shapes/gradients/tables and images at pixel-accurate positions, not a
screenshot pasted into a page.

|                                     |                                     |
|-------------------------------------|-------------------------------------|
| ![Cover page](docs/demo-cover-page.png) | ![KPI page](docs/demo-kpi-page.png) |

Both pages above are the *actual PDF output* (rendered back to PNG for this
README) from `templates/page-template.html`, included in this repo — every
gradient, card and text run is real vector/embedded-text content, not a
rasterized image, once opened in any PDF viewer.

Part of a small family of Claude Code skills for turning designs into real,
editable office files instead of screenshots-in-disguise:
[pptx-builder-skill](https://github.com/Julien339/pptx-builder-skill)
(PowerPoint), [docx-builder-skill](https://github.com/Julien339/docx-builder-skill)
(Word), and [template-filler-skill](https://github.com/Julien339/template-filler-skill)
(fills an *existing* pptx/docx template instead of building a new one).

## Why this one

This skill targets absolute-position, print-perfect layouts — flyers,
one-pagers, brochures, pitch-style reports — the same authoring model
`pptx-builder` uses for slides, applied to a fixed page size instead:

- **A style gallery, not a blank page.** `templates/style-gallery.html`
  (screenshot below) offers 12 named palette + shape-language presets an
  agent can show *before* designing, so a document starts from a
  deliberate visual identity instead of improvised colors page by page.
- **True vector gradients.** A 2-stop `linear-gradient` becomes a real PDF
  axial gradient via `reportlab`, not a banded raster approximation.
- **Fonts embedded at generation time** from real `.ttf` files found on the
  machine running the pipeline — the output looks the same everywhere it's
  opened, unlike formats that substitute fonts at open time.
- **Verification is mandatory, not optional.** `verify_pdf.py` catches
  structural corruption (broken xref, dangling references); `render_
  preview.py` forces an actual look at every page before the pipeline is
  allowed to call a document done.

![Style gallery](docs/style-gallery-preview.png)

## How it works

Two stages:

1. **Design in HTML.** Each page is a `816x1056` (US Letter) or `794x1123`
   (A4) `<section class="page">`. Elements that should become real PDF
   objects carry a `data-pdf="rect|text|image|icon|table|background"`
   attribute; the design is iterated on and approved as a live preview
   before anything is converted.
2. **Compile to native `.pdf`.**
   - `scripts/extract_pdf.py` opens the HTML in headless Chromium
     (Playwright), measures every `[data-pdf]` element's exact
     position/size/computed style, and rasterizes icon elements to
     transparent PNGs.
   - `scripts/build_pdf.py` reads that JSON and draws a real vector PDF
     with `reportlab`: rectangles/rounded-rects with fill/border/true axial
     gradient/shadow, embedded selectable text with per-run formatting,
     native tables, and images.
   - `scripts/verify_pdf.py` checks the output file for structural
     corruption (open check, encryption, page count, xref sanity).
   - `scripts/render_preview.py` rasterizes every page directly to PNG with
     PyMuPDF so the result can actually be looked at, not just assumed
     correct because the scripts didn't error.

See `SKILL.md` for the full workflow this skill makes an agent follow,
`reference/conventions.md` for the exact HTML→PDF contract (including the
font-embedding requirements), and `reference/style-presets.md` +
`templates/style-gallery.html` for a set of 12 ready-made palette/shape
presets an agent can offer before designing. `reference/icons.md` ships a
line-icon library for KPI cards, bullet lists and contact rows.

## Requirements

- Python 3.9+

```bash
pip install -r requirements.txt
playwright install chromium
```

## Using it as a Claude Code skill

Drop this folder into a skills directory so Claude Code (or any agent
runtime that supports the same skill format) can discover and use it:

```bash
# project-level (this repo/project only)
cp -r pdf-builder /path/to/your/project/.claude/skills/pdf-builder

# or user-level (every project)
cp -r pdf-builder ~/.claude/skills/pdf-builder
```

Then ask the agent to build a flyer/one-pager/report (e.g. "make me a PDF
flyer about ..."). It will design the pages as HTML, show you a preview,
and only run the conversion pipeline once you approve the design.

## Using the scripts directly

The pipeline is plain Python and works outside of any agent, too:

```bash
python scripts/extract_pdf.py pages.html work/pages.json work/images
python scripts/build_pdf.py work/pages.json output.pdf
python scripts/verify_pdf.py output.pdf
python scripts/render_preview.py output.pdf work/preview
```

`templates/page-template.html` is a working example (cover page, KPI-card
page, table page) to start from.

## Known limits

- Borders are read from `border-top` only — use uniform 4-side borders.
- Gradients: 2-stop `linear-gradient` only (angle + first/last color).
- `box-shadow` is presence-only — any value maps to one fixed soft shadow.
- Fonts are embedded from real `.ttf` files found on the machine *running
  the pipeline* — a name with no matching file silently falls back to
  Helvetica; check stderr for warnings.
- Stacking order follows DOM order, not `z-index`.
- `data-pdf="icon"` elements are rasterized (a picture, not vector art) —
  use only for actual icons/logos/SVG art.
- This pipeline is for absolute-position, fixed-page-size layouts. For a
  long flowing document, use `docx-builder` and export to PDF from Word
  instead.

## License

MIT — see [LICENSE](LICENSE).

---
name: pdf-builder
description: Use this skill to create professional, pixel-accurate PDF documents (flyers, one-pagers, reports, brochures). Design each page as HTML/CSS (preview it as an Artifact to iterate visually with the user), then run the included Playwright + reportlab pipeline to convert the HTML into a real vector PDF — embedded selectable text, vector shapes/tables, and images at pixel-accurate positions — not a screenshot dump. Trigger on "make a PDF", "build a flyer", "create a one-pager", "PDF report", "brochure design".
---

# PDF Builder

Two-stage workflow: **design in HTML** (fast to iterate, easy to preview),
then **compile to a native PDF** (real embedded vector text and shapes, not
an image).

This skill targets **absolute-position, print-perfect layouts** — flyers,
one-pagers, brochures, pitch-style reports — where every element sits at an
exact pixel position on a fixed page size, the same way `pptx-builder`
treats a slide. If what's actually wanted is a long, flowing multi-page
document (a contract, a letter, a manual) where content should reflow
naturally, use the `docx-builder` skill instead and export to PDF from
there — that's a different authoring model (flowing paragraphs, not an
absolute canvas), not just a different file extension.

## Stage 0 — Pick a style (palette + shape language)

Before writing any page HTML, settle on a visual identity so every page in
the document stays consistent instead of improvising colors/corners per page.

1. Publish `templates/style-gallery.html` as an **Artifact**. It shows 12
   named presets (A–L), each pairing a color palette with a distinct shape
   language — sharp squares, softly rounded cards, pill badges, small circle
   accents tucked in the corners, decorative blobs, etc. Ask the user to
   pick a letter, or to describe a tweak to one (e.g. "D but with teal
   instead of gold").
2. **If the user already has a brand or template to match** — an existing
   PDF, a brand guideline, a logo, or just a list of hex colors — skip the
   gallery and use that instead. Get the exact colors, fonts, and
   corner-radius convention from what they give you.
3. Whichever path was used, write down the resolved palette (hex values)
   and shape convention (corner radius, accent motif) before starting
   Stage 1 — `reference/style-presets.md` has the exact values for each
   lettered preset. Reuse those exact values in the shared `:root { --... }`
   CSS block across every page (see the tip in `reference/conventions.md`).

If the user explicitly says they don't care and to just use sensible
defaults, skip straight to Stage 1 with preset A (Corporate Blue).

## Stage 1 — Design the document in HTML

Write one HTML file containing every page as:

```html
<section class="page" style="width:816px;height:1056px;position:relative;overflow:hidden;">
  ...
</section>
```

`816×1056px` = US Letter at 96dpi; use `794×1123px` for A4. Stack multiple
`.page` sections in the same file (with a visual gap between them, e.g.
`margin-bottom:40px`) so the whole document can be eyeballed at once.

**Every element that should become a distinct PDF object must carry a
`data-pdf="..."` attribute.** Elements without it are pure layout scaffolding
(flexbox/grid wrappers) and are ignored by the extractor — only tag the things
that should actually exist as real objects in the PDF.

Read `reference/conventions.md` before writing HTML — it documents the exact
`data-pdf` types, which CSS properties are honored, and common pitfalls
(especially the font-embedding note — it's the opposite constraint from
pptx). Copy `templates/page-template.html` as a starting point; it
demonstrates a cover page, a KPI-card page, and a table page.

**Use small icons by default** on KPI/stat blocks, category cards, bullet
lists, and contact/detail rows — a bare number or a bare "Téléphone" label
reads as an unfinished draft next to the same content with a glyph beside
it. `reference/icons.md` has a large, ready-made, visually consistent icon
library to copy from.

If the user supplied a logo, check whether it has a transparent background
and whether its ink colors have enough contrast against the page's
background before placing it directly (sample a few pixel colors — don't
assume). When contrast is insufficient, place the logo on a small light
"plate" (a rounded-rect card in a light neutral) rather than recoloring it.

Publish the HTML as an **Artifact** and iterate with the user until the
design is approved — do not run the conversion pipeline on unapproved
designs.

## Stage 2 — Compile to native .pdf

Once the HTML is approved, from this skill's directory run:

```bash
python scripts/extract_pdf.py <pages.html> <work>/pages.json <work>/images
python scripts/build_pdf.py <work>/pages.json <output>.pdf
```

- `extract_pdf.py` opens the HTML in headless Chromium, measures every
  `[data-pdf]` element's exact position/size/computed style, and rasterizes
  `data-pdf="icon"` elements to transparent PNGs. Output: `pages.json` +
  an `images/` folder.
- `build_pdf.py` reads that JSON and draws a real vector PDF with
  `reportlab`: rectangles/rounded-rects with fill/border/true axial
  gradient/shadow, embedded selectable text (per-run bold/italic/underline/
  color/font, word-wrapped and top-anchored exactly like the HTML box),
  native tables, and images — all positioned in points converted from the
  measured pixels.

Both scripts print warnings (not silent failures) for anything they had to
skip — read stderr after each run and fix the HTML rather than ignoring
warnings.

## Stage 3 — Verify (never skip this)

A PDF can look fine to every script in the pipeline and still be broken in
ways nothing above will warn you about:

1. **Structural corruption** — a broken xref table, zero pages, or a
   dangling object reference that opens "successfully" in a lenient reader
   but fails elsewhere.
2. **Shifted/misplaced or clipped content** — the file opens perfectly and
   looks structurally valid, but text overflows its box, an element sits at
   the wrong position, or a gradient/rotation came out wrong. This is the
   same class of bug that once shipped silently in the sibling pptx
   pipeline (a viewport-scroll bug in the extractor) — assume it can happen
   here too, and check for it every time rather than trusting "no warnings
   printed".

Run both checks after every `build_pdf.py`, before telling the user the
document is ready:

```bash
python scripts/verify_pdf.py <output>.pdf
python scripts/render_preview.py <output>.pdf <work>/preview
```

`verify_pdf.py` catches case 1 (open check, encryption, page count, xref
sanity, per-page content readability) and exits non-zero with a specific
list if anything is wrong.

`render_preview.py` catches case 2 — it rasterizes every page directly to
PNG with PyMuPDF (no LibreOffice hop needed, since the output already *is*
a PDF). **Actually open each PNG with the Read tool and look at it** —
comparing against the approved HTML design — before reporting success.

Do not report a document as done on the strength of "the scripts ran
without warnings" alone. Only `verify_pdf.py` passing *and* an actual look
at every rendered page count as done.

## Known limits (design around these, don't fight them)

- Borders are read from `border-top` only — use uniform 4-side borders.
- Gradients: 2-stop `linear-gradient` only (angle + first/last color) —
  rendered as a true PDF axial gradient, so this one is actually *better*
  fidelity than the pptx pipeline's banded approximation.
- Shadows: any non-`none` `box-shadow` becomes one fixed soft drop shadow —
  CSS shadow tuning (blur/spread/offset) is not preserved.
- Fonts are embedded from real `.ttf` files found on the machine *running
  the pipeline* (see `reference/conventions.md`) — a name with no matching
  file silently falls back to Helvetica; check stderr for `WARNING`s.
- Stacking order follows DOM order, not `z-index` — write background
  elements first, foreground elements last in the HTML.
- `data-pdf="icon"` elements are rasterized (screenshot), so they're
  images, not vector shapes — use this only for actual icons/logos/SVG art,
  never as a shortcut for text or simple rectangles.
- This pipeline is for absolute-position, fixed-page-size layouts. For a
  long flowing document, use `docx-builder` and export to PDF from Word
  instead.

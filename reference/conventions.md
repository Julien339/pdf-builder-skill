# HTML → PDF conventions

## Page container

```html
<section class="page" style="width:816px;height:1056px;position:relative;overflow:hidden;">
```

- `816×1056px` = US Letter at 96dpi. Use `794×1123px` for A4. Any width/height
  works (a flyer could be a square, e.g. `1080×1080px`) — the page size is
  read from the first `.page`'s measured box, so every `.page` in the same
  document must share the same size (start a separate document if you need
  to mix sizes).
- `position:relative` on the page + `position:absolute` on its direct
  children is the easiest way to get pixel-accurate placement that survives
  the HTML → PDF coordinate transfer unchanged. Flex/grid layouts also work
  fine for calculating positions in the browser — the extractor just reads
  the final computed box, it doesn't care how you got there.
- Multiple `.page` sections in one HTML file become multiple PDF pages, in
  document order.

## `data-pdf` element types

| value | source element | becomes |
|---|---|---|
| `background` | a full-bleed div, first child of `.page` | a filled rectangle (or gradient) covering the page; if it also contains a text child it can carry text too, but prefer a separate `text` element |
| `rect` | any div | a vector rectangle, or rounded rectangle if `border-radius` > 2px |
| `text` | any div/p/h1.../span container | real, selectable vector text. Direct text nodes inherit the container's own font styles. Direct child `<span>`/`<b>`/`<strong>`/`<i>`/`<em>`/`<u>`/`<mark>` become separately-styled runs (e.g. one bold colored word inside a sentence). Use `<br>` for paragraph/line breaks, not `<p>` |
| `image` | `<img src="...">` | an embedded image, using `src` directly (local relative path or absolute path — resolved relative to the JSON's folder, so prefer absolute paths or copy assets next to the HTML) |
| `icon` | any element (inline `<svg>`, icon-font `<i>`, emoji `<div>`) | rasterized via a transparent-background element screenshot, then embedded as an image — use this for glyphs/logos/small art, not big content blocks |
| `line` | a thin div (e.g. `height:2px` or `width:2px`) | a straight vector line, colored from `background-color` |
| `table` | a real `<table><tr><td>...` | a native PDF table (via Platypus) — columns count from the widest row; use `<th>` for header cell styling |

Elements without `data-pdf` are invisible to the extractor — nest freely for
layout (flex rows, grid, wrapper divs) without polluting the output.

## CSS properties that are read

- `background-color` / `background-image: linear-gradient(...)` (2-stop only,
  rendered as a true PDF axial gradient, not a banded approximation)
- `color`, `font-family` (first in the stack), `font-size`, `font-weight`
  (>=600 or `bold` → bold), `font-style: italic`, `text-decoration: underline`
- `text-align` (`left`/`right`/`center`/`justify`)
- `line-height` (unitless multiplier or `px`) — controls paragraph leading
- `border-top-width/color/style` (used as a stand-in for a uniform border —
  set all four sides to the same value)
- `border-radius` (single value; corner-specific radii are not supported)
- `box-shadow` (presence only — any value triggers one fixed soft drop shadow)
- `opacity` (element-level; applied to solid fills as alpha)
- `transform: rotate(Ndeg)` (and rotation components of `matrix(...)`) →
  element rotation around its own center. Scaling/skew in `transform` is
  ignored.

## Not supported (avoid relying on these)

- CSS Grid/Flexbox visuals themselves (only the resulting box positions
  matter — this is fine, just don't expect gaps/wrapping logic to transfer,
  only the final pixel boxes do)
- `z-index` — control stacking purely through DOM order (earlier = further
  back, since each element is drawn onto the PDF canvas in that order)
- Multiple backgrounds, radial/conic gradients, blend modes, filters, clip-path
- Web fonts via `@font-face` — text is embedded from real TTF files found on
  *this* (generating) machine, see `Fonts` below; a name with no matching
  file falls back to Helvetica, it does not download/render the web font

## Fonts — the opposite constraint from pptx

Unlike `.pptx` (where the font must be installed on the machine that later
*opens* the file), a PDF **embeds the actual glyph outlines at generation
time** — so once built, it renders identically on every machine, forever,
regardless of what's installed there. The catch is the reverse: the font
must be present as a `.ttf` on *this* machine, right now, or the pipeline
silently substitutes Helvetica for that run.

`build_pdf.py` resolves `font-family` against common Windows font files
(Arial, Calibri, Georgia, Segoe UI, Times New Roman, Courier New, Verdana,
Tahoma, Trebuchet MS) in `C:\Windows\Fonts`. Stick to these names unless you
confirm the exact `.ttf` exists on the machine running the pipeline. A
`WARNING` is printed for any font that fails to register — check stderr.

## Practical tips for a professional result

- Design on an 8px (or 4px) spacing grid; keep margins/padding consistent
  page to page.
- Limit the palette to 2–3 brand colors + 1 accent + neutrals; reuse the
  same hex values across every page (copy them from one shared
  `:root { --... }` CSS block at the top of the file).
- Text boxes are top-anchored and wrap to the box width, same as the
  browser preview — give text elements a realistic height so long copy
  doesn't get clipped; `verify_pdf.py` won't catch clipped/overflowing text,
  only `render_preview.py` (by eye) will.
- Test one page/layout at a time in the pipeline before generating the
  whole document — check the resulting PDF by eye (or a rendered PNG)
  before scaling up.
- Icons by default, not as an afterthought: see `reference/icons.md` for a
  ready-made consistent set to drop into KPI blocks, cards, bullets and
  contact rows.

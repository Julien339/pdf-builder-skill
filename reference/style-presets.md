# Style presets (palette + shape language)

Exact values behind each lettered preset shown in
`templates/style-gallery.html`. Once the user picks a letter (or asks for a
variant of one), copy these values into a shared `:root { --... }` block at
the top of the document HTML and reuse them on every page — do not reinterpret
the colors/radius from the gallery screenshot, use the hex/px values below.

## A — Corporate Blue (rounded, classic)

- `--primary: #1e3a8a` `--secondary: #3b82f6` `--accent: #facc15`
- `--bg: #f8fafc` `--surface: #ffffff` `--text: #0f172a` `--muted: #64748b`
- Corner radius: `12px` on cards, `0` on full-bleed backgrounds.
- Motif: a 4px accent bar under section titles; cards get
  `box-shadow: 0 2px 8px rgba(0,0,0,0.08)` and a 1px `#e2e8f0` top border.
- Vibe: annual reports, finance, institutional documents.

## B — Minimal Mono (sharp, high-contrast)

- `--primary: #111111` `--secondary: #4b5563` `--accent: #ef4444`
- `--bg: #ffffff` `--surface: #f5f5f5` `--text: #111111` `--muted: #6b7280`
- Corner radius: `0` everywhere (no `border-radius` on any `rect`).
- Motif: hairline `1px solid #111111` dividers instead of shadows; no
  `box-shadow` at all; accent color used sparingly (one word, one line).
- Vibe: editorial, consulting, technical/legal documents.

## C — Vibrant Gradient (pill-rounded)

- `--primary: #7c3aed` `--secondary: #ec4899` `--accent: #fbbf24`
- `--bg: linear-gradient(120deg,#7c3aed,#ec4899)` `--surface: rgba(255,255,255,0.12)`
  `--text: #ffffff` `--muted: #ede9fe`
- Corner radius: `999px` on small badges/labels, `24px` on content cards.
- Motif: gradient full-bleed background on title/section pages; translucent
  "glass" cards (`--surface` at low opacity) on content pages.
- Vibe: product launches, marketing, startup pitches.

## D — Dark Elegant (corner dots)

- `--primary: #0f172a` `--secondary: #1e293b` `--accent: #d4af37`
- `--bg: #0f172a` `--surface: #1e293b` `--text: #f1f5f9` `--muted: #94a3b8`
- Corner radius: `8px` on cards.
- Motif: a small solid circle (`border-radius:50%`, 10–14px, `--accent`
  colored, ~40–60% opacity) tucked in two opposite corners of each card
  (e.g. top-right and bottom-left) as a decorative accent — these are plain
  `rect` elements sized/positioned like a dot, not real corner clipping.
- Vibe: luxury, board documents, keynote/awards.

## E — Soft Pastel (very rounded, friendly)

- `--primary: #f472b6` `--secondary: #a78bfa` `--accent: #34d399`
- `--bg: #fdf4ff` `--surface: #ffffff` `--text: #4c1d95` `--muted: #7c6f9c`
- Corner radius: `28px` on cards, `999px` on icon badges.
- Motif: soft `box-shadow: 0 8px 24px rgba(124,58,237,0.12)`; icon badges are
  circles (`50%` radius, ~56px) filled with a pastel tint.
- Vibe: education, wellness, internal/team documents, non-profits.

## F — Bold Tech (sharp, neon accent)

- `--primary: #0ea5e9` `--secondary: #111827` `--accent: #22d3ee`
- `--bg: #0b1120` `--surface: #111827` `--text: #f9fafb` `--muted: #9ca3af`
- Corner radius: `0` everywhere.
- Motif: a 2px `--accent` colored top border/line on every card and section
  title (use `border-top` per the border convention); dark full-bleed
  background on every page, not just the title page.
- Vibe: SaaS, engineering/product reviews, developer-facing documents.

## G — Consulting Grid (sharp, data-dense)

- `--primary: #0b2545` `--secondary: #5b6b82` `--accent: #c0392b`
- `--bg: #ffffff` `--surface: #f4f6f8` `--text: #0b2545` `--muted: #5b6b82`
- Corner radius: `0` everywhere.
- Motif: a thin `1px solid #0b2545` hairline rule under every section title
  instead of a thick accent bar; key numbers/callouts set in bold `--accent`
  red; content laid out in an explicit grid of thin-bordered cells rather
  than shadowed cards — no `box-shadow` anywhere.
- Vibe: strategy/consulting documents, steering-committee reports, data-dense
  business reviews.

## H — Coral Studio (playful, blob-rounded)

- `--primary: #0f3d3e` `--secondary: #ff7a59` `--accent: #ffd166`
- `--bg: #fff6f0` `--surface: #ffffff` `--text: #0f3d3e` `--muted: #7a8f8f`
- Corner radius: `20px` on cards.
- Motif: large soft-edged decorative circles (`border-radius:50%`, 200–400px,
  `--secondary` or `--accent`, 8–15% opacity) bleeding off-page behind
  content, echoing a Canva-style "blob" background; icon badges are filled
  circles (`50%`, ~48px) in `--secondary` at full opacity with a white icon.
- Vibe: creative/social agencies, marketing documents, consumer brand pitches.

## I — Emerald Finance (understated, bordered)

- `--primary: #064e3b` `--secondary: #059669` `--accent: #c9a227`
- `--bg: #ffffff` `--surface: #f0fdf4` `--text: #064e3b` `--muted: #4b5f58`
- Corner radius: `10px` on cards.
- Motif: a thin `--accent` gold rule under titles (2px, short — 48–60px
  wide); cards use a `1px solid` `--secondary`-tinted border rather than a
  shadow; restrained, one accent color used only for the rule and small
  labels.
- Vibe: banking, insurance, audit/governance, investor reports.

## J — Monochrome Keynote (huge type, minimal)

- `--primary: #000000` `--secondary: #1a1a1a` `--accent: #0071e3`
- `--bg: #000000` `--surface: #111111` `--text: #ffffff` `--muted: #8e8e93`
- Corner radius: `0` everywhere.
- Motif: very few elements per page, oversized type (headline sizes well
  above the other presets, 72px+), enormous negative space; `--accent` blue
  appears on at most one word or one small mark per page — never as a
  background fill.
- Vibe: product launches, keynote openers, single-message pages.

## K — Sky SaaS (soft, product-clean)

- `--primary: #2563eb` `--secondary: #4f46e5` `--accent: #06b6d4`
- `--bg: #f8fafc` `--surface: #ffffff` `--text: #0f172a` `--muted: #64748b`
- Corner radius: `16px` on cards, `999px` on feature/tag pills.
- Motif: soft `box-shadow: 0 4px 16px rgba(37,99,235,0.10)` on cards; small
  pill-shaped tags (`999px` radius) for feature labels/status chips.
- Vibe: B2B SaaS demos, product overviews, investor/tech documents.

## L — Terracotta Editorial (warm, generous whitespace)

- `--primary: #7c4a3a` `--secondary: #5b6d4f` `--accent: #e8b04b`
- `--bg: #f7f1e8` `--surface: #ffffff` `--text: #3a2e28` `--muted: #8a7a6d`
- Corner radius: `14px` on cards.
- Motif: a short 2px `--accent` ochre rule under titles; wide margins and
  fewer, larger elements per page rather than dense card grids; pair with
  Georgia (or another installed serif) for headlines if the user confirms
  the target machine has it, otherwise stay on the standard sans stack.
- Vibe: hospitality, lifestyle brands, non-profits, warm editorial reports.

## Adapting to a user-supplied template instead

If the user provides an existing PDF, brand guideline, or explicit hex
colors, do not force-fit one of the presets above. Instead resolve the same
four things — primary/secondary/accent/neutral hex values, corner radius,
and any recurring accent motif — from what they gave you, and write them
down here in the same `--name: value` shape before starting Stage 1, so the
rest of the document can stay consistent to it.

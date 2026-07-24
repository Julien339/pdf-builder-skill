# Icon library

A document with zero icons reads as an unfinished draft — a bare number, a bare
bullet, a bare "Téléphone" label all look noticeably less professional than
the same content with a small glyph next to it. **Use icons by default** on
KPI/stat blocks, category cards, bullet lists, and contact/detail rows,
unless the user asks for a bare-minimalist look (e.g. preset B/Minimal Mono
can go icon-light — hairline rules do the same job there).

All icons below share one visual language on purpose — same viewBox, same
stroke width, same rounded caps — so a document never mixes icon styles (mixing
outline styles from different icon sets is one of the fastest ways a document
looks assembled rather than designed). Copy a snippet as-is; only change the
`color` on the wrapping element to match the active palette's accent (or
text) color.

## How to use one

Wrap the `<svg>` in the element that carries `data-pdf="icon"`, sized to
about 28–40px for card/list icons (bigger, e.g. 56px, for a standalone
feature icon). Set `color` on that wrapper — every icon below uses
`stroke="currentColor"` so it inherits it:

```html
<div class="abs" data-pdf="icon" style="left:120px;top:220px;width:32px;height:32px;color:var(--accent);">
  <svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
    <!-- path from below -->
  </svg>
</div>
```

Remember `icon` elements are rasterized (a picture, not an editable shape) —
fine for these small glyphs, never use `icon` as a shortcut for a text box or
a plain rectangle.

## Set

Organized by theme so a long list stays scannable — pick by what the content
*means*, not by hunting through an alphabetical dump.

### People & organization

**team** — people, headcount, "who we are"
```svg
<circle cx="8" cy="8" r="3"/><path d="M3 20c0-3 2.2-5.4 5-5.4s5 2.4 5 5.4"/><circle cx="17" cy="9" r="2.2"/><path d="M15 14.2c2.3.5 4 2.6 4 5.2"/>
```

**person** — a single individual, a testimonial, "your contact"
```svg
<circle cx="12" cy="8" r="3.6"/><path d="M4.5 20c0-4.1 3.4-7 7.5-7s7.5 2.9 7.5 7"/>
```

**building** — company, HQ, office, "where we are"
```svg
<rect x="5" y="3" width="14" height="18" rx="1"/><rect x="8" y="6.5" width="2.4" height="2.4"/><rect x="13.6" y="6.5" width="2.4" height="2.4"/><rect x="8" y="11.5" width="2.4" height="2.4"/><rect x="13.6" y="11.5" width="2.4" height="2.4"/><line x1="9.5" y1="21" x2="9.5" y2="17.5"/><line x1="14.5" y1="21" x2="14.5" y2="17.5"/>
```

**partnership** — deal, collaboration, synergy (overlapping circles read
reliably at small sizes; a literal handshake glyph doesn't survive
rasterization at icon scale)
```svg
<circle cx="9" cy="12" r="6.5"/><circle cx="15" cy="12" r="6.5"/>
```

**graduation-cap** — training, education, certification
```svg
<path d="M12 4L2 9l10 5 10-5-10-5z"/><path d="M6 11.5V17c0 1.4 2.7 2.5 6 2.5s6-1.1 6-2.5v-5.5"/>
```

### Growth & activity

**target** — focus, reactivity, goals
```svg
<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.6" fill="currentColor" stroke="none"/>
```

**chart-bar** — metrics, KPIs, performance
```svg
<line x1="4" y1="21" x2="20" y2="21"/><rect x="6" y="13" width="3.2" height="8"/><rect x="11.5" y="9" width="3.2" height="12"/><rect x="17" y="5" width="3.2" height="16"/>
```

**trending-up** — growth, increase, momentum
```svg
<polyline points="3,17 9,11 13,15 21,6"/><polyline points="15,6 21,6 21,12"/>
```

**chart-pie** — breakdown, market share, allocation
```svg
<path d="M12 12V3a9 9 0 1 1-9 9h9z"/>
```

**briefcase** — business, professional services, employment
```svg
<rect x="3" y="8" width="18" height="12" rx="1.5"/><path d="M8 8V6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><line x1="3" y1="13" x2="21" y2="13"/>
```

**rocket** — launch, growth stage, ambition
```svg
<path d="M12 2c3 2 5 6 5 10 0 2-1 4-2 5l-3 3-3-3c-1-1-2-3-2-5 0-4 2-8 5-10z"/><circle cx="12" cy="10" r="1.6"/><path d="M9 17l-3 4M15 17l3 4"/>
```

**award** — recognition, certification, ranking
```svg
<circle cx="12" cy="8" r="5"/><path d="M9 12.5L7 21l5-2.5L17 21l-2-8.5"/>
```

**flag** — milestone, objective reached
```svg
<path d="M5 21V4"/><path d="M5 4h11l-2.5 4L16 12H5"/>
```

**cart** — reseller, sales, e-commerce
```svg
<circle cx="9" cy="20" r="1.4" fill="currentColor" stroke="none"/><circle cx="18" cy="20" r="1.4" fill="currentColor" stroke="none"/><path d="M3 4h2.4l2.1 11.2a2 2 0 0 0 2 1.6h8.6a2 2 0 0 0 2-1.6L21.5 8H6.2"/>
```

### Communication & contact

**headset** — support, contact center, customer service
```svg
<path d="M4 13v-1a8 8 0 0 1 16 0v1"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M20 19v1a3 3 0 0 1-3 3h-3"/>
```

**phone** — phone number
```svg
<path d="M6.5 3.5c1 0 2 .2 2.4 1.1l1 2.3c.3.7.1 1.5-.4 2l-1.2 1.1c1 2.2 2.9 4.1 5.1 5.1l1.1-1.2c.5-.5 1.3-.7 2-.4l2.3 1c.9.4 1.1 1.4 1.1 2.4v1.6c0 1.1-1 2-2.1 1.9C10.9 20 4 13.1 3.6 5.6 3.5 4.5 4.4 3.5 5.5 3.5z"/>
```

**mail** — email address
```svg
<rect x="3" y="5.5" width="18" height="13" rx="1.6"/><polyline points="3.5,6.5 12,13 20.5,6.5"/>
```

**pin** — address/location
```svg
<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.3" r="2.4"/>
```

**chat** — messaging, conversation, feedback
```svg
<path d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H9l-5 4V6a1 1 0 0 1 1-1z"/>
```

**video** — video call, webinar, demo
```svg
<rect x="3" y="6" width="12" height="12" rx="1.5"/><path d="M15 10l6-3v10l-6-3z"/>
```

**link** — website, integration, connection
```svg
<path d="M9 15l6-6"/><path d="M8 13l-2 2a3.5 3.5 0 0 0 5 5l2-2"/><path d="M16 11l2-2a3.5 3.5 0 0 0-5-5l-2 2"/>
```

**send** — call to action, "get in touch", submit
```svg
<path d="M21 3L11 13"/><path d="M21 3l-7 18-4-8-8-4 19-6z"/>
```

### Technology & data

**server** — infrastructure, infogérance, IT ops
```svg
<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><circle cx="7.5" cy="7" r="0.9" fill="currentColor" stroke="none"/><circle cx="7.5" cy="17" r="0.9" fill="currentColor" stroke="none"/>
```

**code** — software, editor/publisher, development
```svg
<polyline points="9,7 4,12 9,17"/><polyline points="15,7 20,12 15,17"/>
```

**database** — data, storage, backend
```svg
<ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v13c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-13"/><path d="M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/>
```

**cloud** — cloud hosting, SaaS, online services
```svg
<path d="M7 18h10a4 4 0 0 0 .4-8 5.5 5.5 0 0 0-10.6 1.6A3.5 3.5 0 0 0 7 18z"/>
```

**lock** — security, confidentiality
```svg
<rect x="5" y="11" width="14" height="9" rx="1.5"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>
```

**key** — access, license, credentials
```svg
<circle cx="8" cy="15" r="3.5"/><path d="M10.5 12.5L20 3"/><path d="M16 7l2.5 2.5"/><path d="M13.2 9.8l2 2"/>
```

**globe** — international, website, worldwide reach
```svg
<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><line x1="3" y1="12" x2="21" y2="12"/>
```

**wifi** — connectivity, network
```svg
<path d="M4 9a13 13 0 0 1 16 0"/><path d="M7.5 12.5a8.5 8.5 0 0 1 9 0"/><path d="M11 16a3.5 3.5 0 0 1 2 0"/><circle cx="12" cy="19" r="0.9" fill="currentColor" stroke="none"/>
```

**smartphone** — mobile app, mobile-first
```svg
<rect x="7" y="2" width="10" height="20" rx="2"/><line x1="11" y1="18.5" x2="13" y2="18.5"/>
```

**laptop** — workstation, remote work, product screen
```svg
<rect x="4" y="4" width="16" height="11" rx="1.2"/><path d="M2 19h20"/>
```

### Documents & workflow

**document** — report, contract, file
```svg
<path d="M7 2.5h7l4 4V21a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V3.5a1 1 0 0 1 1-1z"/><path d="M14 2.5V7h4"/>
```

**folder** — project, category, archive
```svg
<path d="M3 6.5a1 1 0 0 1 1-1h5l2 2.5h9a1 1 0 0 1 1 1V18a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6.5z"/>
```

**clipboard** — checklist, audit, requirements
```svg
<rect x="5" y="4" width="14" height="17" rx="1.5"/><rect x="9" y="2.3" width="6" height="3.2" rx="1"/><line x1="8" y1="11" x2="16" y2="11"/><line x1="8" y1="15" x2="16" y2="15"/>
```

**calendar** — schedule, timeline, dates
```svg
<rect x="3" y="5" width="18" height="16" rx="1.5"/><line x1="3" y1="9.5" x2="21" y2="9.5"/><line x1="8" y1="3" x2="8" y2="7"/><line x1="16" y1="3" x2="16" y2="7"/>
```

**clock** — time, duration, response time
```svg
<circle cx="12" cy="12" r="9"/><polyline points="12,7 12,12 15.5,14"/>
```

**search** — research, discovery, audit
```svg
<circle cx="10.5" cy="10.5" r="6.5"/><line x1="15.3" y1="15.3" x2="20.5" y2="20.5"/>
```

**settings** — configuration, process, admin
```svg
<circle cx="12" cy="12" r="3.2"/><path d="M12 3v2.4M12 18.6V21M21 12h-2.4M5.4 12H3M18.4 5.6l-1.7 1.7M7.3 16.7l-1.7 1.7M18.4 18.4l-1.7-1.7M7.3 7.3L5.6 5.6"/>
```

### Trust & values

**check-circle** — done/validated bullet points, benefits lists
```svg
<circle cx="12" cy="12" r="9"/><polyline points="8,12.5 11,15.5 16,9"/>
```

**shield** — trust, security, guarantee, "double expertise"
```svg
<path d="M12 3l7 3v6c0 5-3 8.2-7 9-4-.8-7-4-7-9V6z"/><polyline points="9,12 11,14.2 15,9.6"/>
```

**star** — highlight, quality, testimonial marker
```svg
<polygon points="12,3 14.6,9.3 21.5,9.8 16.2,14.1 18,20.8 12,17 6,20.8 7.8,14.1 2.5,9.8 9.4,9.3"/>
```

**thumbs-up** — satisfaction, approval, endorsement
```svg
<path d="M7 21V10"/><path d="M7 10l3.5-6.5a1.8 1.8 0 0 1 3.3 1.3L12.8 9H19a2 2 0 0 1 2 2.3l-1.3 7A2 2 0 0 1 17.7 20H7"/>
```

**heart** — care, values, customer relationship
```svg
<path d="M12 20s-7.5-4.7-9.5-9A5 5 0 0 1 12 6a5 5 0 0 1 9.5 5c-2 4.3-9.5 9-9.5 9z"/>
```

**leaf** — sustainability, environment, CSR
```svg
<path d="M5 19c8 0 14-6 14-14a14 14 0 0 0-14 14z"/><path d="M5 19c0-5 3-9 8-11"/>
```

**lightbulb** — idea, innovation, insight
```svg
<path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.4 1 1.1 1 1.9V17h5v-1.2c0-.8.4-1.5 1-1.9A6 6 0 0 0 12 3z"/>
```

### Logistics & finance

**wallet** — budget, finance, revenue
```svg
<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M17 12.5h2.5"/><path d="M3 9.5h18"/>
```

**credit-card** — payment, billing, pricing
```svg
<rect x="3" y="5.5" width="18" height="13" rx="1.6"/><line x1="3" y1="9.5" x2="21" y2="9.5"/><line x1="7" y1="14.5" x2="11" y2="14.5"/>
```

**box** — product, package, delivery
```svg
<path d="M3 8l9-4.5L21 8v9l-9 4.5L3 17z"/><path d="M3 8l9 4.5L21 8"/><line x1="12" y1="12.5" x2="12" y2="21.5"/>
```

**truck** — logistics, shipping, distribution
```svg
<rect x="2" y="8" width="12" height="9"/><path d="M14 11h4l4 3.5V17h-8z"/><circle cx="7" cy="19" r="1.6"/><circle cx="17.5" cy="19" r="1.6"/>
```

### Social/platform marks

Simplified schematic pictograms for a "suivez-nous" / contact-footer row —
**not the platforms' official logo artwork**. They're fine for a generic
"find us on social media" line the same way every icon library (Feather,
Lucide, Font Awesome) ships one. If the user needs the exact official brand
mark (a strict brand-guideline document, a page going to the platform itself),
ask them for the real asset instead of using these.

**linkedin**
```svg
<rect x="3" y="3" width="18" height="18" rx="3"/><line x1="7.5" y1="10" x2="7.5" y2="17"/><circle cx="7.5" cy="6.8" r="1" fill="currentColor" stroke="none"/><line x1="11" y1="17" x2="11" y2="10"/><path d="M11 13a2.3 2.3 0 0 1 4.6 0V17"/>
```

**x** (formerly Twitter)
```svg
<line x1="4" y1="4" x2="20" y2="20"/><line x1="20" y1="4" x2="4" y2="20"/>
```

**facebook**
```svg
<circle cx="12" cy="12" r="9"/><path d="M13.8 21v-7h2.2l.4-3h-2.6V9.2c0-.9.3-1.5 1.6-1.5h1.3V5.1c-.6-.1-1.5-.1-2.5-.1-2.2 0-3.6 1.3-3.6 3.7V11H8.3v3h2.3v7"/>
```

**instagram**
```svg
<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r="0.9" fill="currentColor" stroke="none"/>
```

**youtube**
```svg
<rect x="2.5" y="6" width="19" height="12" rx="3"/><polygon points="10.5,9.5 10.5,14.5 15,12" fill="currentColor" stroke="none"/>
```

Need a concept not covered here? Draw a new one in the exact same style
(`viewBox="0 0 24 24"`, `stroke-width="1.8"`, rounded caps/joins, built from
simple primitives — circle/rect/line/polyline/short path) rather than
dropping in an icon from a different visual language (emoji, a filled
Material icon, a different stroke weight) into an otherwise line-icon document.

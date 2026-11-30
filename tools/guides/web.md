# Turning references into web pages, artifacts and Design mockups

The Sites section (2,100+ entries, mostly landing pages for AI, SaaS, fintech, portfolios and agencies) is the richest part of the catalogue. Useful tags: `Landing page`, `Hero`, `Feature grid`, `Pricing`, `Testimonials`, `CTA section`, `Footer`, `Bento grid`, `Dashboard`, `Dark mode`, `Light mode`, `Serif`, `Monospace`, `Oversized type`, `Scroll animation`, `Hover effect`, `Glassmorphism`.

## Read the reference like a spec

- **Section skeleton**: list the sections top to bottom (nav → hero → logos strip → feature grid → testimonial → pricing → CTA → footer). Copy the order and density, then swap in Nate's content.
- **Grid**: count columns and estimate the max content width (commonly 1100–1280px) and gutter.
- **Type pairing**: note display vs body face (serif display + sans body, mono accents, etc.) and the scale jump between hero and body — great sites use big contrast (e.g. 72–96px hero vs 16–18px body).
- **Palette**: one neutral background, one ink color, one accent. Note where the accent is used (usually CTA + one highlight only).
- **Signature move**: most strong references have one memorable thing (a scroll-driven reveal, a bento grid, a cursor effect, an oversized wordmark). Pick one; don't stack five.

## Building

- Use CSS custom properties for the palette and spacing scale pulled from the reference so changes stay global.
- `display: grid` with `grid-template-columns: repeat(auto-fit, minmax(…))` for feature/bento grids; `clamp()` for fluid type.
- Motion: prefer CSS transitions and `@keyframes` on `transform`/`opacity`; wrap in `@media (prefers-reduced-motion: no-preference)`.
- Make it responsive down to a phone width — many references are desktop-only shots, so decide how each section stacks.

## Claude Design mockups

When the work goes to the Design artifact type, use the board's direction as the brief: name the layout skeleton, palette and type pairing explicitly in the design so revisions keep them consistent.

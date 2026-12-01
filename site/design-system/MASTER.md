# Technical Author site — design system (MASTER)

Source of truth for the landing page and docs in `site/`. Page-specific overrides
would go in `pages/<page>.md`; none exist yet.

> Provenance: built with the ui-ux-pro-max skill's rule priorities (SKILL.md).
> The skill's search database and `--design-system` script were not installed on the
> build machine, so no tokens below come from a database match. Visual direction is
> taken from the repository's own `docs/social-preview.png`; rules come from the
> skill's priority table (fallback defaults).

## Product read

- **Type:** developer tool / open-source Agent Skill, beta.
- **Audience:** software engineers, tech leads, architects, developer advocates.
- **Tone:** editorial, precise, honest about limits. Content-first, not salesy.
- **Pattern:** documentation-led landing → hero, problem, features, modes demo,
  workflow, verification, evidence (pilot), install, FAQ, then docs with sidebar.

## Style

"Editor's desk": warm paper background with faint ruled lines, serif display type,
monospace tags, a red-pen accent for edits and a green accent for verified claims.
Flat, no glassmorphism, no gradients, no emoji icons (inline SVG only).

## Color tokens (contrast measured, WCAG 2.x)

| Token | Light | Dark | Use | Min text contrast |
|---|---|---|---|---|
| `--bg` | `#F4EFE6` | `#151417` | Page | — |
| `--surface` | `#FFFDF8` | `#1F1D22` | Cards, "paper" | — |
| `--code-bg` | `#ECE5D8` | `#29262C` | Inline code, chips, bars | — |
| `--pre-bg` | `#FAF7F1` | `#29262C` | Code blocks (keeps high-contrast Shiki comments ≥ 4.7:1) | — |
| `--ink` | `#1C1B1F` | `#EEE8DD` | Body, headings | 12.2:1 |
| `--muted` | `#55524D` | `#B5AEA3` | Secondary text | 6.2:1 |
| `--accent` | `#A63A22` | `#F08A6C` | Links, edits, CTA | 5.2:1 |
| `--ok` | `#2C6A4C` | `#86C9A2` | Verified | 5.1:1 |
| `--line` | `#8C857A` | `#7A7368` | Borders (non-text) | ≥2.9:1 |

Primary button: white on `--accent` (6.5:1) in light; `--bg` on `--accent` (7.5:1) in dark.
Status is never conveyed by color alone: every status chip carries a text label and glyph.

## Typography

- Display: **Source Serif 4** (variable), 600–700.
- Body/UI: **Inter** (variable), 16px base, line-height 1.6, 65–75ch measure.
- Mono: **JetBrains Mono** (variable) for code, mode names, tags.
- Annotation: **Caveat**, decorative margin notes only (never body copy).
- Fonts self-hosted via Fontsource (no third-party font requests), `font-display: swap`.
- Fluid scale: h1 `clamp(2.6rem, 6vw + 1rem, 5rem)`, h2 `clamp(1.8rem, 2.5vw + 1rem, 2.6rem)`.

## Spacing & layout

- 8px base scale: 4, 8, 12, 16, 24, 32, 48, 64, 96.
- Content max width 1160px; prose max 72ch; side gutter 16px (mobile) → 32px.
- Mobile-first; breakpoints 640 / 900 / 1100. No horizontal page scroll; wide tables
  scroll inside their own container.

## Interaction & accessibility (priority 1–2)

- Skip link; visible `:focus-visible` ring (2px accent + 2px offset); never removed.
- Targets ≥ 44×44px; ≥ 8px between adjacent targets.
- Tabs follow the WAI-ARIA tabs pattern (roving tabindex, arrow keys, Home/End).
- Copy buttons announce result through an `aria-live` region.
- Icon-only buttons carry `aria-label`; decorative SVGs are `aria-hidden`.
- Theme toggle respects `prefers-color-scheme`; choice saved in localStorage (guarded).

## Motion (priority 7)

- 150–250ms ease-out for hover/focus; no layout-property animation.
- Single subtle reveal on the hero annotations; all motion disabled under
  `prefers-reduced-motion: reduce`.

## Performance (priority 3)

- Static output, zero framework JS; small inline scripts only for tabs, copy, theme,
  mobile nav.
- Images have explicit width/height; social preview is the only raster image.

## Content rules (from the skill being documented)

- Do not overstate: beta status, untested hosts and qualitative pilot scores are
  always shown with their caveats.
- No invented numbers, testimonials, logos or download counts.

## Anti-patterns to avoid

Purple/blue AI gradients, glass cards, emoji icons, generic stock illustrations,
hover-only affordances, gray-on-gray text, centered walls of text, fake social proof.

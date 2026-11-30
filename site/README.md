# Technical Author site

Landing page and documentation for the Technical Author skill, built with Astro and
deployed to GitHub Pages at `https://atheodosiou.github.io/technical-author-skill/`.

This folder is not part of the distributed skill or its ZIP packages.

## Develop

```sh
cd site
npm ci
npm run dev      # http://localhost:4321/technical-author-skill/
npm run build    # static output in site/dist
npm run check    # Astro type and template checks
```

## Layout

- `src/pages/index.astro`: landing page.
- `src/content/docs/*.md`: documentation pages (frontmatter: title, description, order, section).
  Root-relative links such as `/docs/modes/` get the Pages base path automatically.
- `src/data/site.ts`: version, release links and shared content (modes, rubric, milestones).
  Update `VERSION` and the docs' `v0.7.2` links when a new release is published.
- `design-system/MASTER.md`: color, type, spacing and accessibility rules.

## Deploy

`.github/workflows/pages.yml` builds and deploys on pushes to `main` that touch `site/`.
One-time setup: repository **Settings → Pages → Source: GitHub Actions**.

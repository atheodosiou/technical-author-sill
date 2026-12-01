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
- `src/data/site.ts`: release links and shared content (modes, rubric, milestones).
- **Version:** read at build time from `version:` in `skills/technical-author/SKILL.md`
  (`version.mjs`). Docs Markdown uses `{{version}}` and `{{tag}}` tokens. On a new
  release, also update the checksum lines in `src/content/docs/installation.md`,
  which are specific to each release's files.
- `design-system/MASTER.md`: color, type, spacing and accessibility rules.

## Deploy

`.github/workflows/site.yml` runs `astro check` and a build on pull requests that touch the site.
`.github/workflows/pages.yml` builds and deploys on pushes to `main` that touch `site/` or the skill version.
Dependabot (`.github/dependabot.yml`) proposes weekly grouped updates for site packages and actions.
One-time setup: repository **Settings → Pages → Source: GitHub Actions**.

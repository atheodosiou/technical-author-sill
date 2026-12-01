// @ts-check
import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import sitemap from '@astrojs/sitemap';
import { remarkVersion, VERSION } from './version.mjs';

const site = 'https://atheodosiou.github.io';
const base = '/technical-author-skill';

/**
 * Prefix root-relative links written in docs Markdown (e.g. `/docs/modes/`)
 * with the GitHub Pages base path, so content stays base-agnostic.
 */
function rehypeBaseLinks() {
  /** @param {any} node */
  const visit = (node) => {
    // Docs tables scroll horizontally on small screens: make them keyboard-focusable.
    if (node.type === 'element' && node.tagName === 'table') {
      node.properties = { ...node.properties, tabIndex: 0 };
    }
    if (node.type === 'element' && node.tagName === 'a') {
      const href = node.properties?.href;
      if (typeof href === 'string' && href.startsWith('/') && !href.startsWith('//') && !href.startsWith(base + '/')) {
        node.properties.href = base + href;
      }
    }
    node.children?.forEach(visit);
  };
  return (/** @type {any} */ tree) => visit(tree);
}

export default defineConfig({
  site,
  base,
  trailingSlash: 'always',
  integrations: [sitemap()],
  // Expose the skill version (read from SKILL.md at config time) to site code.
  vite: { define: { __SKILL_VERSION__: JSON.stringify(VERSION) } },
  markdown: {
    processor: unified({ remarkPlugins: [remarkVersion], rehypePlugins: [rehypeBaseLinks] }),
    shikiConfig: {
      // High-contrast variants keep comments and punctuation above WCAG AA on our code backgrounds.
      themes: { light: 'github-light-high-contrast', dark: 'github-dark-high-contrast' },
      defaultColor: false,
      wrap: false,
    },
  },
});

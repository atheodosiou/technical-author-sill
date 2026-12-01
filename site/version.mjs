// Single source of truth for the documented release: the `version` field in the
// canonical skill's SKILL.md frontmatter. Read at build time.
import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const skillMd = resolve(here, '../skills/technical-author/SKILL.md');

const match = readFileSync(skillMd, 'utf8').match(/^\s+version:\s*"(\d+\.\d+\.\d+)"\s*$/m);
if (!match) throw new Error(`Could not read the skill version from ${skillMd}`);

/** e.g. "0.7.2" */
export const VERSION = match[1];
/** e.g. "v0.7.2" */
export const TAG = `v${VERSION}`;

/**
 * Remark plugin: replaces `{{version}}` and `{{tag}}` in docs Markdown text,
 * inline code, code blocks and link URLs.
 */
export function remarkVersion() {
  const sub = (s) => s.replaceAll('{{version}}', VERSION).replaceAll('{{tag}}', TAG);
  /** @param {any} node */
  const visit = (node) => {
    if (typeof node.value === 'string') node.value = sub(node.value);
    if (typeof node.url === 'string') node.url = sub(node.url);
    node.children?.forEach(visit);
  };
  return (/** @type {any} */ tree) => visit(tree);
}

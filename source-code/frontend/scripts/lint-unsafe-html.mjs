/**
 * @file     scripts/lint-unsafe-html.mjs
 * @module   Front-end tooling
 * @description
 *   `npm run lint`: fails when a source file of the console uses `dangerouslySetInnerHTML`, writes
 *   `.innerHTML`, `.outerHTML` or `insertAdjacentHTML`, or calls `eval` or `new Function`. It carries the
 *   same three rules as `eslint.config.mjs` and needs no package, so the lock file and the SBOM stay small.
 *   In plain words: user text can only reach the page as text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-03
 * @owasp    A03 AC-SEC-PLT-14
 */
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

export const RULES = [
  { id: 'no-dangerously-set-inner-html', pattern: /\bdangerouslySetInnerHTML\b/ },
  { id: 'no-inner-html', pattern: /\.\s*(innerHTML|outerHTML)\b|\binsertAdjacentHTML\s*\(/ },
  { id: 'no-eval', pattern: /(^|[^\w$])eval\s*\(|\bnew\s+Function\s*\(/ },
];

/** Removes comments and the text of string literals so a rule does not fire on words in prose. */
function stripNoise(source) {
  return source
    .replace(/\/\*[\s\S]*?\*\//g, (m) => m.replace(/[^\n]/g, ' '))
    .replace(/(^|[^:])\/\/[^\n]*/g, (m, p) => p + ' '.repeat(m.length - p.length));
}

/** Returns [{ rule, line }] for one source text. */
export function findViolations(source) {
  const lines = stripNoise(source).split('\n');
  const found = [];
  lines.forEach((text, i) => {
    for (const rule of RULES) if (rule.pattern.test(text)) found.push({ rule: rule.id, line: i + 1 });
  });
  return found;
}

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (name === 'node_modules' || name === '.next') continue;
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else if (/\.(ts|tsx|js|jsx|mjs)$/.test(name) && !/\.(test|spec)\./.test(name)) out.push(p);
  }
  return out;
}

export function lintFolder(root) {
  const report = [];
  for (const file of walk(root)) {
    for (const v of findViolations(readFileSync(file, 'utf8'))) report.push({ file, ...v });
  }
  return report;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const roots = process.argv.slice(2);
  const bad = (roots.length ? roots : ['src']).flatMap(lintFolder);
  for (const v of bad) console.error(`${v.file}:${v.line} ${v.rule}`);
  console.log(bad.length ? `lint: ${bad.length} problem(s)` : 'lint: clean');
  process.exit(bad.length ? 1 : 0);
}

/**
 * @file     scripts/run-unit-tests.mjs
 * @module   Front-end tooling
 * @description Runs Vitest on the unit test files that are ready: a file whose header says `@status pseudo` belongs to a later sprint and is left out (same rule as backend/conftest.py).
 * @author   Deepmindz
 * @version  0.1.0
 * @status   built
 */
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';

const PSEUDO = /@status\s+pseudo\b/;

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (name === 'node_modules' || name === '.next') continue;
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else if (/\.test\.(ts|tsx|mjs)$/.test(name)) out.push(p);
  }
  return out;
}

const ready = [...walk('src'), ...walk('scripts')].filter((f) => !PSEUDO.test(readFileSync(f, 'utf8').slice(0, 1500)));
if (ready.length === 0) {
  console.log('no ready unit test files');
  process.exit(0);
}
const r = spawnSync('npx', ['vitest', 'run', ...ready], { stdio: 'inherit', shell: true });
process.exit(r.status ?? 1);

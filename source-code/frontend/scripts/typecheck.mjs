/**
 * @file     scripts/typecheck.mjs
 * @module   Front-end tooling
 * @description Runs the TypeScript check on the files that are ready: a file whose header says `@status pseudo` belongs to a later sprint and is left out (same rule as run-unit-tests.mjs and backend/conftest.py).
 * @author   Project team
 * @version  0.1.0
 * @status   built
 */
import { readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';

const PSEUDO = /@status\s+pseudo\b/;

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (name === 'node_modules' || name === '.next') continue;
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out);
    else if (/\.(ts|tsx)$/.test(name) && !name.endsWith('.d.ts')) out.push(p);
  }
  return out;
}

const skipped = ['src', 'tests'].flatMap((d) => walk(d)).filter((f) => PSEUDO.test(readFileSync(f, 'utf8').slice(0, 1500)));
const config = { extends: './tsconfig.json', compilerOptions: { incremental: false }, exclude: ['node_modules', ...skipped.map((f) => f.split(String.fromCharCode(92)).join('/'))] };
writeFileSync('tsconfig.ready.json', JSON.stringify(config, null, 2));
const r = spawnSync('npx', ['tsc', '--noEmit', '-p', 'tsconfig.ready.json'], { stdio: 'inherit', shell: true });
process.exit(r.status ?? 1);

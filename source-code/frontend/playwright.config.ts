import { readdirSync, readFileSync } from 'node:fs';
import { defineConfig } from '@playwright/test';

// Specs whose header says `@status pseudo` belong to a later sprint: leave them out (same rule as the back end).
const pseudo = ['tests/e2e', 'tests/ux']
  .flatMap((dir) => readdirSync(dir).filter((f) => f.endsWith('.spec.ts')).map((f) => ({ dir, f })))
  .filter(({ dir, f }) => /@status\s+pseudo\b/.test(readFileSync(`${dir}/${f}`, 'utf8').slice(0, 1500)))
  .map(({ f }) => `**/${f}`);

const base = process.env.E2E_BASE_URL ?? 'http://localhost:3417';

// Traces are always kept (proof for the team). The console starts by itself unless one is already running.
export default defineConfig({
  testDir: './tests',
  testMatch: ['e2e/**/*.spec.ts', 'ux/**/*.spec.ts'],
  testIgnore: pseudo,
  reporter: [['list'], ['json', { outputFile: 'tests/e2e/report/results.json' }]],
  use: { trace: 'on', screenshot: 'on', baseURL: base },
  webServer: { command: 'npm run dev -- -p 3417', url: `${base}/login`, reuseExistingServer: true, timeout: 120_000 },
});

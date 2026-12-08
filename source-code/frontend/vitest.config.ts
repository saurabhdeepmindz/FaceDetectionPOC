import { defineConfig } from 'vitest/config';

export default defineConfig({
  oxc: { jsx: { runtime: 'automatic' } },
  test: { environment: 'jsdom', include: ['src/**/*.test.{ts,tsx}', 'scripts/**/*.test.mjs'], globals: false, setupFiles: ['./vitest.setup.ts'] },
  resolve: { alias: { '@': new URL('./src', import.meta.url).pathname } },
});

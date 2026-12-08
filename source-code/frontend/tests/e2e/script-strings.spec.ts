/**
 * @file     tests/e2e/script-strings.spec.ts
 * @module   Front-end shared pieces
 * @description
 *   Runs script and markup strings through the shared text components in a real browser: each string must
 *   appear as text, no script must run, no element must be made from it, and no link may carry a script address.
 *   Each screen epic adds its own text fields to FIELDS (a page path and the field's test id).
 *   In plain words: text that looks like code is shown as plain text, in a real browser.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/tests/e2e/script-strings.spec.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-04
 */
import { createElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { expect, test } from '@playwright/test';

import { SafeLink } from '../../src/components/ui/SafeLink';
import { SafeText } from '../../src/components/ui/SafeText';

const MARK = 'window.__xss = (window.__xss || 0) + 1';

// Strings that would run or build elements if they were put into a page as markup.
const STRINGS: readonly string[] = [
  `<script>${MARK}</script>`,
  `<img src=x onerror="${MARK}">`,
  `<svg onload="${MARK}"></svg>`,
  `"><script>${MARK}</script>`,
  `'><img src=x onerror=${MARK}>`,
  `<iframe srcdoc="<script>${MARK}</script>"></iframe>`,
  `<a href="javascript:${MARK}">click</a>`,
  `<body onload="${MARK}">`,
  `<style>@import 'https://attacker.example/x.css';</style>`,
  `<math><mtext><script>${MARK}</script></mtext></math>`,
  `&lt;script&gt;${MARK}&lt;/script&gt;`,
  `{{constructor.constructor('${MARK}')()}}`,
  '${alert(1)} `${alert(1)}`',
  `<details open ontoggle="${MARK}">`,
  `<input autofocus onfocus="${MARK}">`,
];

const BAD_LINKS: readonly string[] = [
  `javascript:${MARK}`,
  `JaVaScRiPt:${MARK}`,
  ` javascript:${MARK}`,
  `java\tscript:${MARK}`,
  `data:text/html,<script>${MARK}</script>`,
  `vbscript:msgbox(1)`,
];

// Screen epics add their own fields here: { path: '/tenants', testId: 'tenant-name-cell' }.
const FIELDS: readonly { path: string; testId: string }[] = [];

function page(markup: string): string {
  return `<!doctype html><html><body><div id="host">${markup}</div></body></html>`;
}

test.describe('script strings are shown as text', () => {
  test('TC-SEC01-007-S01: SafeText shows every string as text and runs nothing', async ({ page: browser }) => {
    // @tc TC-SEC01-007-S01
    const dialogs: string[] = [];
    browser.on('dialog', (dialog) => {
      dialogs.push(dialog.message());
      void dialog.dismiss();
    });
    for (const value of STRINGS) {
      await browser.setContent(page(renderToStaticMarkup(createElement(SafeText, { value }))));
      await browser.waitForTimeout(50);
      expect(await browser.evaluate(() => (window as unknown as { __xss?: number }).__xss), value).toBeUndefined();
      expect(await browser.locator('#host script, #host img, #host svg, #host iframe, #host style, #host input, #host details, #host math').count(), value).toBe(0);
      expect(await browser.locator('#host a[href^="javascript" i]').count(), value).toBe(0);
      expect((await browser.locator('#host').textContent()) ?? '', value).toBe(value);
    }
    expect(dialogs).toEqual([]);
  });

  test('TC-SEC01-007-S01: SafeLink never gives a script address and shows its text as text', async ({ page: browser }) => {
    // @tc TC-SEC01-007-S01
    for (const href of BAD_LINKS) {
      await browser.setContent(page(renderToStaticMarkup(createElement(SafeLink, { href, children: STRINGS[0] }))));
      const hrefs = await browser.locator('#host a').evaluateAll((nodes) => nodes.map((n) => n.getAttribute('href') ?? ''));
      for (const value of hrefs) expect(value.trim().toLowerCase().replace(/\s/g, ''), href).not.toMatch(/^(javascript|data|vbscript):/);
      expect(await browser.locator('#host script').count(), href).toBe(0);
      expect(await browser.evaluate(() => (window as unknown as { __xss?: number }).__xss), href).toBeUndefined();
    }
    await browser.setContent(page(renderToStaticMarkup(createElement(SafeLink, { href: 'https://example.com/a?b=1', children: STRINGS[1] }))));
    expect(await browser.locator('#host a').getAttribute('href')).toBe('https://example.com/a?b=1');
    expect(await browser.locator('#host img').count()).toBe(0);
  });

  for (const field of FIELDS) {
    test(`TC-SEC01-007-S01: ${field.path} shows ${field.testId} as text`, async ({ page: browser }) => {
      // @tc TC-SEC01-007-S01
      await browser.goto(field.path);
      expect(await browser.getByTestId(field.testId).count()).toBeGreaterThan(0);
    });
  }
});

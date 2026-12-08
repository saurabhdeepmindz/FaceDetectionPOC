/**
 * @file     src/styles/hf-styles.test.ts
 * @module   Styles
 * @description
 *   Tests of the copied high-fidelity stylesheets.
 *   In plain words: the two files are identical to the source and hold no demo account or demo code.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-04
 */
import { readdirSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

const SOURCE = '../../Docs/HF-Mockups/HighFidelityMockups/01-Login/assets/';

describe('high-fidelity stylesheets', () => {
  for (const name of ['hf-tokens.css', 'hf-ui.css']) {
    it(`${name} is identical to the high-fidelity source (TC-LGN01-015-J03)`, () => {
      expect(readFileSync(`src/styles/${name}`).equals(readFileSync(SOURCE + name))).toBe(true);
    });
  }

  it('holds only the three stylesheets and no script (TC-LGN01-015-E03)', () => {
    expect(readdirSync('src/styles').filter((f) => !f.endsWith('.test.ts')).sort()).toEqual(['hf-login.css', 'hf-tokens.css', 'hf-ui.css']);
  });

  it('holds no demo account, address or six-digit code (TC-LGN01-015-E03)', () => {
    for (const name of ['hf-tokens.css', 'hf-ui.css', 'hf-login.css']) {
      const text = readFileSync(`src/styles/${name}`, 'utf8');
      expect(text).not.toMatch(/meera|nair|@[a-z0-9-]+\.(org|com|test)/i);
      expect(text).not.toMatch(/(?<![#\w-])\d{6}(?![\w-])/);
    }
  });

  it('keeps every rule of hf-login.css as it is in the HF page and drops the demo rules (TC-LGN01-015-J03)', () => {
    const html = readFileSync('../../Docs/HF-Mockups/HighFidelityMockups/01-Login/HF-LGN-01-admin-login.html', 'utf8');
    const page = html.replace(/\s+/g, '');
    const ours = readFileSync('src/styles/hf-login.css', 'utf8');
    const rules = ours.split(/\r?\n/).filter((l) => l.startsWith('.lg'));
    expect(rules.length).toBeGreaterThan(8);
    for (const rule of rules) for (const one of rule.match(/[^{}]+\{[^}]*\}/g) ?? []) expect(page).toContain(one.replace(/\s+/g, ''));
    expect(ours).not.toMatch(/\.demo|foot-note/);
  });
});

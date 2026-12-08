/**
 * @file     scripts/lint-unsafe-html.test.mjs
 * @module   Front-end tooling
 * @description
 *   Unit tests of the lint rules of the security baseline, with a check that the console source is clean.
 *   In plain words: the three unsafe patterns are found, prose is not, and `src` has none.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-03
 */
import { describe, expect, it } from 'vitest';

import { findViolations, lintFolder } from './lint-unsafe-html.mjs';

const rules = (src) => findViolations(src).map((v) => v.rule);

describe('lint rules of the security baseline', () => {
  it('finds dangerouslySetInnerHTML', () => {
    expect(rules('<div dangerouslySetInnerHTML={{ __html: x }} />')).toEqual(['no-dangerously-set-inner-html']);
  });

  it.each(['el.innerHTML = x;', 'el . outerHTML = x', 'el.insertAdjacentHTML("beforeend", x)'])('finds %s', (src) => {
    expect(rules(src)).toEqual(['no-inner-html']);
  });

  it.each(['eval(code)', 'x = eval ("1")', 'new Function("return 1")', 'window.eval(1) ; eval(2)'])('finds %s', (src) => {
    expect(rules(src)).toContain('no-eval');
  });

  it('does not fire on comments or on names that only contain the word', () => {
    expect(rules('// never use innerHTML or eval(x)\n/* dangerouslySetInnerHTML */\nconst medieval = 1; retrieval(2)')).toEqual([]);
  });

  it('reports the line number', () => {
    expect(findViolations('a\nb\nel.innerHTML = 1')[0]).toEqual({ rule: 'no-inner-html', line: 3 });
  });

  it('finds none in the console source', () => {
    expect(lintFolder('src')).toEqual([]);
  });
});

/**
 * @file     src/lib/csv-safe.test.ts
 * @module   Front-end shared pieces
 * @description
 *   Unit tests of escapeCsvCell.
 *   In plain words: a cell that starts like a formula is quoted; quotes are doubled; line breaks stay inside quotes.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/lib/csv-safe.test.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-02
 */
import { describe, expect, it } from 'vitest';

import { escapeCsvCell } from './csv-safe';

describe('escapeCsvCell', () => {
  it.each(['=1+1', '+SUM(A1)', '-2+3', '@SUM(A1)', '\t=1', '\r=1'])('puts a leading quote before %j', (cell) => {
    const out = escapeCsvCell(cell);
    expect(out.replace(/^"/, '').startsWith("'")).toBe(true);
  });

  it('keeps an ordinary cell as it is', () => {
    expect(escapeCsvCell('Acme Ltd')).toBe('Acme Ltd');
    expect(escapeCsvCell('a=b')).toBe('a=b');
  });

  it('doubles quotes and wraps a cell that has a quote or a comma', () => {
    expect(escapeCsvCell('say "hi"')).toBe('"say ""hi"""');
    expect(escapeCsvCell('a,b')).toBe('"a,b"');
  });

  it('keeps line breaks inside quotes', () => {
    expect(escapeCsvCell('line1\nline2')).toBe('"line1\nline2"');
    expect(escapeCsvCell('=cmd\r\nx')).toBe('"\'=cmd\r\nx"');
  });

  it('writes numbers and booleans as they are, and null as an empty cell', () => {
    expect(escapeCsvCell(-5)).toBe('-5');
    expect(escapeCsvCell(3.5)).toBe('3.5');
    expect(escapeCsvCell(true)).toBe('true');
    expect(escapeCsvCell(null)).toBe('');
    expect(escapeCsvCell(undefined)).toBe('');
  });

  it('a formula with a quote is quoted and doubled', () => {
    expect(escapeCsvCell('=HYPERLINK("http://evil.example","x")')).toBe(`"'=HYPERLINK(""http://evil.example"",""x"")"`);
  });
});

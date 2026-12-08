/**
 * @file     src/lib/csv-safe.ts
 * @module   Front-end shared pieces
 * @description
 *   Makes one cell of a CSV export safe: a text cell that starts with `=`, `+`, `-`, `@`, a tab or a
 *   carriage return gets a leading quote so a spreadsheet does not run it as a formula; double quotes
 *   are doubled and a cell with a comma, quote or line break is wrapped in double quotes.
 *   In plain words: an exported cell can never run as a formula.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/lib/csv-safe.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-02
 */

const FORMULA_START = /^[=+\-@\t\r]/;
const NEEDS_QUOTES = /[",\r\n]/;

/**
 * @class escapeCsvCell
 * @story US-SEC01-007
 * @subtask ST-SEC01-007-FE-02
 * In plain words: returns the text to write in one CSV cell. A number or boolean is written as is
 * (a negative number is not a formula); null and undefined give an empty cell.
 */
export function escapeCsvCell(value: unknown): string {
  if (value === null || value === undefined) return '';
  if (typeof value === 'number' || typeof value === 'boolean' || typeof value === 'bigint') return String(value);
  let text = String(value);
  if (FORMULA_START.test(text)) text = `'${text}`;
  if (NEEDS_QUOTES.test(text)) text = `"${text.replace(/"/g, '""')}"`;
  return text;
}

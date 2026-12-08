/**
 * @file     src/components/ui/SafeText/SafeText.tsx
 * @module   Front-end shared pieces
 * @description
 *   Prints a value from a user as text on a screen: no HTML, no control characters, no bidirectional
 *   override characters, an optional length cap.
 *   In plain words: text from users is shown as text on every screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/ui/SafeText/SafeText.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-01
 */

// Control characters (Cc), Unicode line and paragraph separators, and the bidirectional marks and overrides.
const REMOVED = /[\p{Cc}\u2028\u2029\u061C\u200E\u200F\u202A-\u202E\u2066-\u2069]/gu;

export interface SafeTextProps {
  value: unknown;
  max?: number;
}

/**
 * @class cleanText
 * @story US-SEC01-007
 * @subtask ST-SEC01-007-FE-01
 * @owasp A03 AC-SEC-PLT-14
 * In plain words: returns the value as plain text without control or bidirectional characters, cut to `max` characters.
 */
export function cleanText(value: unknown, max?: number): string {
  if (value === null || value === undefined) return '';
  const text = String(value).replace(REMOVED, '');
  if (max === undefined || max < 0) return text;
  const chars = Array.from(text);
  return chars.length > max ? `${chars.slice(0, max).join('')}…` : text;
}

/**
 * @class SafeText
 * @story US-SEC01-007
 * @subtask ST-SEC01-007-FE-01
 * @owasp A03 AC-SEC-PLT-14
 * In plain words: prints the value as a text node. React escapes it; nothing is ever parsed as HTML.
 */
export function SafeText({ value, max }: SafeTextProps) {
  return <>{cleanText(value, max)}</>;
}

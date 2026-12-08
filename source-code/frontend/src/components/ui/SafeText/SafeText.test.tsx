/**
 * @file     src/components/ui/SafeText/SafeText.test.tsx
 * @module   Front-end shared pieces
 * @description
 *   Unit tests of SafeText: text shown as text, control and bidirectional characters removed.
 *   In plain words: a hostile value cannot become markup or reorder the text on screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/ui/SafeText/SafeText.test.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-01
 */
import { render } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { SafeText, cleanText } from './SafeText';

describe('SafeText', () => {
  it('shows markup as text, never as elements (TC-SEC01-007-S01 unit part)', () => {
    const { container } = render(<SafeText value={'<img src=x onerror=alert(1)><script>alert(2)</script>'} />);
    expect(container.querySelector('img')).toBeNull();
    expect(container.querySelector('script')).toBeNull();
    expect(container.textContent).toBe('<img src=x onerror=alert(1)><script>alert(2)</script>');
  });

  it('removes control characters', () => {
    expect(cleanText('a\u0000b\u0007c\r\nd\te\u0085f')).toBe('abcdef');
  });

  it('removes bidirectional marks and overrides', () => {
    expect(cleanText('abc\u202Edef\u202C\u2066x\u2069\u200E\u200F\u061C')).toBe('abcdefx');
  });

  it('removes line and paragraph separators', () => {
    expect(cleanText('a\u2028b\u2029c')).toBe('abc');
  });

  it('prints empty for null and undefined, and text for numbers', () => {
    expect(cleanText(null)).toBe('');
    expect(cleanText(undefined)).toBe('');
    expect(cleanText(42)).toBe('42');
  });

  it('cuts to max characters with an ellipsis, counting whole characters', () => {
    expect(cleanText('abcdef', 3)).toBe('abc…');
    expect(cleanText('abc', 3)).toBe('abc');
    expect(cleanText('😀😀😀😀', 2)).toBe('😀😀…');
  });
});

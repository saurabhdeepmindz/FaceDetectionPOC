/**
 * @file     src/components/ui/SafeLink/SafeLink.test.tsx
 * @module   Front-end shared pieces
 * @description
 *   Unit tests of SafeLink: only https, http and mailto make a link.
 *   In plain words: javascript: and data: addresses are shown as text, not as links.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/ui/SafeLink/SafeLink.test.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-01
 */
import { render } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { SafeLink, allowedHref } from './SafeLink';

describe('SafeLink', () => {
  it.each(['https://example.org/a?b=1', 'http://example.org', 'mailto:a@example.org', 'HTTPS://EXAMPLE.ORG'])(
    'makes a link for %s',
    (href) => {
      const { container } = render(<SafeLink href={href}>go</SafeLink>);
      const a = container.querySelector('a');
      expect(a).not.toBeNull();
      expect(a?.getAttribute('rel')).toContain('noopener');
      expect(a?.textContent).toBe('go');
    },
  );

  it.each([
    'javascript:alert(1)',
    'JaVaScRiPt:alert(1)',
    'java\tscript:alert(1)',
    ' javascript:alert(1)',
    'data:text/html,<script>alert(1)</script>',
    'vbscript:msgbox(1)',
    'file:///etc/passwd',
    '//evil.example/x',
    '/relative/path',
    '',
  ])('shows %j as plain text, no anchor (TC-SEC01-007-S01 unit part)', (href) => {
    const { container } = render(<SafeLink href={href} />);
    expect(container.querySelector('a')).toBeNull();
    expect(container.querySelector('[data-testid="safe-link-text"]')).not.toBeNull();
  });

  it('handles values that are not text', () => {
    expect(allowedHref(null)).toBeNull();
    expect(allowedHref(undefined)).toBeNull();
    expect(allowedHref({})).toBeNull();
  });

  it('removes bidirectional characters from the label', () => {
    const { container } = render(<SafeLink href="https://example.org">{'ab\u202Ecd'}</SafeLink>);
    expect(container.textContent).toBe('abcd');
  });
});

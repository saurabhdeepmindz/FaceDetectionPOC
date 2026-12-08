/**
 * @file     src/components/ui/SafeLink/SafeLink.tsx
 * @module   Front-end shared pieces
 * @description
 *   A link built from a value a user supplied. Only the schemes https, http and mailto make a link;
 *   any other scheme (javascript:, data:, vbscript: ...) is shown as plain text.
 *   In plain words: a hostile link never becomes a clickable link.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/ui/SafeLink/SafeLink.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-007
 * @subtask  ST-SEC01-007-FE-01
 */
import { cleanText } from '../SafeText';

const ALLOWED_SCHEMES = new Set(['https:', 'http:', 'mailto:']);

export interface SafeLinkProps {
  href: unknown;
  children?: string;
  max?: number;
}

/**
 * @class allowedHref
 * @story US-SEC01-007
 * @subtask ST-SEC01-007-FE-01
 * @owasp A03 AC-SEC-PLT-14
 * In plain words: returns the cleaned address when its scheme is allowed, otherwise null.
 */
export function allowedHref(value: unknown): string | null {
  const href = cleanText(value).trim();
  if (!href) return null;
  try {
    return ALLOWED_SCHEMES.has(new URL(href).protocol) ? href : null;
  } catch {
    return null; // not an absolute address (a relative path is not a user-supplied link)
  }
}

/**
 * @class SafeLink
 * @story US-SEC01-007
 * @subtask ST-SEC01-007-FE-01
 * @owasp A03 AC-SEC-PLT-14
 * In plain words: renders an anchor for an allowed address; anything else is printed as plain text.
 */
export function SafeLink({ href, children, max }: SafeLinkProps) {
  const target = allowedHref(href);
  const label = cleanText(children ?? href, max);
  if (target === null) return <span data-testid="safe-link-text">{label}</span>;
  return (
    <a data-testid="safe-link" href={target} rel="noopener noreferrer nofollow">
      {label}
    </a>
  );
}

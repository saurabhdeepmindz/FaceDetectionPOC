/**
 * @file     src/lib/security-headers.ts
 * @module   Front-end shared pieces
 * @description
 *   The console header set for `next.config.ts` and the nonce content policy used by `src/proxy.ts` of the shell (EPIC-LGN-01).
 *   In plain words: one place for the security headers the console sends, so the console matches the API.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/lib/security-headers.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-021
 * @subtask  ST-SEC01-021-FE-01
 */

export interface HeaderPair {
  key: string;
  value: string;
}

const NONCE_PATTERN = /^[A-Za-z0-9+/_=-]{8,128}$/;
const ORIGIN_PATTERN = /^https?:\/\/[A-Za-z0-9.:-]+$/;

/**
 * @class buildSecurityHeaders
 * @story US-SEC01-021
 * @subtask ST-SEC01-021-FE-01
 * Step 1: the console header set of the LLD (section 6.5) that does not change per request.
 * The content policy is not here: it needs a nonce for each request (see buildCsp).
 */
export function buildSecurityHeaders(): HeaderPair[] {
  return [
    { key: 'X-Content-Type-Options', value: 'nosniff' },
    { key: 'X-Frame-Options', value: 'DENY' },
    { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
    { key: 'Strict-Transport-Security', value: 'max-age=31536000; includeSubDomains' },
    { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=()' },
  ];
}

/**
 * @function buildCsp
 * @story US-SEC01-021
 * The console content policy with a nonce on scripts and styles. Refuses a nonce or an API origin that is
 * not plain text, so a value can never add a directive.
 */
export function buildCsp(nonce: string, apiOrigin?: string): string {
  if (!NONCE_PATTERN.test(nonce)) {
    throw new Error('the content policy needs a plain nonce');
  }
  if (apiOrigin !== undefined && !ORIGIN_PATTERN.test(apiOrigin)) {
    throw new Error('the api origin is not a plain origin');
  }
  const connect = apiOrigin ? `'self' ${apiOrigin}` : "'self'";
  return [
    "default-src 'self'",
    `script-src 'self' 'nonce-${nonce}'`,
    `style-src 'self' 'nonce-${nonce}'`,
    "img-src 'self' data:",
    `connect-src ${connect}`,
    "object-src 'none'",
    "frame-ancestors 'none'",
    "base-uri 'self'",
    "form-action 'self'",
  ].join('; ');
}

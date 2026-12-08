/**
 * @file     src/lib/security-headers.test.ts
 * @module   Front-end shared pieces
 * @description
 *   Vitest unit test of the console header set and the nonce content policy.
 *   In plain words: the console sends the project's security headers, and the content policy only accepts a plain nonce.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-021
 * @subtask  ST-SEC01-021-FE-01
 */
import { describe, expect, it } from 'vitest';

import { buildCsp, buildSecurityHeaders } from './security-headers';

function headerMap(): Record<string, string> {
  return Object.fromEntries(buildSecurityHeaders().map((h) => [h.key, h.value]));
}

describe('buildSecurityHeaders', () => {
  it('returns the console header set of the LLD (AC-SEC01-021-02)', () => {
    const headers = headerMap();
    expect(headers['X-Content-Type-Options']).toBe('nosniff');
    expect(headers['X-Frame-Options']).toBe('DENY');
    expect(headers['Referrer-Policy']).toBe('strict-origin-when-cross-origin');
    expect(headers['Strict-Transport-Security']).toBe('max-age=31536000; includeSubDomains');
    expect(headers['Permissions-Policy']).toBe('camera=(), microphone=(), geolocation=()');
  });

  it('does not carry the content policy, which needs a nonce per request', () => {
    expect(headerMap()['Content-Security-Policy']).toBeUndefined();
  });

  it('returns key and value text only, with no line break', () => {
    for (const { key, value } of buildSecurityHeaders()) {
      expect(`${key}${value}`).not.toMatch(/[\r\n]/);
    }
  });
});

describe('buildCsp', () => {
  it('puts the nonce on scripts and styles and closes everything else (AC-SEC01-021-02)', () => {
    const csp = buildCsp('abcdEFGH1234');
    expect(csp).toContain("default-src 'self'");
    expect(csp).toContain("script-src 'self' 'nonce-abcdEFGH1234'");
    expect(csp).toContain("style-src 'self' 'nonce-abcdEFGH1234'");
    expect(csp).toContain("object-src 'none'");
    expect(csp).toContain("frame-ancestors 'none'");
    expect(csp).toContain("form-action 'self'");
    expect(csp).not.toContain('unsafe-inline');
    expect(csp).not.toContain('unsafe-eval');
  });

  it('adds the API origin to connect-src when given', () => {
    expect(buildCsp('abcdEFGH1234', 'https://api.example')).toContain("connect-src 'self' https://api.example;");
    expect(buildCsp('abcdEFGH1234')).toContain("connect-src 'self';");
  });

  it.each(['', 'short', "abc'; script-src *", 'has space1234', 'new\nline1234'])('refuses the nonce %j', (nonce) => {
    expect(() => buildCsp(nonce)).toThrow(/nonce/);
  });

  it.each(['http://a.example/path', "https://a.example; script-src *", 'javascript:alert(1)', 'a.example'])(
    'refuses the API origin %j',
    (origin) => {
      expect(() => buildCsp('abcdEFGH1234', origin)).toThrow(/origin/);
    },
  );
});

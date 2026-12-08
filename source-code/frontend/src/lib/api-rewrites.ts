/**
 * @file     src/lib/api-rewrites.ts
 * @module   Front-end shared pieces
 * @description
 *   Passes the console's API calls to the API origin.
 *   In plain words: `buildApiRewrites(origin)` sends every `/admin/v1/*` call to the API server, so the browser talks to one address and the sign-in cookies stay on one site; an origin that is not a plain http or https address (no path, no login part) is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/lib/api-rewrites.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-14
 * @contract C-LGN01-01
 * @owasp   A05 AC-SEC-PLT-29
 */
const API_PATH = '/admin/v1';

export interface ApiRewrite {
  source: string;
  destination: string;
}

/** The API origin as plain `scheme://host[:port]`, or an error. */
export function checkedOrigin(origin: string): string {
  let url: URL;
  try {
    url = new URL(origin);
  } catch {
    throw new Error('The API origin is not an address.');
  }
  const plain = (url.protocol === 'http:' || url.protocol === 'https:') && url.pathname === '/' && !url.search && !url.hash && !url.username && !url.password;
  if (!plain) throw new Error('The API origin must be a plain http or https address with no path or login part.');
  return url.origin;
}

/** The rewrite that sends `/admin/v1/*` to the API origin. */
export function buildApiRewrites(origin: string): ApiRewrite[] {
  return [{ source: `${API_PATH}/:path*`, destination: `${checkedOrigin(origin)}${API_PATH}/:path*` }];
}

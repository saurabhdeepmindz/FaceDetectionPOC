/**
 * @file     src/proxy.ts
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: tells public pages from console pages; console pages are never stored or framed. The server refuses a call without a session anyway.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/proxy.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-13, ST-LGN01-021-FE-03
 * @contract C-LGN01-02
 */
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

import { ROUTES, isPublicRoute } from './constants/addressMap';

/** True only for an exact public address. */
export function isPublicPath(path: unknown): boolean {
  return isPublicRoute(path);
}

const RETURN_MAX = 200;
const RETURN_PATH = /^\/(?!\/)[A-Za-z0-9/_.~-]*$/;

/**
 * @class proxy
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-03
 * @owasp A01 AC-SEC-LGN-01-04
 * In plain words: `keepReturnPage(path)` gives the page to come back to after sign-in, or null. Only a console page of this site is kept (one
 * slash, plain characters, at most 200, not a public page); the server decides again whether the role may open it.
 */
export function keepReturnPage(path: unknown): string | null {
  if (typeof path !== 'string' || path.length > RETURN_MAX || !RETURN_PATH.test(path) || isPublicPath(path)) return null;
  return path;
}

/** The sign-in address for a person who was on `path`: with the page to return to when it can be kept. */
export function loginAddressFor(path: unknown): string {
  const keep = keepReturnPage(path);
  return keep === null ? ROUTES.login : `${ROUTES.login}?return_to=${encodeURIComponent(keep)}`;
}

/**
 * @class proxy
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-13
 * @owasp A01 AC-SEC-LGN-01-04
 * In plain words: a public page passes as it is; any other page gets `no-store` and `X-Frame-Options: DENY`. The session cookies are kept to the
 * admin API paths, so a page address never sees them and this file cannot judge a session; the menu of a role shows only after the right code
 * and the server refuses every call without a session.
 */
export function proxy(request: NextRequest): NextResponse {
  const response = NextResponse.next();
  if (!isPublicPath(request.nextUrl.pathname)) {
    response.headers.set('Cache-Control', 'no-store');
    response.headers.set('X-Frame-Options', 'DENY');
  }
  return response;
}

export const config = { matcher: ['/((?!_next/static|_next/image|favicon.ico).*)'] };

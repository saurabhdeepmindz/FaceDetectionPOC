/**
 * @file     src/proxy.test.ts
 * @module   Sign-in
 * @description
 *   Tests of the proxy.
 *   In plain words: public pages pass; every other page is marked not to be stored.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-13
 */
import { NextRequest } from 'next/server';
import { describe, expect, it } from 'vitest';

import { isPublicPath, keepReturnPage, loginAddressFor, proxy } from './proxy';

const call = (path: string) => proxy(new NextRequest(`http://localhost${path}`));

describe('proxy', () => {
  it('knows the public paths only by exact match (TC-LGN01-015-J03)', () => {
    expect(isPublicPath('/login')).toBe(true);
    for (const p of ['/login/', '/Login', '/login?x=1', '/dashboard', '/platform/overview', '', undefined, null]) expect(isPublicPath(p)).toBe(false);
  });

  it('lets a public page through without a store ban (TC-LGN01-015-J03)', () => {
    const response = call('/login');
    expect(response.headers.get('x-middleware-next')).toBe('1');
    expect(response.headers.get('cache-control')).toBeNull();
  });

  it('marks a console page as never stored and never framed (TC-LGN01-015-E03)', () => {
    const response = call('/dashboard');
    expect(response.headers.get('cache-control')).toBe('no-store');
    expect(response.headers.get('x-frame-options')).toBe('DENY');
  });

  it('gives nothing about a session: the session cookie is not visible to a page address, so the server decides (TC-LGN01-015-S01)', () => {
    const response = call('/platform/overview');
    expect(response.status).toBe(200);
    expect(response.headers.get('location')).toBeNull();
  });

  it('keeps a console page as the page to return to (TC-LGN01-021-J01)', () => {
    expect(keepReturnPage('/platform/tenants')).toBe('/platform/tenants');
    expect(loginAddressFor('/audit')).toBe('/login?return_to=%2Faudit');
  });

  it('keeps nothing else: other sites, public pages, odd characters, long values (TC-LGN01-021-E03, TC-LGN01-021-S01)', () => {
    const bad = ['https://evil.example', '//evil.example', '/\\evil', '/a b', '/a?x=1', '/a#b', '/login', '/set-password', 'dashboard', '', '/' + 'a'.repeat(200), 7, null, undefined, '/a%2F..'];
    for (const v of bad) expect(keepReturnPage(v)).toBeNull();
    for (const v of bad) expect(loginAddressFor(v)).toBe('/login');
  });
});

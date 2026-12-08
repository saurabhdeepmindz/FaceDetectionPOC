/**
 * @file     src/lib/api-rewrites.test.ts
 * @module   Front-end shared pieces
 * @description
 *   Tests of the API rewrite.
 *   In plain words: the rewrite sends the API calls to the origin and refuses an origin with a path or a login part.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-14
 */
import { describe, expect, it } from 'vitest';

import { buildApiRewrites, checkedOrigin } from './api-rewrites';

describe('api rewrites', () => {
  it('sends every /admin/v1 call to the API origin (TC-LGN01-021-J01)', () => {
    expect(buildApiRewrites('http://127.0.0.1:8000')).toEqual([{ source: '/admin/v1/:path*', destination: 'http://127.0.0.1:8000/admin/v1/:path*' }]);
  });

  it('keeps a secure origin and drops a trailing slash (TC-LGN01-021-J01)', () => {
    expect(checkedOrigin('https://api.example.org/')).toBe('https://api.example.org');
  });

  it.each(['', 'not an address', 'ftp://host', 'http://host/path', 'http://user:pw@host', 'http://host/?x=1', 'http://host/#a'])('refuses %j (TC-LGN01-021-E01)', (bad) => {
    expect(() => checkedOrigin(bad)).toThrow();
  });
});

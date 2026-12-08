/**
 * @file     src/constants/addressMap.test.ts
 * @module   Front-end shared pieces
 * @description
 *   Tests of ROUTES.
 *   In plain words: names, public list, and the landing pages equal the server's.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-03
 */
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

import { isPublicRoute, PUBLIC_ROUTES, ROUTES } from './addressMap';

describe('ROUTES', () => {
  it('names every sign-in page and starts each address with one slash (TC-LGN01-015-J03)', () => {
    for (const path of Object.values(ROUTES)) expect(path).toMatch(/^\/[a-z-]+(\/[a-z-]+)?$/);
    expect(ROUTES.login).toBe('/login');
  });

  it('has no address twice (TC-LGN01-015-J03)', () => {
    const all = Object.values(ROUTES);
    expect(new Set(all).size).toBe(all.length);
  });

  it('keeps the public list to the sign-in group and exact matches only (TC-LGN01-015-E03)', () => {
    expect(PUBLIC_ROUTES).not.toContain(ROUTES.platformOverview);
    expect(PUBLIC_ROUTES).not.toContain(ROUTES.tenantDashboard);
    expect(isPublicRoute('/login')).toBe(true);
    for (const bad of ['/login/', '/Login', '/login?x=1', '/dashboard', '', undefined, 7, null]) expect(isPublicRoute(bad)).toBe(false);
  });

  it('uses the same landing pages as the server (TC-LGN01-015-E03)', () => {
    const server = readFileSync('../backend/config/console_routes.py', 'utf8');
    expect(server).toContain(`"${ROUTES.platformOverview}"`);
    expect(server).toContain(`"${ROUTES.tenantDashboard}"`);
  });
});

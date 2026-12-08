/**
 * @file     src/features/auth/utils/authDoor.test.ts
 * @module   Sign-in
 * @description
 *   Tests of the auth feature door.
 *   In plain words: what other parts may import.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-22
 */
import { describe, expect, it } from 'vitest';

import * as door from '../index';

describe('features/auth door', () => {
  it('gives the sign-in route and the types it is used with (TC-LGN01-015-J01)', () => {
    expect(typeof door.LoginRoute).toBe('function');
    expect(Array.isArray([...door.AUTH_ROLES])).toBe(true);
  });

  it('keeps the pieces of the page behind the door (TC-LGN01-015-E01)', () => {
    expect(Object.keys(door).sort()).toEqual(['AUTH_ROLES', 'AUTH_TEXT', 'LoginRoute', 'isAuthRole', 'useCurrentRole']);
  });
});

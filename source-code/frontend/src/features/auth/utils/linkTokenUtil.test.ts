/**
 * @file     src/features/auth/utils/linkTokenUtil.test.ts
 * @module   Sign-in
 * @description
 *   Tests of the link value reader.
 *   In plain words: the value leaves the address at once and an odd value is refused.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-08
 */
import { describe, expect, it, vi } from 'vitest';

import { takeLinkToken } from './linkTokenUtil';

const GOOD = 'A'.repeat(43);

function address(search: string) {
  const replaceState = vi.fn();
  return { win: { location: { search, pathname: '/set-password', hash: '' }, history: { replaceState } }, replaceState };
}

describe('takeLinkToken', () => {
  it('returns the value and rewrites the address without it (TC-LGN01-018-J01)', () => {
    const { win, replaceState } = address(`?token=${GOOD}`);
    expect(takeLinkToken(win)).toBe(GOOD);
    expect(replaceState).toHaveBeenCalledWith(null, '', '/set-password');
  });

  it('gives null for a missing value and leaves the address alone (TC-LGN01-018-E01)', () => {
    const { win, replaceState } = address('');
    expect(takeLinkToken(win)).toBeNull();
    expect(replaceState).not.toHaveBeenCalled();
  });

  it.each(['short', 'a b', '%3Cscript%3E', 'A'.repeat(201), ''])('refuses the odd value %j and still clears the address (TC-LGN01-018-E01)', (odd) => {
    const { win, replaceState } = address(`?token=${odd}`);
    expect(takeLinkToken(win)).toBeNull();
    expect(replaceState).toHaveBeenCalledTimes(1);
  });

  it('keeps nothing readable in the address after the call (TC-LGN01-018-S01)', () => {
    const { win, replaceState } = address(`?token=${GOOD}&x=1`);
    takeLinkToken(win);
    expect(String(replaceState.mock.calls[0][2])).not.toContain(GOOD);
  });
});

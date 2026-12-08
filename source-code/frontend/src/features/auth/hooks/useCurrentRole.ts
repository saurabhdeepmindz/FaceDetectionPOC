/**
 * @file     src/features/auth/hooks/useCurrentRole.ts
 * @module   Session
 * @description
 *   Asks the server who is signed in after a page load.
 *   In plain words: when the screen state holds no role (a reload empties it), one call to GET /admin/v1/auth/me fills it; a refused call clears it and says the session ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useCurrentRole.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-09
 * @contract C-LGN01-10
 */
import { useEffect, useState } from 'react';

import { CONSOLE_HEADER } from '../../../lib/api-client';
import { sessionStore } from '../../../store/sessionStore';
import { isAuthRole } from '../types/auth.types';

export const ME_PATH = '/admin/v1/auth/me';

export interface MeAnswer {
  status: number;
  body: unknown;
}
export type MeRequest = (path: string) => Promise<MeAnswer>;

export type CurrentRoleState = 'known' | 'checking' | 'ended' | 'unknown';

/** The call: same site, cookies included, nothing kept; status 0 means the server was not reached. */
export const getMe: MeRequest = async (path) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', cache: 'no-store', headers: { Accept: 'application/json', [CONSOLE_HEADER]: '1' } });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

/** The role of a clear 200 answer, otherwise null. */
export function readRole(answer: MeAnswer) {
  const role = answer.status === 200 && typeof answer.body === 'object' && answer.body !== null ? (answer.body as Record<string, unknown>).role : undefined;
  return isAuthRole(role) ? role : null;
}

/**
 * @class useCurrentRole
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-09
 * @contract C-LGN01-10
 * In plain words: `state` is `known` when the screen state already holds a role (nothing is asked), otherwise `checking` while the one call runs, then `known` (the role is
 * stored, only the role), `ended` (the server says there is no session; the stored role is cleared) or `unknown` (the server could not be reached or answered something
 * else; the page carries on and the server still decides every action).
 */
export function useCurrentRole(request: MeRequest = getMe): CurrentRoleState {
  const [state, setState] = useState<CurrentRoleState>(() => (sessionStore.get() ? 'known' : 'checking'));
  useEffect(() => {
    if (sessionStore.get()) return;
    let live = true;
    void request(ME_PATH).then((answer) => {
      if (!live) return;
      const role = readRole(answer);
      if (role) {
        sessionStore.set({ role });
        setState('known');
      } else if (answer.status === 401) {
        sessionStore.clear();
        setState('ended');
      } else {
        setState('unknown');
      }
    });
    return () => {
      live = false;
    };
  }, [request]);
  return state;
}

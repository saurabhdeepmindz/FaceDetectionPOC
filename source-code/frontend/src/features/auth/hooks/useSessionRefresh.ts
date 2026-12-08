/**
 * @file     src/features/auth/hooks/useSessionRefresh.ts
 * @module   Session
 * @description
 *   Signed-out administrator sees the Session ended page and returns to the same page.
 *   In plain words: renews the session every few minutes, but only for a person who has been active, so the idle limit of the server still works; the console shells call start and stop.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useSessionRefresh.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-04
 * @contract C-LGN01-04
 */
import { useCallback, useEffect, useRef } from 'react';

import { REFRESH_EVERY_MS } from '../constants/auth.constants';

const ACTIVITY = ['pointerdown', 'keydown', 'scroll', 'touchstart'] as const;

export interface SessionRefreshOptions {
  /** One renewal call; true when the server renewed the session. */
  refresh: () => Promise<boolean>;
  /** Called once when the server refuses a renewal: the session is over. */
  onEnded: () => void;
  everyMs?: number;
}

/**
 * @class useSessionRefresh
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-04
 * @contract C-LGN01-04
 * In plain words: `start()` begins a timer; at each tick the session is renewed only if a click, key, scroll or touch happened since the last tick.
 * `stop()` (and unmounting) ends the timer. A refused renewal calls `onEnded` once and stops.
 */
export function useSessionRefresh({ refresh, onEnded, everyMs = REFRESH_EVERY_MS }: SessionRefreshOptions) {
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);
  const active = useRef(false);
  const mark = useRef(() => {
    active.current = true;
  });
  const latest = useRef({ refresh, onEnded });
  latest.current = { refresh, onEnded };

  const stop = useCallback(() => {
    if (timer.current !== null) clearInterval(timer.current);
    timer.current = null;
    for (const name of ACTIVITY) window.removeEventListener(name, mark.current);
  }, []);

  const start = useCallback(() => {
    if (timer.current !== null) return;
    active.current = false;
    for (const name of ACTIVITY) window.addEventListener(name, mark.current, { passive: true });
    timer.current = setInterval(() => {
      if (!active.current) return;
      active.current = false;
      void latest.current.refresh().then((ok) => {
        if (ok) return;
        stop();
        latest.current.onEnded();
      });
    }, everyMs);
  }, [everyMs, stop]);

  useEffect(() => stop, [stop]);
  return { start, stop };
}

/**
 * @file     src/features/tenants/hooks/usePlatformOverview.ts
 * @module   Platform overview
 * @description
 *   usePlatformOverview: reads the overview.
 *   In plain words: reads once, again on retry; the newest answer only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-006, US-PLT03-007, US-PLT03-008
 * @subtask  ST-PLT03-006-FE-10
 * @contract C-PLT03-03
 */
import { useCallback, useEffect, useState } from 'react';

import { overviewService } from '../services/overview.service';
import type { OverviewService } from '../services/overview.service';
import type { PlatformOverview } from '../types/overview.types';

export type OverviewState = { kind: 'loading' } | { kind: 'ready'; overview: PlatformOverview } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };

/**
 * @class usePlatformOverview
 * @story US-PLT03-006
 * @subtask ST-PLT03-006-FE-10
 * @contract C-PLT03-03
 * @owasp A01
 * In plain words: `state` is loading, ready with the figures, or the reason it could not be read; `retry` reads again.
 */
export function usePlatformOverview(service: Pick<OverviewService, 'read'> = overviewService) {
  const [state, setState] = useState<OverviewState>({ kind: 'loading' });
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    service
      .read()
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', overview: r.overview });
        else setState({ kind: r.kind });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, attempt]);
  const retry = useCallback(() => setAttempt((n) => n + 1), []);
  return { state, retry };
}

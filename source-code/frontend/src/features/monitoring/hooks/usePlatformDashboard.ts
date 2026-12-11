/**
 * @file     src/features/monitoring/hooks/usePlatformDashboard.ts
 * @module   Platform dashboard
 * @description
 *   Loads the platform dashboard for a filter.
 *   In plain words: loads the summary and the series together when the page opens and when Apply is pressed; the newest answer wins.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-02
 * @contract C-PLT03-20
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { PlatformDashboardService } from '../services/platformDashboard.service';
import type { PlatformFilter, PlatformSeries, PlatformSummary } from '../types/platformDashboard.types';
import { EMPTY_PLATFORM_FILTER } from '../types/platformDashboard.types';

export type PlatformDashboardState =
  | { kind: 'loading' }
  | { kind: 'ready'; summary: PlatformSummary; series: PlatformSeries }
  | { kind: 'invalid' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

export interface PlatformDashboardApi {
  state: PlatformDashboardState;
  filter: PlatformFilter;
  setFilter: (next: PlatformFilter) => void;
  apply: () => void;
  clear: () => void;
}

/**
 * @class usePlatformDashboard
 * @story US-PLT03-020, US-PLT03-021
 * @subtask ST-PLT03-020-FE-02
 * @contract C-PLT03-20
 */
export function usePlatformDashboard(service: Pick<PlatformDashboardService, 'summary' | 'series'> = new PlatformDashboardService()): PlatformDashboardApi {
  const [filter, setFilter] = useState<PlatformFilter>(EMPTY_PLATFORM_FILTER);
  const [state, setState] = useState<PlatformDashboardState>({ kind: 'loading' });
  const latest = useRef(0);
  const svc = useRef(service);

  const load = useCallback(async (use: PlatformFilter) => {
    const mine = ++latest.current;
    setState({ kind: 'loading' });
    const [s, g] = await Promise.all([svc.current.summary(use), svc.current.series(use)]);
    if (mine !== latest.current) return;
    if (s.kind === 'ok' && g.kind === 'ok') setState({ kind: 'ready', summary: s.summary, series: g.series });
    else setState({ kind: s.kind === 'ok' ? (g.kind === 'ok' ? 'failed' : g.kind) : s.kind });
  }, []);

  useEffect(() => {
    void load(EMPTY_PLATFORM_FILTER);
  }, [load]);

  return {
    state, filter, setFilter,
    apply: () => void load(filter),
    clear: () => {
      setFilter(EMPTY_PLATFORM_FILTER);
      void load(EMPTY_PLATFORM_FILTER);
    },
  };
}

/**
 * @file     src/features/monitoring/hooks/useDashboard.ts
 * @module   Tenant dashboard
 * @description
 *   useDashboard: the filters, the figures and series shown and the export of a panel.
 *   In plain words: reads the figures and the series together when the filters are applied, keeps the newest answer only and runs one export at a time.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-008, US-TEN01-009, US-TEN01-010, US-TEN01-013
 * @subtask  ST-TEN01-008-FE-03
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { kpisService } from '../services/kpis.service';
import type { KpisService } from '../services/kpis.service';
import { EMPTY_KPI_FILTER } from '../types/kpis.types';
import type { KpiFilter, KpiSeries, KpiSummary, PanelMetric } from '../types/kpis.types';

export type DashboardState = { kind: 'loading' } | { kind: 'ready'; summary: KpiSummary; series: KpiSeries } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'invalid' } | { kind: 'failed' };
export type PanelNote = { kind: 'busy' | 'ok'; metric: PanelMetric } | { kind: 'error'; metric: PanelMetric; error: string };

type Service = Pick<KpisService, 'summary' | 'series' | 'exportCsv'>;

/**
 * @class useDashboard
 * @story US-TEN01-008, US-TEN01-009, US-TEN01-010, US-TEN01-013
 * @subtask ST-TEN01-008-FE-03
 * @contract C-TEN01-03, C-TEN01-04, C-TEN01-05
 * @owasp A01
 * In plain words: `apply` reads again with the typed filters; `refresh` reads again with the applied ones; `exportPanel` hands the CSV of one panel to `save`.
 */
export function useDashboard(save: (text: string, filename: string) => void, service: Service = kpisService) {
  const [draft, setDraft] = useState<KpiFilter>(EMPTY_KPI_FILTER);
  const [applied, setApplied] = useState<KpiFilter>(EMPTY_KPI_FILTER);
  const [state, setState] = useState<DashboardState>({ kind: 'loading' });
  const [note, setNote] = useState<PanelNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const [autoEvery, setAutoEvery] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    Promise.all([service.summary(applied), service.series(applied)])
      .then(([a, b]) => {
        if (!live) return;
        if (a.kind === 'ok' && b.kind === 'ok') setState({ kind: 'ready', summary: a.summary, series: b.series });
        else {
          const bad = a.kind !== 'ok' ? a : b;
          setState({ kind: bad.kind === 'ok' || bad.kind === 'rate_limited' ? 'failed' : bad.kind });
        }
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, applied, attempt]);

  // Automatic refresh: reads again quietly (the page stays as it is, no "loading"), skips while the tab is hidden,
  // and keeps the last good figures when a quiet read fails.
  useEffect(() => {
    if (autoEvery <= 0 || state.kind !== 'ready') return undefined;
    let live = true;
    const id = setInterval(() => {
      if (typeof document !== 'undefined' && document.hidden) return;
      Promise.all([service.summary(applied), service.series(applied)])
        .then(([a, b]) => {
          if (!live) return;
          if (a.kind === 'ok' && b.kind === 'ok') setState({ kind: 'ready', summary: a.summary, series: b.series });
          else if (a.kind === 'session_ended' || b.kind === 'session_ended') setState({ kind: 'session_ended' });
        })
        .catch(() => undefined);
    }, autoEvery * 1000);
    return () => {
      live = false;
      clearInterval(id);
    };
  }, [autoEvery, applied, service, state.kind]);

  const apply = useCallback(() => {
    setNote(null);
    setApplied({ ...draft });
    setAttempt((n) => n + 1);
  }, [draft]);
  const clear = useCallback(() => {
    setNote(null);
    setDraft(EMPTY_KPI_FILTER);
    setApplied(EMPTY_KPI_FILTER);
    setAttempt((n) => n + 1);
  }, []);
  const refresh = useCallback(() => setAttempt((n) => n + 1), []);

  const exportPanel = useCallback(
    async (metric: PanelMetric): Promise<void> => {
      if (busy.current || state.kind !== 'ready') return;
      busy.current = true;
      setNote({ kind: 'busy', metric });
      try {
        const r = await service.exportCsv(metric, applied);
        if (r.kind === 'ok') {
          save(r.text, r.filename);
          setNote({ kind: 'ok', metric });
        } else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else setNote({ kind: 'error', metric, error: r.kind });
      } catch {
        setNote({ kind: 'error', metric, error: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, applied, state.kind, save],
  );

  return { state, draft, setDraft, apply, clear, refresh, autoEvery, setAutoEvery, note, exportPanel };
}

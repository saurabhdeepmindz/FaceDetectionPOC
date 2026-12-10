/**
 * @file     src/features/usage/hooks/usePlatformUsage.ts
 * @module   Platform usage
 * @description
 *   usePlatformUsage: the period and tenant shown and the export.
 *   In plain words: reads the report for the filter, keeps the newest answer only, and runs one export at a time.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-009, US-PLT03-010, US-PLT03-011
 * @subtask  ST-PLT03-009-FE-07
 * @contract C-PLT03-01, C-PLT03-02
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { usageService } from '../services/usage.service';
import type { PlatformFilter, UsageService } from '../services/usage.service';
import type { PlatformUsageReport } from '../types/usage.types';
import type { ExportNote } from './useUsage';

export type PlatformUsageState =
  | { kind: 'loading' }
  | { kind: 'ready'; report: PlatformUsageReport }
  | { kind: 'invalid' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

type Service = Pick<UsageService, 'platformReport' | 'exportPlatformCsv'>;

/**
 * @class usePlatformUsage
 * @story US-PLT03-009, US-PLT03-011
 * @subtask ST-PLT03-009-FE-07
 * @contract C-PLT03-01, C-PLT03-02
 * @owasp A01
 * In plain words: `change(filter)` reads another period or tenant and tells the address; `exportNow` hands the CSV of the filter shown to `save`.
 */
export function usePlatformUsage(save: (text: string, filename: string) => void, initial: PlatformFilter = {}, onFilter?: (f: PlatformFilter) => void, service: Service = usageService) {
  const [filter, setFilter] = useState<PlatformFilter>(initial);
  const [state, setState] = useState<PlatformUsageState>({ kind: 'loading' });
  const [note, setNote] = useState<ExportNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    service
      .platformReport(filter)
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', report: r.report });
        else if (r.kind === 'invalid' || r.kind === 'forbidden' || r.kind === 'session_ended') setState({ kind: r.kind });
        else setState({ kind: 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, filter, attempt]);

  const change = useCallback(
    (next: PlatformFilter) => {
      setNote(null);
      setFilter(next);
      onFilter?.(next);
    },
    [onFilter],
  );
  const retry = useCallback(() => setAttempt((n) => n + 1), []);

  const exportNow = useCallback(async (): Promise<void> => {
    if (busy.current || state.kind !== 'ready') return;
    busy.current = true;
    setNote({ kind: 'busy' });
    try {
      const r = await service.exportPlatformCsv({ from: state.report.from, to: state.report.to, tenant: filter.tenant });
      if (r.kind === 'ok') {
        save(r.text, r.filename);
        setNote({ kind: 'ok' });
      } else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
      else setNote({ kind: 'error', error: r.kind });
    } catch {
      setNote({ kind: 'error', error: 'failed' });
    } finally {
      busy.current = false;
    }
  }, [service, state, filter.tenant, save]);

  return { filter, state, note, change, retry, exportNow };
}

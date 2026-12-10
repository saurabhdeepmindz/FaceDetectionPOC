/**
 * @file     src/features/usage/hooks/useUsage.ts
 * @module   Tenant usage
 * @description
 *   useUsage: the month shown and the export.
 *   In plain words: reads the month the person chose, keeps the newest answer only, and runs one export at a time.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-03
 * @contract C-TEN08-01, C-TEN08-02
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { usageService } from '../services/usage.service';
import type { UsageService } from '../services/usage.service';
import type { UsageReport } from '../types/usage.types';

export type UsageState = { kind: 'loading' } | { kind: 'ready'; report: UsageReport } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type ExportNote = { kind: 'busy' } | { kind: 'ok' } | { kind: 'error'; error: string };

type Service = Pick<UsageService, 'report' | 'exportCsv'>;

/**
 * @class useUsage
 * @story US-TEN08-001, US-TEN08-002
 * @subtask ST-TEN08-001-FE-03
 * @contract C-TEN08-01, C-TEN08-02
 * @owasp A01
 * In plain words: `choose(month)` reads another month; `exportMonth` asks for the CSV of the days now shown and hands it to `save`.
 */
export function useUsage(save: (text: string, filename: string) => void, service: Service = usageService) {
  const [state, setState] = useState<UsageState>({ kind: 'loading' });
  const [month, setMonth] = useState<string | undefined>(undefined);
  const [current, setCurrent] = useState<string | null>(null);
  const [note, setNote] = useState<ExportNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    service
      .report(month)
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') {
          setState({ kind: 'ready', report: r.report });
          setCurrent((c) => c ?? (month === undefined ? r.report.month : c));
        } else if (r.kind === 'forbidden' || r.kind === 'session_ended') setState({ kind: r.kind });
        else setState({ kind: 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, month, attempt]);

  const choose = useCallback((value: string) => {
    setNote(null);
    setMonth(value);
  }, []);
  const retry = useCallback(() => setAttempt((n) => n + 1), []);

  const exportMonth = useCallback(async (): Promise<void> => {
    if (busy.current || state.kind !== 'ready' || state.report.days.length === 0) return;
    busy.current = true;
    setNote({ kind: 'busy' });
    try {
      const days = state.report.days;
      const r = await service.exportCsv(days[days.length - 1].day, days[0].day);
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
  }, [service, state, save]);

  return { state, current, selected: month ?? current, note, choose, retry, exportMonth };
}

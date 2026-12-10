/**
 * @file     src/features/parameters/hooks/useParameterHistory.ts
 * @module   Tenant parameters
 * @description
 *   The state of the Parameter History page.
 *   In plain words: reads one page of the history for the filter, adds the next page on request and exports the same filter as a CSV.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-008, US-PLT05-009
 * @subtask  ST-PLT05-008-FE-01
 * @contract C-PLT05-07, C-PLT05-08
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { parametersService } from '../services/parameters.service';
import type { ParametersService } from '../services/parameters.service';
import type { HistoryFilter, RequestView } from '../types/parameters.types';

export type HistoryState = { kind: 'loading' } | { kind: 'ready'; items: RequestView[]; next: number | null } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type ExportNote = { kind: 'busy' } | { kind: 'ok' } | { kind: 'error'; error: string };
type Service = Pick<ParametersService, 'history' | 'exportHistory'>;

const DAY = /^\d{4}-\d{2}-\d{2}$/;
const ID = /^[0-9a-fA-F-]{36}$/;

/** True when every typed filter is empty or in the expected form. */
export function filterOk(f: HistoryFilter): boolean {
  return (!f.from || DAY.test(f.from)) && (!f.to || DAY.test(f.to)) && (!f.tenant || ID.test(f.tenant));
}

/**
 * @class useParameterHistory
 * @story US-PLT05-008, US-PLT05-009
 * @subtask ST-PLT05-008-FE-01
 * @contract C-PLT05-07, C-PLT05-08
 * @owasp A01 A03
 * In plain words: `apply` reads the first page for a filter that is in the expected form; `more` adds the next page; `exportCsv` hands the file of the same filter to `save`, one at a time.
 */
export function useParameterHistory(save: (text: string, filename: string) => void, service: Service = parametersService) {
  const [filter, setFilter] = useState<HistoryFilter>({});
  const [state, setState] = useState<HistoryState>({ kind: 'loading' });
  const [note, setNote] = useState<ExportNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    service
      .history(filter)
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', items: r.data.items, next: r.data.next_before });
        else setState({ kind: r.kind === 'forbidden' || r.kind === 'session_ended' ? r.kind : 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, filter, attempt]);

  const apply = useCallback((next: HistoryFilter): boolean => {
    if (!filterOk(next)) return false;
    setNote(null);
    setState({ kind: 'loading' });
    setFilter(next);
    return true;
  }, []);
  const retry = useCallback(() => {
    setState({ kind: 'loading' });
    setAttempt((n) => n + 1);
  }, []);

  const more = useCallback(async (): Promise<void> => {
    if (busy.current || state.kind !== 'ready' || state.next === null) return;
    busy.current = true;
    try {
      const r = await service.history(filter, state.next);
      if (r.kind === 'ok') setState({ kind: 'ready', items: [...state.items, ...r.data.items], next: r.data.next_before });
      else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
    } finally {
      busy.current = false;
    }
  }, [service, filter, state]);

  const exportCsv = useCallback(async (): Promise<void> => {
    if (busy.current) return;
    busy.current = true;
    setNote({ kind: 'busy' });
    try {
      const r = await service.exportHistory(filter);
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
  }, [service, filter, save]);

  return { filter, state, note, apply, retry, more, exportCsv };
}

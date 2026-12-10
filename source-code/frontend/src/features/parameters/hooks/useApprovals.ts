/**
 * @file     src/features/parameters/hooks/useApprovals.ts
 * @module   Tenant parameters
 * @description
 *   The state of the Parameter Approvals page.
 *   In plain words: reads a list of requests by state, approves or rejects one at a time and shows the result on that row.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-006, US-PLT05-007
 * @subtask  ST-PLT05-006-FE-01
 * @contract C-PLT05-05, C-PLT05-06
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { parametersService } from '../services/parameters.service';
import type { ParametersService } from '../services/parameters.service';
import type { RequestsAnswer } from '../types/parameters.types';

export type ApprovalsState = { kind: 'loading' } | { kind: 'ready'; data: RequestsAnswer } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type RowNote = { kind: 'working' } | { kind: 'approved' } | { kind: 'rejected' } | { kind: 'error'; error: string };
type Service = Pick<ParametersService, 'queue' | 'approve' | 'reject'>;

/**
 * @class useApprovals
 * @story US-PLT05-006, US-PLT05-007
 * @subtask ST-PLT05-006-FE-01
 * @contract C-PLT05-05, C-PLT05-06
 * @owasp A01
 * In plain words: `choose` changes the list shown; `decide` sends one decision and marks the row; a second decision at the same moment is ignored.
 */
export function useApprovals(service: Service = parametersService) {
  const [filter, setFilter] = useState('waiting');
  const [state, setState] = useState<ApprovalsState>({ kind: 'loading' });
  const [rows, setRows] = useState<Record<number, RowNote>>({});
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    service
      .queue(filter)
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', data: r.data });
        else setState({ kind: r.kind === 'forbidden' || r.kind === 'session_ended' ? r.kind : 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, filter, attempt]);

  const choose = useCallback((next: string) => {
    setState({ kind: 'loading' });
    setRows({});
    setFilter(next);
  }, []);
  const retry = useCallback(() => {
    setState({ kind: 'loading' });
    setAttempt((n) => n + 1);
  }, []);

  const decide = useCallback(
    async (id: number, how: 'approve' | 'reject', text: string): Promise<void> => {
      if (busy.current) return;
      busy.current = true;
      setRows((r) => ({ ...r, [id]: { kind: 'working' } }));
      try {
        const r = how === 'approve' ? await service.approve(id, text) : await service.reject(id, text);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'ok') {
          setRows((all) => ({ ...all, [id]: { kind: how === 'approve' ? 'approved' : 'rejected' } }));
          setAttempt((n) => n + 1);
        } else setRows((all) => ({ ...all, [id]: { kind: 'error', error: r.kind } }));
      } catch {
        setRows((all) => ({ ...all, [id]: { kind: 'error', error: 'failed' } }));
      } finally {
        busy.current = false;
      }
    },
    [service],
  );

  return { filter, state, rows, choose, retry, decide };
}

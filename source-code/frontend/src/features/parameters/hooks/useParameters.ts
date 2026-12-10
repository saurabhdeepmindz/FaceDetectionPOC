/**
 * @file     src/features/parameters/hooks/useParameters.ts
 * @module   Tenant parameters
 * @description
 *   The state of the Parameters page.
 *   In plain words: reads the parameters, sends a request for one change, withdraws a waiting one and reads again after each step.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-005
 * @subtask  ST-PLT05-003-FE-03
 * @contract C-PLT05-03
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { parametersService } from '../services/parameters.service';
import type { ParametersService } from '../services/parameters.service';
import type { ParameterItem, ParametersAnswer } from '../types/parameters.types';

export type ParametersState = { kind: 'loading' } | { kind: 'ready'; data: ParametersAnswer } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type ParametersNote = { kind: 'ok'; key: string; what: 'sent' | 'withdrawn' } | { kind: 'error'; key: string; error: string } | { kind: 'busy'; key: string };
type Service = Pick<ParametersService, 'list' | 'ask' | 'withdraw' | 'dismiss'>;

export const REASON = { min: 3, max: 300 } as const;

/** The message under the value field, or null when the typed text may be sent. */
export function valueProblem(item: ParameterItem, text: string): 'notWhole' | 'outside' | 'unsafe' | 'same' | null {
  if (!/^-?\d{1,12}$/.test(text.trim())) return 'notWhole';
  const n = Number(text);
  if (n < item.min || n > item.max) return 'outside';
  if ((item.safe === 'down' && n > item.default) || (item.safe === 'up' && n < item.default)) return 'unsafe';
  return n === item.value ? 'same' : null;
}

/**
 * @class useParameters
 * @story US-PLT05-003, US-PLT05-004, US-PLT05-005
 * @subtask ST-PLT05-003-FE-03
 * @contract C-PLT05-03
 * @owasp A01
 * In plain words: one step at a time; after a step the page is read again so it shows what the server holds.
 */
export function useParameters(service: Service = parametersService) {
  const [state, setState] = useState<ParametersState>({ kind: 'loading' });
  const [note, setNote] = useState<ParametersNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    service
      .list()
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
  }, [service, attempt]);

  const reload = useCallback(() => setAttempt((n) => n + 1), []);
  const retry = useCallback(() => {
    setState({ kind: 'loading' });
    setAttempt((n) => n + 1);
  }, []);

  const step = useCallback(
    async (key: string, what: 'sent' | 'withdrawn', run: () => Promise<{ kind: string }>): Promise<boolean> => {
      if (busy.current) return false;
      busy.current = true;
      setNote({ kind: 'busy', key });
      try {
        const r = await run();
        if (r.kind === 'session_ended') {
          setState({ kind: 'session_ended' });
          return false;
        }
        if (r.kind === 'ok') setNote({ kind: 'ok', key, what });
        else setNote({ kind: 'error', key, error: r.kind });
        reload();
        return r.kind === 'ok';
      } catch {
        setNote({ kind: 'error', key, error: 'failed' });
        return false;
      } finally {
        busy.current = false;
      }
    },
    [reload],
  );

  const ask = useCallback((key: string, value: number, reason: string) => step(key, 'sent', () => service.ask(key, value, reason)), [step, service]);
  const withdraw = useCallback((key: string, id: number) => step(key, 'withdrawn', () => service.withdraw(id)), [step, service]);
  const dismiss = useCallback(
    async (id: number): Promise<boolean> => {
      try {
        const r = await service.dismiss(id);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else reload();
        return r.kind === 'ok';
      } catch {
        return false;
      }
    },
    [reload, service],
  );
  return { state, note, retry, ask, withdraw, dismiss };
}

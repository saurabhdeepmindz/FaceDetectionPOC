/**
 * @file     src/features/devices/hooks/useDevices.ts
 * @module   Device registry
 * @description
 *   The state of the Devices page.
 *   In plain words: reads the list, runs each action once at a time, keeps the pairing code in memory only until it is dismissed, and re-reads the list after a change.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-04
 * @contract C-API10-03
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { devicesService } from '../services/devices.service';
import type { DevicesService, IssuedResult, OneResult, Refusal } from '../services/devices.service';
import type { DevicesAnswer, IssuedCode } from '../types/devices.types';

export type DevicesState = { kind: 'loading' } | { kind: 'ready'; data: DevicesAnswer } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
type Service = Pick<DevicesService, 'list' | 'register' | 'rename' | 'revoke' | 'newCode' | 'setLimit'>;

/**
 * @class useDevices
 * @story US-API10-003
 * @subtask ST-API10-003-FE-04
 * @contract C-API10-03
 * @owasp A01 A02
 * In plain words: `issued` holds the pairing code of the last add or new code; `dismiss` forgets it. `problem` is the kind of the last refusal.
 */
export function useDevices(service: Service = devicesService) {
  const [state, setState] = useState<DevicesState>({ kind: 'loading' });
  const [issued, setIssued] = useState<IssuedCode | null>(null);
  const [problem, setProblem] = useState<Refusal['kind'] | null>(null);
  const [busy, setBusy] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const working = useRef(false);

  useEffect(() => {
    let live = true;
    service
      .list()
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', data: r.data });
        else if (r.kind === 'forbidden' || r.kind === 'session_ended') setState({ kind: r.kind });
        else setState({ kind: 'failed' });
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
    reload();
  }, [reload]);

  const act = useCallback(
    async (call: () => Promise<OneResult | IssuedResult>): Promise<boolean> => {
      if (working.current) return false;
      working.current = true;
      setBusy(true);
      setProblem(null);
      try {
        const r = await call();
        if (r.kind === 'ok') {
          if ('issued' in r) setIssued(r.issued);
          reload();
          return true;
        }
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else {
          setProblem(r.kind);
          if (r.kind === 'not_found') reload();
        }
        return false;
      } catch {
        setProblem('failed');
        return false;
      } finally {
        working.current = false;
        setBusy(false);
      }
    },
    [reload],
  );

  const add = useCallback((name: string, type: string) => act(() => service.register(name, type)), [act, service]);
  const rename = useCallback((id: string, name: string) => act(() => service.rename(id, name)), [act, service]);
  const revoke = useCallback((id: string) => act(() => service.revoke(id)), [act, service]);
  const setLimit = useCallback((id: string, limit: number | null) => act(() => service.setLimit(id, limit)), [act, service]);
  const newCode = useCallback((id: string) => act(() => service.newCode(id)), [act, service]);
  const dismiss = useCallback(() => setIssued(null), []);

  return { state, issued, problem, busy, add, rename, revoke, newCode, setLimit, dismiss, retry };
}

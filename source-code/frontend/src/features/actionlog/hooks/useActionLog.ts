/**
 * @file     src/features/actionlog/hooks/useActionLog.ts
 * @module   Platform action log
 * @description
 *   The state of the Action Log screen.
 *   In plain words: reads the first page for a filter that is in the expected form and adds the next page on request.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-01
 * @contract C-PLT04-07
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { actionLogService } from '../services/actionlog.service';
import type { ActionLogService } from '../services/actionlog.service';
import type { LogEntry, LogFilter } from '../types/actionlog.types';

export type LogState = { kind: 'loading' } | { kind: 'ready'; items: LogEntry[]; next: number | null } | { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
type Service = Pick<ActionLogService, 'read'>;
const DAY = /^\d{4}-\d{2}-\d{2}$/;

/** True when each typed date is empty or in the expected form, and the first is not after the last. */
export function filterOk(f: LogFilter): boolean {
  if ((f.from && !DAY.test(f.from)) || (f.to && !DAY.test(f.to))) return false;
  return !(f.from && f.to && f.from > f.to);
}

/**
 * @class useActionLog
 * @story US-PLT04-007
 * @subtask ST-PLT04-007-FE-03
 * @contract C-PLT04-07
 * @owasp A01
 * In plain words: `apply` refuses a badly typed filter without a call; `more` adds the next page after the rows already shown.
 */
export function useActionLog(service: Service = actionLogService) {
  const [filter, setFilter] = useState<LogFilter>({});
  const [state, setState] = useState<LogState>({ kind: 'loading' });
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    service
      .read(filter)
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', items: r.page.items, next: r.page.next_before });
        else setState({ kind: r.kind });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, filter, attempt]);

  const apply = useCallback((next: LogFilter): boolean => {
    if (!filterOk(next)) return false;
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
      const r = await service.read(filter, state.next);
      if (r.kind === 'ok') setState({ kind: 'ready', items: [...state.items, ...r.page.items], next: r.page.next_before });
      else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
    } catch {
      /* the rows already shown stay; the person can press the button again */
    } finally {
      busy.current = false;
    }
  }, [service, filter, state]);

  return { state, apply, retry, more };
}

/**
 * @file     src/features/employees/hooks/useEmployees.ts
 * @module   Employees
 * @description
 *   useEmployees: the search, the pages, the group choices, editing and the state change.
 *   In plain words: a new search starts again from the first page; Show more adds the next page; a saved row is replaced by the server's answer; one call per row at a time; a 401 ends the screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-03
 * @contract C-TEN02-01
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { employeesService } from '../services/employees.service';
import type { EmployeesService, ListParams } from '../services/employees.service';
import type { EmployeeRow, GroupChoice } from '../types/employees.types';

export type ListState = { kind: 'loading' } | { kind: 'ready'; items: EmployeeRow[]; next: string | null; more: boolean } | { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type RowOutcome = { kind: 'working' } | { kind: 'edited' } | { kind: 'activated' } | { kind: 'erased' } | { kind: 'deactivated' } | { kind: 'invalid' } | { kind: 'changed' } | { kind: 'id_in_group' } | { kind: 'invalid_transition' } | { kind: 'not_found' } | { kind: 'forbidden' } | { kind: 'failed' };

export const START: ListParams = { q: '', state: 'all', group: '', sort: 'employee_id', order: 'asc' };

/**
 * @class useEmployees
 * @story US-TEN02-005
 * @subtask ST-TEN02-005-FE-03
 * @contract C-TEN02-01
 */
export function useEmployees(service: Pick<EmployeesService, 'list' | 'groups' | 'edit' | 'setActive' | 'erase'> = employeesService) {
  const [params, setParams] = useState<ListParams>(START);
  const [state, setState] = useState<ListState>({ kind: 'loading' });
  const [groups, setGroups] = useState<GroupChoice[]>([]);
  const [rows, setRows] = useState<Record<string, RowOutcome>>({});
  const running = useRef(new Set<string>());
  const seq = useRef(0);

  const search = useCallback(
    async (next: ListParams): Promise<void> => {
      const mine = ++seq.current;
      setParams(next);
      setState({ kind: 'loading' });
      setRows({});
      try {
        const r = await service.list(next, null);
        if (mine !== seq.current) return;
        setState(r.kind === 'ok' ? { kind: 'ready', items: r.page.items, next: r.page.next_cursor, more: false } : r);
      } catch {
        if (mine === seq.current) setState({ kind: 'failed' });
      }
    },
    [service],
  );

  useEffect(() => {
    void search(START);
    void service
      .groups()
      .then((g) => g.kind === 'ok' && setGroups(g.groups))
      .catch(() => undefined);
  }, [search, service]);

  const showMore = useCallback(async (): Promise<void> => {
    if (state.kind !== 'ready' || state.next === null || state.more) return;
    const mine = seq.current;
    const { items, next } = state;
    setState({ kind: 'ready', items, next, more: true });
    try {
      const r = await service.list(params, next);
      if (mine !== seq.current) return;
      if (r.kind === 'ok') setState({ kind: 'ready', items: [...items, ...r.page.items], next: r.page.next_cursor, more: false });
      else if (r.kind === 'session_ended') setState(r);
      else setState({ kind: 'ready', items, next, more: false });
    } catch {
      if (mine === seq.current) setState({ kind: 'ready', items, next, more: false });
    }
  }, [service, state, params]);

  const apply = useCallback(
    async (id: string, call: () => ReturnType<EmployeesService['setActive']>, done: 'edited' | 'activated' | 'deactivated' | 'erased'): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setRows((now) => ({ ...now, [id]: { kind: 'working' } }));
      try {
        const r = await call();
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'erased') setRows((now) => ({ ...now, [id]: { kind: 'erased' } }));
        else if (r.kind === 'done') {
          setRows((now) => ({ ...now, [id]: { kind: done } }));
          setState((now) => (now.kind === 'ready' ? { ...now, items: now.items.map((i) => (i.id === id ? r.employee : i)) } : now));
        } else setRows((now) => ({ ...now, [id]: { kind: r.kind } }));
      } catch {
        setRows((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [],
  );

  const edit = useCallback((row: EmployeeRow, name: string, groupId: string, details: string) => apply(row.id, () => service.edit(row, name, groupId, details), 'edited'), [apply, service]);
  const setActive = useCallback((id: string, to: 'active' | 'deactivated') => apply(id, () => service.setActive(id, to), to === 'active' ? 'activated' : 'deactivated'), [apply, service]);

  const erase = useCallback((id: string) => apply(id, () => service.erase(id), 'erased'), [apply, service]);

  return { params, state, groups, rows, search, showMore, edit, setActive, erase };
}

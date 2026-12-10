/**
 * @file     src/features/employees/hooks/useEmployees.test.tsx
 * @module   Employees
 * @description
 *   Tests of useEmployees.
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
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { START, useEmployees } from './useEmployees';

const ID = '11111111-1111-4111-8111-111111111111';
const ID2 = '22222222-2222-4222-8222-222222222222';
const ROW = { id: ID, employee_id: 'E-1001', name: 'Asha Rao', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: '', version: 'v1' };
const ROW2 = { ...ROW, id: ID2, employee_id: 'E-1002', name: 'Bilal Khan' };
const page = async () => ({ kind: 'ok', page: { items: [ROW], next_cursor: 'CUR' } });
const done = async () => ({ kind: 'done', employee: { ...ROW, name: 'Changed', version: 'v2' } });
const make = (over: Record<string, (...a: never[]) => Promise<unknown>> = {}) => {
  const base: Record<string, (...a: never[]) => Promise<unknown>> = { list: page, groups: async () => ({ kind: 'ok', groups: [{ site_id: 'grp_main', name: 'Main gate', state: 'active' }] }), edit: done, setActive: done, erase: async () => ({ kind: 'erased' }), ...over };
  return Object.fromEntries(Object.entries(base).map(([k, f]) => [k, vi.fn(f)])) as never;
};
const calls = (svc: unknown, name: string) => (svc as Record<string, { mock: { calls: unknown[][] } }>)[name].mock.calls;

describe('useEmployees', () => {
  it('loads the first page and the group choices (TC-TEN02-005-J22)', async () => {
    const svc = make();
    const { result } = renderHook(() => useEmployees(svc));
    expect(result.current.state.kind).toBe('loading');
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'ready', items: [ROW], next: 'CUR', more: false }));
    await waitFor(() => expect(result.current.groups).toHaveLength(1));
    expect(calls(svc, 'list')[0]).toEqual([START, null]);
  });

  it.each([{ kind: 'session_ended' }, { kind: 'forbidden' }, { kind: 'invalid' }, { kind: 'failed' }])('shows %j from the load (TC-TEN02-005-E22)', async (answer) => {
    const svc = make({ list: async () => answer });
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state).toEqual(answer));
  });

  it('a throw is one failure (TC-TEN02-005-E23)', async () => {
    const svc = make({
      list: async () => {
        throw new Error('x');
      },
    });
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state).toEqual({ kind: 'failed' }));
  });

  it('a new search starts from the first page with the new parameters (TC-TEN02-005-J23)', async () => {
    const svc = make();
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    const next = { q: 'asha', state: 'active', group: 'grp_main', sort: 'name', order: 'desc' };
    await act(async () => result.current.search(next));
    expect(result.current.params).toEqual(next);
    expect(calls(svc, 'list')[1]).toEqual([next, null]);
  });

  it('Show more adds the next page and keeps the first, and a refused page keeps what is shown (TC-TEN02-005-J24)', async () => {
    const lists = [page, async () => ({ kind: 'ok', page: { items: [ROW2], next_cursor: null } })];
    const svc = make({ list: (...a: never[]) => (lists.shift() ?? page)(...(a as [])) });
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.showMore());
    expect(result.current.state).toEqual({ kind: 'ready', items: [ROW, ROW2], next: null, more: false });
    expect(calls(svc, 'list')[1]).toEqual([START, 'CUR']);
    await act(async () => result.current.showMore());
    expect(calls(svc, 'list')).toHaveLength(2);
    const svc2 = make({ list: async (...a: never[]) => ((a as unknown[])[1] === null ? page() : { kind: 'failed' }) });
    const b = renderHook(() => useEmployees(svc2));
    await waitFor(() => expect(b.result.current.state.kind).toBe('ready'));
    await act(async () => b.result.current.showMore());
    expect(b.result.current.state).toEqual({ kind: 'ready', items: [ROW], next: 'CUR', more: false });
  });

  it('a saved edit replaces the row with the answer and keeps its outcome (TC-TEN02-006-J23)', async () => {
    const svc = make();
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.edit(ROW, 'Changed', 'grp_main', ''));
    expect(result.current.rows[ID]).toEqual({ kind: 'edited' });
    expect(result.current.state.kind === 'ready' && result.current.state.items[0].name).toBe('Changed');
  });

  it('an erase shows its outcome and a refusal is named (TC-API07-002-J71)', async () => {
    const svc = make();
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.erase(ID));
    expect(result.current.rows[ID]).toEqual({ kind: 'erased' });
    const bad = make({ erase: async () => ({ kind: 'not_found' }) });
    const second = renderHook(() => useEmployees(bad));
    await waitFor(() => expect(second.result.current.state.kind).toBe('ready'));
    await act(async () => second.result.current.erase(ID));
    expect(second.result.current.rows[ID]).toEqual({ kind: 'not_found' });
  });

  it('a state change shows its outcome (TC-TEN02-007-J22)', async () => {
    const svc = make({ setActive: async () => ({ kind: 'done', employee: { ...ROW, active: false } }) });
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.setActive(ID, 'deactivated'));
    expect(result.current.rows[ID]).toEqual({ kind: 'deactivated' });
    await act(async () => result.current.setActive(ID, 'active'));
    expect(result.current.rows[ID]).toEqual({ kind: 'activated' });
  });

  it.each([{ kind: 'invalid' }, { kind: 'changed' }, { kind: 'id_in_group' }, { kind: 'invalid_transition' }, { kind: 'not_found' }, { kind: 'forbidden' }, { kind: 'failed' }])('a refused change shows %j on its row and keeps the row (TC-TEN02-006-E22)', async (answer) => {
    const svc = make({ edit: async () => answer, setActive: async () => answer });
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.edit(ROW, 'N', 'grp_main', ''));
    expect(result.current.rows[ID]).toEqual(answer);
    await act(async () => result.current.setActive(ID, 'deactivated'));
    expect(result.current.rows[ID]).toEqual(answer);
    expect(result.current.state.kind === 'ready' && result.current.state.items[0]).toEqual(ROW);
  });

  it('a second click while a change runs does nothing; an ended session ends the screen (TC-TEN02-007-E22)', async () => {
    let finish: (v: unknown) => void = () => undefined;
    const svc = make({ setActive: () => new Promise((resolve) => (finish = resolve)) });
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => {
      void result.current.setActive(ID, 'deactivated');
      void result.current.setActive(ID, 'deactivated');
    });
    expect(calls(svc, 'setActive')).toHaveLength(1);
    await act(async () => finish({ kind: 'session_ended' }));
    expect(result.current.state.kind).toBe('session_ended');
  });

  it('a throw while changing is one failure on the row (TC-TEN02-007-E23)', async () => {
    const svc = make({
      edit: async () => {
        throw new Error('x');
      },
    });
    const { result } = renderHook(() => useEmployees(svc));
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.edit(ROW, 'N', 'grp_main', ''));
    expect(result.current.rows[ID]).toEqual({ kind: 'failed' });
  });
});

/**
 * @file     src/features/monitoring/hooks/useAuditLog.test.tsx
 * @module   Audit log
 * @description
 *   Tests of the audit log hook.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-07
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useAuditLog } from './useAuditLog';

const row = (n: number) => ({ check_id: `req-${n}`, time: '2026-12-08T10:00:00+00:00', key_prefix: 'fdk_a', group: 'g1', call: 'verify', outcome: 'matched', reason_code: null, total_ms: 1, photos: 1 });
const page = (rows: number[], next: string | null = null) => ({ kind: 'ok', page: { rows: rows.map(row), next_cursor: next, from: '2026-12-02', to: '2026-12-08', retention_days: 92, empty: rows.length === 0 } });
const DETAIL = { kind: 'ok', detail: { ...row(1), steps: { detect: 4 }, strictness: 'medium', liveness_pass_mark: 0.5 } };
const make = (over: Record<string, unknown> = {}) => ({
  page: vi.fn().mockResolvedValue(page([1, 2])),
  detail: vi.fn().mockResolvedValue(DETAIL),
  exportCsv: vi.fn().mockResolvedValue({ kind: 'ok', text: 'Time (IST)\r\n', filename: 'f.csv' }),
  ...over,
});
const hook = (service: ReturnType<typeof make>, save = vi.fn()) => renderHook(() => useAuditLog(save, service as never));

describe('useAuditLog (TC-TEN07-002-H01)', () => {
  it('reads the first page, adds the next on load more and stops at the end', async () => {
    const service = make({ page: vi.fn().mockResolvedValueOnce(page([1, 2], 'c1')).mockResolvedValueOnce(page([3])) });
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    expect(result.current.hasMore).toBe(true);
    await act(async () => result.current.loadMore());
    expect(service.page).toHaveBeenLastCalledWith(expect.anything(), 'c1');
    expect(result.current.rows.map((r) => r.check_id)).toEqual(['req-1', 'req-2', 'req-3']);
    expect(result.current.hasMore).toBe(false);
  });
  it('applies the typed filters and clears them', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.setDraft({ ...result.current.draft, outcome: 'rejected' }));
    expect(service.page).toHaveBeenCalledTimes(1);
    act(() => result.current.apply());
    await waitFor(() => expect(service.page).toHaveBeenLastCalledWith(expect.objectContaining({ outcome: 'rejected' })));
    act(() => result.current.clear());
    await waitFor(() => expect(service.page).toHaveBeenLastCalledWith(expect.objectContaining({ outcome: '' })));
    expect(result.current.draft.outcome).toBe('');
  });
  it('says a failed next page and keeps the rows', async () => {
    const service = make({ page: vi.fn().mockResolvedValueOnce(page([1], 'c1')).mockResolvedValueOnce({ kind: 'failed' }) });
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.loadMore());
    expect(result.current.more).toBe('failed');
    expect(result.current.rows).toHaveLength(1);
  });
  it('follows a read that is forbidden, ended, invalid, failed or thrown', async () => {
    for (const kind of ['forbidden', 'session_ended', 'invalid', 'failed'] as const) {
      const { result } = hook(make({ page: vi.fn().mockResolvedValue({ kind }) }));
      await waitFor(() => expect(result.current.state.kind).toBe(kind));
    }
    const { result } = hook(make({ page: vi.fn().mockRejectedValue(new Error('x')) }));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
  });
  it('reads again on retry', async () => {
    const service = make({ page: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue(page([1])) });
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
  });
});

describe('useAuditLog detail (TC-TEN07-003-H01)', () => {
  it('opens one check and closes it', async () => {
    const service = make();
    const { result } = hook(service);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.open('req-1'));
    expect(result.current.detail.kind).toBe('ready');
    act(() => result.current.closeDetail());
    expect(result.current.detail.kind).toBe('closed');
  });
  it('says not found, failed and an ended session', async () => {
    for (const [answer, kind] of [[{ kind: 'not_found' }, 'not_found'], [{ kind: 'failed' }, 'failed']] as const) {
      const { result } = hook(make({ detail: vi.fn().mockResolvedValue(answer) }));
      await waitFor(() => expect(result.current.state.kind).toBe('ready'));
      await act(async () => result.current.open('req-1'));
      expect(result.current.detail.kind).toBe(kind);
    }
    const thrown = hook(make({ detail: vi.fn().mockRejectedValue(new Error('x')) }));
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('ready'));
    await act(async () => thrown.result.current.open('req-1'));
    expect(thrown.result.current.detail.kind).toBe('failed');
    const ended = hook(make({ detail: vi.fn().mockResolvedValue({ kind: 'session_ended' }) }));
    await waitFor(() => expect(ended.result.current.state.kind).toBe('ready'));
    await act(async () => ended.result.current.open('req-1'));
    expect(ended.result.current.state.kind).toBe('session_ended');
  });
});

describe('useAuditLog export (TC-TEN07-004-H01)', () => {
  it('exports the applied filters and hands the file on', async () => {
    const service = make();
    const save = vi.fn();
    const { result } = hook(service, save);
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    await act(async () => result.current.exportLog());
    expect(save).toHaveBeenCalledWith('Time (IST)\r\n', 'f.csv');
    expect(result.current.note).toEqual({ kind: 'ok' });
  });
  it('shows a refusal, a thrown error and an ended session without saving', async () => {
    const save = vi.fn();
    const refused = hook(make({ exportCsv: vi.fn().mockResolvedValue({ kind: 'rate_limited' }) }), save);
    await waitFor(() => expect(refused.result.current.state.kind).toBe('ready'));
    await act(async () => refused.result.current.exportLog());
    expect(refused.result.current.note).toEqual({ kind: 'error', error: 'rate_limited' });
    const thrown = hook(make({ exportCsv: vi.fn().mockRejectedValue(new Error('x')) }), save);
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('ready'));
    await act(async () => thrown.result.current.exportLog());
    expect(thrown.result.current.note).toEqual({ kind: 'error', error: 'failed' });
    const ended = hook(make({ exportCsv: vi.fn().mockResolvedValue({ kind: 'session_ended' }) }), save);
    await waitFor(() => expect(ended.result.current.state.kind).toBe('ready'));
    await act(async () => ended.result.current.exportLog());
    expect(ended.result.current.state.kind).toBe('session_ended');
    expect(save).not.toHaveBeenCalled();
  });
});

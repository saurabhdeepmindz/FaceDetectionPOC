/**
 * @file     src/features/photo-upload/hooks/useBulkUpload.test.tsx
 * @module   Photo upload
 * @description
 *   Tests of the bulk upload hook.
 *   In plain words: the limits are told before any call; one key per attempt is kept for a retry; the job is read until it finishes; a late or failed read keeps the last counts.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-006, US-TEN03-007
 * @subtask  ST-TEN03-006-FE-05
 * @contract C-TEN03-03
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useBulkUpload } from './useBulkUpload';

const ID = '11111111-2222-4333-8444-555555555555';
const job = (state: string, processed = 0, rows: unknown[] = []) => ({ job_id: ID, state, total: 2, processed, accepted: processed, refused: 0, rows });
const file = (name: string, size = 10) => new File([new Uint8Array(size)], name);
const ok = async () => ({ kind: 'ok' as const, base64: 'QUJD' });
const list = async () => 'employee_id,name,group';
const INPUT = { photos: [file('E1.jpg'), file('E2.png')], list: file('list.csv') };

function build(over: Record<string, unknown> = {}) {
  return { startBulk: vi.fn().mockResolvedValue({ kind: 'done', job: job('queued') }), job: vi.fn().mockResolvedValue({ kind: 'ok', job: job('done', 2) }), ...over };
}

describe('useBulkUpload (TC-TEN03-006-J20)', () => {
  it('starts an upload with the photos as text and a key, then follows the job', async () => {
    const service = build();
    const started = vi.fn();
    const { result } = renderHook(() => useBulkUpload(service as never, ok, list, null, started, 5));
    await act(async () => result.current.start(INPUT));
    expect(service.startBulk).toHaveBeenCalledWith({ listCsv: 'employee_id,name,group', photos: [{ name: 'E1.jpg', image: 'QUJD' }, { name: 'E2.png', image: 'QUJD' }] }, expect.stringMatching(/^photo-/));
    expect(started).toHaveBeenCalledWith(ID);
    await waitFor(() => expect(result.current.job?.state).toBe('done'));
    expect(result.current.follow).toEqual({ kind: 'ok' });
  });

  it('tells the limits before any call', async () => {
    const service = build();
    const { result } = renderHook(() => useBulkUpload(service as never, ok, list));
    await act(async () => result.current.start({ photos: [], list: file('l.csv') }));
    expect(result.current.outcome).toEqual({ kind: 'no_photos' });
    await act(async () => result.current.start({ photos: INPUT.photos, list: null }));
    expect(result.current.outcome).toEqual({ kind: 'no_list' });
    const many = Array.from({ length: 501 }, (_, i) => file(`E${i}.jpg`, 1));
    await act(async () => result.current.start({ photos: many, list: file('l.csv') }));
    expect(result.current.outcome).toEqual({ kind: 'too_many', count: 501 });
    await act(async () => result.current.start({ photos: [{ name: 'big.jpg', size: 36 * 1024 * 1024 } as File], list: file('l.csv') }));
    expect(result.current.outcome).toEqual({ kind: 'too_big' });
    expect(service.startBulk).not.toHaveBeenCalled();
  });

  it('refuses a file that is not a picture and a list that cannot be read, without a call', async () => {
    const service = build();
    const a = renderHook(() => useBulkUpload(service as never, async () => ({ kind: 'not_a_photo' as const }), list));
    await act(async () => a.result.current.start(INPUT));
    expect(a.result.current.outcome).toEqual({ kind: 'not_photos' });
    const b = renderHook(() => useBulkUpload(service as never, ok, async () => Promise.reject(new Error('x'))));
    await act(async () => b.result.current.start(INPUT));
    expect(b.result.current.outcome).toEqual({ kind: 'list_unreadable' });
    expect(service.startBulk).not.toHaveBeenCalled();
  });

  it('keeps one key for a retry of the same files and a new key for other files', async () => {
    const service = build({ startBulk: vi.fn().mockResolvedValue({ kind: 'failed' }) });
    const { result } = renderHook(() => useBulkUpload(service as never, ok, list));
    await act(async () => result.current.start(INPUT));
    await act(async () => result.current.start(INPUT));
    await act(async () => result.current.start({ photos: [file('E3.jpg')], list: INPUT.list }));
    const keys = service.startBulk.mock.calls.map((c) => c[1]);
    expect(keys[0]).toBe(keys[1]);
    expect(keys[2]).not.toBe(keys[0]);
    expect(result.current.outcome).toEqual({ kind: 'failed' });
  });

  it('passes on each refusal of the server', async () => {
    for (const kind of ['invalid', 'too_large', 'forbidden'] as const) {
      const { result } = renderHook(() => useBulkUpload(build({ startBulk: vi.fn().mockResolvedValue({ kind }) }) as never, ok, list));
      await act(async () => result.current.start(INPUT));
      expect(result.current.outcome).toEqual({ kind });
    }
    const many = renderHook(() => useBulkUpload(build({ startBulk: vi.fn().mockResolvedValue({ kind: 'too_many' }) }) as never, ok, list));
    await act(async () => many.result.current.start(INPUT));
    expect(many.result.current.outcome).toEqual({ kind: 'too_many', count: 2 });
    const ended = renderHook(() => useBulkUpload(build({ startBulk: vi.fn().mockResolvedValue({ kind: 'session_ended' }) }) as never, ok, list));
    await act(async () => ended.result.current.start(INPUT));
    expect(ended.result.current.follow).toEqual({ kind: 'session_ended' });
    const boom = renderHook(() => useBulkUpload(build({ startBulk: vi.fn().mockRejectedValue(new Error('x')) }) as never, ok, list));
    await act(async () => boom.result.current.start(INPUT));
    expect(boom.result.current.outcome).toEqual({ kind: 'failed' });
  });

  it('opens an upload again from its id and reads it until it has finished', async () => {
    const service = build({ job: vi.fn().mockResolvedValueOnce({ kind: 'ok', job: job('running', 1) }).mockResolvedValue({ kind: 'ok', job: job('done', 2) }) });
    const { result } = renderHook(() => useBulkUpload(service as never, ok, list, ID, undefined, 5));
    expect(result.current.follow).toEqual({ kind: 'loading' });
    await waitFor(() => expect(result.current.job?.state).toBe('done'));
    expect(service.job).toHaveBeenCalledTimes(2);
    await new Promise((r) => setTimeout(r, 30));
    expect(service.job).toHaveBeenCalledTimes(2);
  });

  it('keeps the last counts when a read fails and reads again on retry', async () => {
    const service = build({ job: vi.fn().mockResolvedValueOnce({ kind: 'ok', job: job('running', 1) }).mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', job: job('done', 2) }) });
    const { result } = renderHook(() => useBulkUpload(service as never, ok, list, ID, undefined, 5));
    await waitFor(() => expect(result.current.follow).toEqual({ kind: 'read_failed' }));
    expect(result.current.job?.processed).toBe(1);
    act(() => result.current.retry());
    await waitFor(() => expect(result.current.job?.state).toBe('done'));
  });

  it('says not found, forbidden and a thrown read, and a new upload resets', async () => {
    for (const kind of ['not_found', 'forbidden', 'session_ended'] as const) {
      const { result } = renderHook(() => useBulkUpload(build({ job: vi.fn().mockResolvedValue({ kind }) }) as never, ok, list, ID));
      await waitFor(() => expect(result.current.follow).toEqual({ kind }));
    }
    const boom = renderHook(() => useBulkUpload(build({ job: vi.fn().mockRejectedValue(new Error('x')) }) as never, ok, list, ID));
    await waitFor(() => expect(boom.result.current.follow).toEqual({ kind: 'read_failed' }));
    act(() => boom.result.current.reset());
    expect(boom.result.current.follow).toEqual({ kind: 'none' });
    expect(boom.result.current.jobId).toBeNull();
  });

  it('ignores a second start while one runs', async () => {
    let release: (v: unknown) => void = () => undefined;
    const service = build({ startBulk: vi.fn().mockReturnValue(new Promise((r) => (release = r))) });
    const { result } = renderHook(() => useBulkUpload(service as never, ok, list));
    await act(async () => {
      void result.current.start(INPUT);
      void result.current.start(INPUT);
    });
    await waitFor(() => expect(service.startBulk).toHaveBeenCalledTimes(1));
    await act(async () => release({ kind: 'invalid' }));
    expect(result.current.outcome).toEqual({ kind: 'invalid' });
  });
});

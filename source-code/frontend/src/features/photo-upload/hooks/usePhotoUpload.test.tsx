/**
 * @file     src/features/photo-upload/hooks/usePhotoUpload.test.tsx
 * @module   Photo upload
 * @description
 *   Tests of the photo upload hook.
 *   In plain words: groups load once; one enrol at a time; a bad photo is told before any call; the outcome is kept.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-07
 * @contract C-TEN03-01
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { usePhotoUpload } from './usePhotoUpload';

const person = { id: '11111111-2222-4333-8444-555555555555', employee_id: 'E1', name: 'Asha', group_name: 'Main', has_face_data: true };
const INPUT = { employeeId: 'E1', name: 'Asha', groupId: 'grp_a', details: '', file: new Blob(['x']) };
const ok = async () => ({ kind: 'ok' as const, base64: 'QUJD' });

function build(enrol: unknown = { kind: 'done', employee: person }, groups: unknown = { kind: 'ok', groups: [{ site_id: 'grp_a', name: 'A' }] }) {
  return { groups: vi.fn().mockResolvedValue(groups), enrol: vi.fn().mockResolvedValue(enrol) };
}

describe('usePhotoUpload (TC-TEN03-005-J04)', () => {
  it('loads the groups and enrols once', async () => {
    const service = build();
    const { result } = renderHook(() => usePhotoUpload(service as never, ok));
    await waitFor(() => expect(result.current.groups.kind).toBe('ready'));
    await act(async () => {
      await result.current.enrol(INPUT);
    });
    expect(result.current.outcome).toEqual({ kind: 'done', employee: person });
    expect(service.enrol).toHaveBeenCalledWith({ employeeId: 'E1', name: 'Asha', groupId: 'grp_a', details: '', image: 'QUJD' });
  });
  it('tells a bad photo before any call', async () => {
    const service = build();
    const { result } = renderHook(() => usePhotoUpload(service as never, async () => ({ kind: 'too_big' as const })));
    await waitFor(() => expect(result.current.groups.kind).toBe('ready'));
    await act(async () => {
      await result.current.enrol(INPUT);
    });
    expect(result.current.outcome).toEqual({ kind: 'photo_problem', problem: 'too_big' });
    await act(async () => {
      await result.current.enrol({ ...INPUT, file: null });
    });
    expect(result.current.outcome).toEqual({ kind: 'photo_problem', problem: 'none' });
    expect(service.enrol).not.toHaveBeenCalled();
  });
  it('ignores a second enrol while one runs', async () => {
    let release: (v: unknown) => void = () => undefined;
    const service = build();
    service.enrol.mockReturnValue(new Promise((r) => (release = r)));
    const { result } = renderHook(() => usePhotoUpload(service as never, ok));
    await waitFor(() => expect(result.current.groups.kind).toBe('ready'));
    await act(async () => {
      void result.current.enrol(INPUT);
      void result.current.enrol(INPUT);
    });
    expect(service.enrol).toHaveBeenCalledTimes(1);
    await act(async () => release({ kind: 'invalid' }));
    expect(result.current.outcome.kind).toBe('invalid');
  });
  it('passes on a refused photo, an ended session and a thrown error', async () => {
    const refused = build({ kind: 'photo_refused', code: 'X', hint: 'y' });
    const a = renderHook(() => usePhotoUpload(refused as never, ok));
    await waitFor(() => expect(a.result.current.groups.kind).toBe('ready'));
    await act(async () => a.result.current.enrol(INPUT));
    expect(a.result.current.outcome).toEqual({ kind: 'photo_refused', code: 'X', hint: 'y' });
    const ended = build({ kind: 'session_ended' });
    const b = renderHook(() => usePhotoUpload(ended as never, ok));
    await waitFor(() => expect(b.result.current.groups.kind).toBe('ready'));
    await act(async () => b.result.current.enrol(INPUT));
    expect(b.result.current.groups.kind).toBe('session_ended');
    const boom = build();
    boom.enrol.mockRejectedValue(new Error('x'));
    const c = renderHook(() => usePhotoUpload(boom as never, ok));
    await waitFor(() => expect(c.result.current.groups.kind).toBe('ready'));
    await act(async () => c.result.current.enrol(INPUT));
    expect(c.result.current.outcome.kind).toBe('failed');
  });
  it('shows a failed groups load and reloads', async () => {
    const service = build();
    service.groups.mockRejectedValueOnce(new Error('x'));
    const { result } = renderHook(() => usePhotoUpload(service as never, ok));
    await waitFor(() => expect(result.current.groups.kind).toBe('failed'));
    await act(async () => result.current.reload());
    expect(result.current.groups.kind).toBe('ready');
  });
});

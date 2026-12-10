/**
 * @file     src/features/platform-models/hooks/useModelsView.test.tsx
 * @module   Platform models and parameters
 * @description
 *   Tests of useModelsView.
 *   In plain words: loading, ready, a refusal, and retry reads again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-10
 */
import { act, renderHook, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { useModelsView } from './useModelsView';
import { readModelsView } from '../types/models.types';

export const SAMPLE = {
  mode: 'real',
  models: [{ role: 'Finds the face', name: 'YuNet', file: 'a.onnx', version: '2023', licence: 'MIT', source: 'OpenCV Zoo', sha256: '8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4' }],
  groups: [{ title: 'Match', items: [{ name: 'Default match threshold', value: 0.42, meaning: 'Cosine similarity at or above this counts as the same person.' }] }],
  note: 'These are the platform defaults.',
};

describe('useModelsView (TC-PLT05-001-H30)', () => {
  it('goes from loading to ready and reads again on retry', async () => {
    const view = readModelsView(SAMPLE)!;
    const read = vi.fn(async () => ({ kind: 'ok' as const, view }));
    const service = { read };
    const { result } = renderHook(() => useModelsView(service));
    expect(result.current.state.kind).toBe('loading');
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    act(() => result.current.retry());
    await waitFor(() => expect(read).toHaveBeenCalledTimes(2));
  });

  it('keeps the reason of a refusal and a thrown error', async () => {
    const refused = { read: vi.fn(async () => ({ kind: 'forbidden' as const })) };
    const { result } = renderHook(() => useModelsView(refused));
    await waitFor(() => expect(result.current.state.kind).toBe('forbidden'));
    const broken = { read: vi.fn(async () => { throw new Error('x'); }) };
    const second = renderHook(() => useModelsView(broken));
    await waitFor(() => expect(second.result.current.state.kind).toBe('failed'));
  });
});

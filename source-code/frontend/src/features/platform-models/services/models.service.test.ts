/**
 * @file     src/features/platform-models/services/models.service.test.ts
 * @module   Platform models and parameters
 * @description
 *   Tests of ModelsService.
 *   In plain words: a good answer is a view; 401 and 403 are named; anything else is failed.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-09
 */
import { describe, expect, it, vi } from 'vitest';

import { ModelsService } from './models.service';

export const SAMPLE = {
  mode: 'real',
  models: [{ role: 'Finds the face', name: 'YuNet', file: 'a.onnx', version: '2023', licence: 'MIT', source: 'OpenCV Zoo', sha256: '8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4' }],
  groups: [{ title: 'Match', items: [{ name: 'Default match threshold', value: 0.42, meaning: 'Cosine similarity at or above this counts as the same person.' }] }],
  note: 'These are the platform defaults.',
};
const answer = (status: number, body?: unknown) => vi.fn(async () => ({ status, body }));

describe('ModelsService (TC-PLT05-001-J30)', () => {
  it('reads the view from /admin/v1/platform/models', async () => {
    const t = answer(200, SAMPLE);
    const r = await new ModelsService(t).read();
    expect(r.kind).toBe('ok');
    expect(t).toHaveBeenCalledWith('/admin/v1/platform/models');
  });

  it('names a session that ended and a role that may not, and fails on anything else', async () => {
    expect(await new ModelsService(answer(401)).read()).toEqual({ kind: 'session_ended' });
    expect(await new ModelsService(answer(403)).read()).toEqual({ kind: 'forbidden' });
    expect(await new ModelsService(answer(500)).read()).toEqual({ kind: 'failed' });
    expect(await new ModelsService(answer(0)).read()).toEqual({ kind: 'failed' });
    expect(await new ModelsService(answer(200, { mode: 'real' })).read()).toEqual({ kind: 'failed' });
  });
});

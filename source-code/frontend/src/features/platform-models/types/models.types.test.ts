/**
 * @file     src/features/platform-models/types/models.types.test.ts
 * @module   Platform models and parameters
 * @description
 *   Tests of the models reader.
 *   In plain words: a good answer is read; any part of the wrong shape gives null.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-08
 */
import { describe, expect, it } from 'vitest';

import { readModelsView } from './models.types';

export const SAMPLE = {
  mode: 'real',
  models: [{ role: 'Finds the face', name: 'YuNet', file: 'a.onnx', version: '2023', licence: 'MIT', source: 'OpenCV Zoo', sha256: '8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4' }],
  groups: [{ title: 'Match', items: [{ name: 'Default match threshold', value: 0.42, meaning: 'Cosine similarity at or above this counts as the same person.' }] }],
  note: 'These are the platform defaults.',
};

describe('readModelsView (TC-PLT05-001-U30)', () => {
  it('reads a good answer', () => {
    const v = readModelsView(SAMPLE);
    expect(v?.mode).toBe('real');
    expect(v?.models[0]?.name).toBe('YuNet');
    expect(v?.groups[0]?.items[0]?.value).toBe(0.42);
  });

  it('refuses a wrong mode, a missing list, a wrong field and a long text', () => {
    expect(readModelsView({ ...SAMPLE, mode: 'maybe' })).toBeNull();
    expect(readModelsView({ ...SAMPLE, models: undefined })).toBeNull();
    expect(readModelsView({ ...SAMPLE, groups: [{ title: 'x', items: [{ name: 'n', value: true, meaning: 'm' }] }] })).toBeNull();
    expect(readModelsView({ ...SAMPLE, models: [{ ...SAMPLE.models[0], licence: 5 }] })).toBeNull();
    expect(readModelsView({ ...SAMPLE, note: 'x'.repeat(401) })).toBeNull();
    expect(readModelsView(null)).toBeNull();
  });
});

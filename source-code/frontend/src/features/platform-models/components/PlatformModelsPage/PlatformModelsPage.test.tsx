/**
 * @file     src/features/platform-models/components/PlatformModelsPage/PlatformModelsPage.test.tsx
 * @module   Platform models and parameters
 * @description
 *   Tests of the Models and Parameters page.
 *   In plain words: the mode, the models and the groups are drawn as text; the refusals and the retry are shown.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-11
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { readModelsView } from '../../types/models.types';
import { PlatformModelsPage } from './PlatformModelsPage';

export const SAMPLE = {
  mode: 'real',
  models: [{ role: 'Finds the face', name: 'YuNet', file: 'a.onnx', version: '2023', licence: 'MIT', source: 'OpenCV Zoo', sha256: '8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4' }],
  groups: [{ title: 'Match', items: [{ name: 'Default match threshold', value: 0.42, meaning: 'Cosine similarity at or above this counts as the same person.' }] }],
  note: 'These are the platform defaults.',
};

describe('PlatformModelsPage (TC-PLT05-001-F30)', () => {
  it('draws the mode, the model row with a short checksum and the parameter rows', () => {
    render(<PlatformModelsPage state={{ kind: 'ready', view: readModelsView(SAMPLE)! }} onRetry={vi.fn()} />);
    expect(screen.getByTestId('mode-text').textContent).toContain('Real models');
    expect(screen.getAllByTestId('model-row')).toHaveLength(1);
    expect(screen.getByTestId('model-row').textContent).toContain('YuNet');
    expect(screen.getByTestId('model-row').textContent).toContain('8f2383e4dd3cfbb4');
    expect(screen.getByTestId('model-row').textContent).not.toContain('8f2383e4dd3cfbb4553ea');
    expect(screen.getByTestId('parameter-row').textContent).toContain('0.42');
    expect(screen.getByTestId('models-note').textContent).toBe('These are the platform defaults.');
  });

  it('says stand-ins when the platform runs without models', () => {
    render(<PlatformModelsPage state={{ kind: 'ready', view: readModelsView({ ...SAMPLE, mode: 'stand_in' })! }} onRetry={vi.fn()} />);
    expect(screen.getByTestId('mode-text').textContent).toContain('Stand-ins');
  });

  it('draws values as text, never as markup', () => {
    const view = readModelsView({ ...SAMPLE, groups: [{ title: 'G', items: [{ name: '<b>x</b>', value: '<img src=x onerror=alert(1)>', meaning: 'm' }] }] })!;
    const { container } = render(<PlatformModelsPage state={{ kind: 'ready', view }} onRetry={vi.fn()} />);
    expect(container.querySelector('img')).toBeNull();
    expect(container.querySelector('b')).toBeNull();
  });

  it('shows loading, forbidden and a retry on failure', () => {
    const onRetry = vi.fn();
    const { unmount } = render(<PlatformModelsPage state={{ kind: 'loading' }} onRetry={onRetry} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    unmount();
    const second = render(<PlatformModelsPage state={{ kind: 'forbidden' }} onRetry={onRetry} />);
    expect(screen.getByTestId('forbidden')).toBeTruthy();
    second.unmount();
    render(<PlatformModelsPage state={{ kind: 'failed' }} onRetry={onRetry} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(onRetry).toHaveBeenCalledTimes(1);
  });
});

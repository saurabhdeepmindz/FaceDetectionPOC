/**
 * @file     src/components/ui/Alert/Alert.test.tsx
 * @module   Shared ui
 * @description
 *   Tests of Alert.
 *   In plain words: kind, role, title.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-09
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { Alert } from './Alert';

describe('Alert', () => {
  it('uses the kind as the class (TC-LGN01-015-J03)', () => {
    render(<Alert kind="danger" title="Not right">Try again.</Alert>);
    const a = screen.getByRole('alert');
    expect(a.className).toBe('alert danger');
    expect(a.querySelector('b')?.textContent).toBe('Not right');
  });

  it('announces danger and warning at once and the others politely (TC-LGN01-015-E03)', () => {
    const { rerender } = render(<Alert kind="warning">x</Alert>);
    expect(screen.getByRole('alert')).toBeTruthy();
    rerender(<Alert kind="info">x</Alert>);
    expect(screen.getByRole('status')).toBeTruthy();
    rerender(<Alert kind="success">x</Alert>);
    expect(screen.getByRole('status').className).toBe('alert success');
  });

  it('is info by default and keeps markup as text (TC-LGN01-015-E03)', () => {
    const { container } = render(<Alert title={'<i>t</i>'}>{'<img src=x>'}</Alert>);
    expect(container.querySelector('.alert.info')).not.toBeNull();
    expect(container.querySelector('i, img')).toBeNull();
  });
});

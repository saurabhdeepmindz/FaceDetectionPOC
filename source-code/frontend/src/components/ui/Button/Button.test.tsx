/**
 * @file     src/components/ui/Button/Button.test.tsx
 * @module   Shared ui
 * @description
 *   Tests of Button.
 *   In plain words: look, type, busy.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-06
 */
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';

import { Button } from './Button';

describe('Button', () => {
  it('uses the classes of the high-fidelity pages (TC-LGN01-015-J03)', () => {
    render(<Button variant="outline" small full>Go</Button>);
    expect(screen.getByRole('button', { name: 'Go' }).className).toBe('btn btn-outline sm full');
  });

  it('is a plain button, not a submit, unless told (TC-LGN01-015-J03)', () => {
    const { rerender } = render(<Button>A</Button>);
    expect((screen.getByRole('button') as HTMLButtonElement).type).toBe('button');
    rerender(<Button type="submit">A</Button>);
    expect((screen.getByRole('button') as HTMLButtonElement).type).toBe('submit');
  });

  it('cannot be pressed while busy and says so (TC-LGN01-015-E03)', async () => {
    const onClick = vi.fn();
    render(<Button busy onClick={onClick}>Go</Button>);
    const b = screen.getByRole('button') as HTMLButtonElement;
    expect(b.disabled).toBe(true);
    expect(b.getAttribute('aria-busy')).toBe('true');
    await userEvent.click(b);
    expect(onClick).not.toHaveBeenCalled();
  });

  it('calls onClick once when pressed (TC-LGN01-015-J03)', async () => {
    const onClick = vi.fn();
    render(<Button onClick={onClick}>Go</Button>);
    await userEvent.click(screen.getByRole('button'));
    expect(onClick).toHaveBeenCalledTimes(1);
  });
});

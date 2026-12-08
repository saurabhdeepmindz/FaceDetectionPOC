/**
 * @file     src/features/auth/components/CodeStep/CodeStep.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of CodeStep.
 *   In plain words: the code step: field, messages, buttons.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { CodeStep } from './CodeStep';

const base = { busy: false, state: { kind: 'idle' } as const, onSubmit: vi.fn(), onBack: vi.fn(), onCannotUseApp: vi.fn() };

describe('CodeStep', () => {
  it('shows the HF wording with step 2 marked (TC-LGN01-016-J01)', () => {
    render(<CodeStep {...base} />);
    expect(screen.getByRole('heading', { name: 'Enter your code' })).toBeTruthy();
    expect(screen.getByText(/Authenticator app only/)).toBeTruthy();
    expect(screen.getByTestId('code-steps').querySelector('[aria-current="step"]')?.textContent).toContain('2 \u00b7 Code');
  });

  it('is a six-digit one-time-code field that a phone keyboard fills (TC-LGN01-016-J02)', () => {
    render(<CodeStep {...base} />);
    const field = screen.getByLabelText(/Six-digit code/);
    expect(field.getAttribute('inputmode')).toBe('numeric');
    expect(field.getAttribute('autocomplete')).toBe('one-time-code');
    expect(field.getAttribute('maxlength')).toBe('6');
  });

  it('gives the code to onSubmit on Sign in (TC-LGN01-016-J01)', () => {
    const onSubmit = vi.fn();
    render(<CodeStep {...base} onSubmit={onSubmit} />);
    fireEvent.change(screen.getByLabelText(/Six-digit code/), { target: { value: '123456' } });
    fireEvent.click(screen.getByRole('button', { name: 'Sign in' }));
    expect(onSubmit).toHaveBeenCalledWith('123456');
  });

  it('keeps only digits in the field (TC-LGN01-016-E01)', () => {
    render(<CodeStep {...base} />);
    const field = screen.getByLabelText(/Six-digit code/) as HTMLInputElement;
    fireEvent.change(field, { target: { value: '12 3a4-56789' } });
    expect(field.value).toBe('123456');
  });

  it('shows its own wrong-code message with the attempts left (TC-LGN01-016-E02)', () => {
    render(<CodeStep {...base} state={{ kind: 'code_refused', attemptsLeft: 3 }} />);
    expect(screen.getByText('That code is not right')).toBeTruthy();
    expect(screen.getByText('The code may have changed. Enter the new one.')).toBeTruthy();
    expect(screen.getByTestId('attempts-left').textContent).toContain('3 attempts left');
    expect(screen.getByTestId('code-error').textContent).not.toMatch(/password/i);
  });

  it('asks for six digits, and tells about slow-down and a server out of reach (TC-LGN01-016-E03)', () => {
    const { rerender } = render(<CodeStep {...base} state={{ kind: 'invalid' }} />);
    expect(screen.getByRole('alert').textContent).toContain('six digits');
    rerender(<CodeStep {...base} state={{ kind: 'throttled' }} />);
    expect(screen.getByRole('alert').textContent).toContain('Too many tries');
    rerender(<CodeStep {...base} state={{ kind: 'unreachable' }} />);
    expect(screen.getByRole('alert').textContent).toContain('could not be reached');
  });

  it('is busy while the call runs (TC-LGN01-016-J03)', () => {
    render(<CodeStep {...base} busy />);
    expect(screen.getByRole('button', { name: 'Sign in' }).hasAttribute('disabled')).toBe(true);
  });

  it('goes back and offers the help for a lost app (TC-LGN01-016-J02)', () => {
    const onBack = vi.fn();
    const onCannotUseApp = vi.fn();
    render(<CodeStep {...base} onBack={onBack} onCannotUseApp={onCannotUseApp} />);
    fireEvent.click(screen.getByRole('button', { name: 'Back' }));
    fireEvent.click(screen.getByRole('button', { name: 'I cannot use my app' }));
    expect(onBack).toHaveBeenCalledTimes(1);
    expect(onCannotUseApp).toHaveBeenCalledTimes(1);
  });
});

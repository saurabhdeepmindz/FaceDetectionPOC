/**
 * @file     src/features/auth/components/SixDigitInput/SixDigitInput.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of SixDigitInput.
 *   In plain words: digits only, six at most, one-time-code field.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-02
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SixDigitInput } from './SixDigitInput';

describe('SixDigitInput', () => {
  it('is a numeric one-time-code field with a label (TC-LGN01-016-J02)', () => {
    render(<SixDigitInput label="Six-digit code" value="" onChange={vi.fn()} />);
    const field = screen.getByLabelText(/Six-digit code/);
    expect(field.getAttribute('inputmode')).toBe('numeric');
    expect(field.getAttribute('autocomplete')).toBe('one-time-code');
    expect(field.getAttribute('maxlength')).toBe('6');
  });

  it('gives only digits, at most six, to onChange (TC-LGN01-016-E01)', () => {
    const onChange = vi.fn();
    render(<SixDigitInput label="Code" value="" onChange={onChange} />);
    fireEvent.change(screen.getByLabelText(/Code/), { target: { value: '12 3a4-56789' } });
    expect(onChange).toHaveBeenCalledWith('123456');
  });

  it('turns a pasted code with spaces into six digits (TC-LGN01-016-J03)', () => {
    const onChange = vi.fn();
    render(<SixDigitInput label="Code" value="" onChange={onChange} />);
    fireEvent.change(screen.getByLabelText(/Code/), { target: { value: '123 456' } });
    expect(onChange).toHaveBeenCalledWith('123456');
  });

  it('shows the error and the help it is given (TC-LGN01-016-E02)', () => {
    render(<SixDigitInput label="Code" value="12" onChange={vi.fn()} error="Enter six digits." help="From your app." />);
    expect(screen.getByRole('alert').textContent).toBe('Enter six digits.');
    expect(screen.getByText('From your app.')).toBeTruthy();
  });
});

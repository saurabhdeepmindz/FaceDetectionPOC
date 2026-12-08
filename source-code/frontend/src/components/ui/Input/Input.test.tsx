/**
 * @file     src/components/ui/Input/Input.test.tsx
 * @module   Shared ui
 * @description
 *   Tests of Input.
 *   In plain words: label, error, help, markup stays text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-07
 */
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { Input } from './Input';

describe('Input', () => {
  it('ties the label to the field (TC-LGN01-015-J03)', () => {
    render(<Input label="Username" required />);
    const field = screen.getByLabelText(/Username/) as HTMLInputElement;
    expect(field.required).toBe(true);
    expect(field.className).toBe('input');
  });

  it('shows an error as an alert, marks the field and ties them together (TC-LGN01-015-E03)', () => {
    const { container } = render(<Input label="Username" error="Enter your username." />);
    expect(screen.getByRole('alert').textContent).toBe('Enter your username.');
    expect(container.querySelector('.field')?.className).toBe('field invalid');
    const field = screen.getByLabelText('Username');
    expect(field.getAttribute('aria-invalid')).toBe('true');
    expect(field.getAttribute('aria-describedby')).toBe(screen.getByRole('alert').id);
  });

  it('shows no error line when there is no error (TC-LGN01-015-J03)', () => {
    render(<Input label="Username" help="Your e-mail address." />);
    expect(screen.queryByRole('alert')).toBeNull();
    expect(screen.getByText('Your e-mail address.').className).toBe('help');
  });

  it('keeps typed markup as plain text (TC-LGN01-015-E03)', async () => {
    const { container } = render(<Input label="Username" error={'<img src=x onerror=alert(1)>'} />);
    expect(container.querySelector('img')).toBeNull();
    await userEvent.type(screen.getByLabelText('Username'), '<b>x</b>');
    expect((screen.getByLabelText('Username') as HTMLInputElement).value).toBe('<b>x</b>');
    expect(container.querySelector('b')).toBeNull();
  });

  it('gives two fields two different ids (TC-LGN01-015-J03)', () => {
    render(<><Input label="One" /><Input label="Two" /></>);
    expect(screen.getByLabelText('One').id).not.toBe(screen.getByLabelText('Two').id);
  });
});

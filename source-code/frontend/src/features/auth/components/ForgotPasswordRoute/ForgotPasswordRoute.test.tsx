/**
 * @file     src/features/auth/components/ForgotPasswordRoute/ForgotPasswordRoute.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the forgot-password route.
 *   In plain words: a request goes out and the confirmation shows; Back is passed on.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-01
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { ForgotPasswordRoute } from './ForgotPasswordRoute';

describe('ForgotPasswordRoute', () => {
  it('sends the request and shows the confirmation (TC-LGN01-020-J01)', async () => {
    const transport = vi.fn(async () => ({ status: 202, body: { accepted: true } }));
    render(<ForgotPasswordRoute onBack={vi.fn()} transport={transport} />);
    fireEvent.change(screen.getByLabelText(/Username/), { target: { value: 'meera@abc.example' } });
    fireEvent.click(screen.getByRole('button', { name: 'Ask for a reset' }));
    await waitFor(() => expect(screen.getByTestId('reset-asked')).toBeTruthy());
    expect(transport).toHaveBeenCalledWith('/admin/v1/auth/reset-requests', { username: 'meera@abc.example', kind: 'password' });
  });

  it('passes Back on and starts at the chosen kind (TC-LGN01-020-J02)', () => {
    const onBack = vi.fn();
    render(<ForgotPasswordRoute onBack={onBack} initialKind="second_factor" transport={vi.fn()} />);
    fireEvent.click(screen.getByRole('button', { name: 'Back to sign in' }));
    expect(onBack).toHaveBeenCalled();
    expect((screen.getByLabelText('What do you need to reset?') as HTMLSelectElement).value).toBe('second_factor');
  });
});

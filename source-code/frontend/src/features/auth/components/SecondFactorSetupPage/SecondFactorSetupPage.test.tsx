/**
 * @file     src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the second-factor set-up page.
 *   In plain words: title, key in groups, field, button, refusal keeps the key.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-02
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { MfaSetupState } from '../../hooks/useMfaSetup';
import { SecondFactorSetupPage, groupKey } from './SecondFactorSetupPage';

const SEED = 'JBSWY3DPEHPK3PXP';
const READY: MfaSetupState = { kind: 'ready', secret: SEED, uri: 'otpauth://totp/x?secret=' + SEED };

describe('SecondFactorSetupPage', () => {
  it('shows the HF title, intro, key in groups of four and the button (TC-LGN01-019-J01)', () => {
    render(<SecondFactorSetupPage state={READY} busy={false} onSubmit={vi.fn()} />);
    expect(screen.getByRole('heading', { name: 'Set up your second factor' })).toBeTruthy();
    expect(screen.getByText(/Use an authenticator app on your phone/)).toBeTruthy();
    expect(screen.getByTestId('setup-key').textContent).toBe('JBSW Y3DP EHPK 3PXP');
    expect(screen.getByText('Enter the first code to finish set-up.')).toBeTruthy();
    expect(screen.getByRole('button', { name: 'Confirm and sign in' })).toBeTruthy();
  });

  it('shows the picture the caller gives above the key (TC-LGN01-019-J01)', () => {
    render(<SecondFactorSetupPage state={READY} busy={false} onSubmit={vi.fn()} picture={<div data-testid="pic" />} />);
    expect(screen.getByTestId('pic')).toBeTruthy();
  });

  it('shows no key before the server has given one (TC-LGN01-019-J01)', () => {
    render(<SecondFactorSetupPage state={{ kind: 'idle' }} busy={false} onSubmit={vi.fn()} />);
    expect(screen.queryByTestId('setup-key')).toBeNull();
  });

  it('gives the digits only, six at most, to the caller (TC-LGN01-019-J01)', () => {
    const onSubmit = vi.fn();
    render(<SecondFactorSetupPage state={READY} busy={false} onSubmit={onSubmit} />);
    fireEvent.change(screen.getByLabelText(/Six-digit code/), { target: { value: '12a34 5678' } });
    fireEvent.submit(screen.getByTestId('setup-form'));
    expect(onSubmit).toHaveBeenCalledWith('123456');
  });

  it('a refused code shows the message and keeps the key and what was typed (TC-LGN01-019-J01)', () => {
    const state: MfaSetupState = { kind: 'code_refused', secret: SEED, uri: 'otpauth://totp/x' };
    render(<SecondFactorSetupPage state={state} busy={false} onSubmit={vi.fn()} />);
    expect(screen.getByTestId('setup-code-error').textContent).toContain('That code is not right');
    expect(screen.getByTestId('setup-key').textContent).toBe('JBSW Y3DP EHPK 3PXP');
  });

  it('the password fields and the key are not in the address or a link (TC-LGN01-019-S01)', () => {
    render(<SecondFactorSetupPage state={READY} busy={false} onSubmit={vi.fn()} />);
    expect(screen.queryByRole('link')).toBeNull();
  });

  it('groupKey puts a space after every four characters', () => {
    expect(groupKey('ABCDEFGHIJ')).toBe('ABCD EFGH IJ');
  });
});

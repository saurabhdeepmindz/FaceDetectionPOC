/**
 * @file     src/features/tenants/components/TenantInvitationPanel/TenantInvitationPanel.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of the invitation card on the tenant page.
 *   In plain words: Send invitation again calls the handler; each answer is said in plain words.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-03
 * @contract C-PLT01-06
 * @owasp    A01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { LinkState } from '../../hooks/useInvitationLink';
import type { ResendState } from '../../hooks/useResendInvitation';
import { TenantInvitationPanel } from './TenantInvitationPanel';

const show = (state: ResendState, onResend = vi.fn()) => {
  render(<TenantInvitationPanel state={state} busy={false} onResend={onResend} />);
  return onResend;
};

describe('TenantInvitationPanel (TC-PLT01-011-F30)', () => {
  it('calls the handler when the button is pressed', () => {
    const onResend = show({ kind: 'idle' });
    fireEvent.click(screen.getByRole('button', { name: 'Send invitation again' }));
    expect(onResend).toHaveBeenCalledTimes(1);
    expect(screen.queryByTestId('invitation-note')).toBeNull();
  });

  it('says sent, already accepted, or not sent in words', () => {
    for (const [kind, text] of [
      ['sent', 'The invitation was sent again.'],
      ['already_accepted', 'The administrator has already accepted the invitation.'],
      ['not_sent', 'The invitation could not be sent. Try again later.'],
      ['failed', 'The invitation could not be sent. Try again later.'],
    ] as const) {
      const { unmount } = render(<TenantInvitationPanel state={{ kind } as ResendState} busy={false} onResend={vi.fn()} />);
      expect(screen.getByTestId('invitation-note').textContent).toBe(text);
      unmount();
    }
  });
});

describe('TenantInvitationPanel one-time link (TC-PLT01-015-F30)', () => {
  const link = (state: LinkState, extra: Partial<{ onMake: () => void; onHide: () => void }> = {}) => ({ state, busy: false, onMake: vi.fn(), onHide: vi.fn(), ...extra });

  it('asks for a link and shows it with Copy and Hide', () => {
    const l = link({ kind: 'made', link: 'https://console.example.org/set-password?token=abc' });
    render(<TenantInvitationPanel state={{ kind: 'idle' }} busy={false} onResend={vi.fn()} link={l} />);
    fireEvent.click(screen.getByRole('button', { name: 'Make invitation link' }));
    expect(l.onMake).toHaveBeenCalledTimes(1);
    expect((screen.getByTestId('invitation-link') as HTMLInputElement).value).toBe('https://console.example.org/set-password?token=abc');
    expect((screen.getByTestId('invitation-link') as HTMLInputElement).readOnly).toBe(true);
    fireEvent.click(screen.getByRole('button', { name: 'Hide link' }));
    expect(l.onHide).toHaveBeenCalledTimes(1);
  });

  it('copies the link and says so, or says it could not copy', async () => {
    const writeText = vi.fn().mockResolvedValueOnce(undefined).mockRejectedValueOnce(new Error('no'));
    Object.assign(navigator, { clipboard: { writeText } });
    render(<TenantInvitationPanel state={{ kind: 'idle' }} busy={false} onResend={vi.fn()} link={link({ kind: 'made', link: 'https://c.example.org/set-password?token=x' })} />);
    fireEvent.click(screen.getByRole('button', { name: 'Copy link' }));
    expect((await screen.findByTestId('invitation-copy-note')).textContent).toBe('Copied.');
    fireEvent.click(screen.getByRole('button', { name: 'Copy link' }));
    await vi.waitFor(() => expect(screen.getByTestId('invitation-copy-note').textContent).toBe('Could not copy; select the link and copy it by hand.'));
    expect(writeText).toHaveBeenCalledWith('https://c.example.org/set-password?token=x');
  });

  it('says already accepted, or that the link could not be made', () => {
    for (const [kind, text] of [['already_accepted', 'The administrator has already accepted the invitation.'], ['failed', 'The link could not be made. Try again later.']] as const) {
      const { unmount } = render(<TenantInvitationPanel state={{ kind: 'idle' }} busy={false} onResend={vi.fn()} link={link({ kind } as LinkState)} />);
      expect(screen.getByTestId('invitation-link-note').textContent).toBe(text);
      unmount();
    }
  });
});

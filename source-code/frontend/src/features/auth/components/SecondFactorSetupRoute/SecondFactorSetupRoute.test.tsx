/**
 * @file     src/features/auth/components/SecondFactorSetupRoute/SecondFactorSetupRoute.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of the second-factor set-up route.
 *   In plain words: key once, page, right code goes on, ran-out step shows the notice.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-01
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SecondFactorSetupRoute } from './SecondFactorSetupRoute';

const SEED = 'JBSWY3DPEHPK3PXPJBSWY3DPEHPK3PXP';
const READY = { status: 200, body: { secret: SEED, otpauth_uri: `otpauth://totp/FaceDetectAPI:m?secret=${SEED}` } };

function transport(...answers: { status: number; body?: unknown }[]) {
  const queue = [...answers];
  return vi.fn(async () => {
    const next = queue.shift() ?? { status: 500 };
    return { status: next.status, body: next.body };
  });
}

describe('SecondFactorSetupRoute', () => {
  it('asks for the key once and shows the page with the key (TC-LGN01-019-J01)', async () => {
    const t = transport(READY);
    render(<SecondFactorSetupRoute onDone={vi.fn()} transport={t} />);
    expect(await screen.findByTestId('setup-key')).toBeTruthy();
    expect(t).toHaveBeenCalledTimes(1);
  });

  it('draws the picture the caller gives from the address (TC-LGN01-019-J01)', async () => {
    render(<SecondFactorSetupRoute onDone={vi.fn()} transport={transport(READY)} renderPicture={(uri) => <i data-testid="pic">{uri.length > 0 ? 'drawn' : ''}</i>} />);
    expect((await screen.findByTestId('pic')).textContent).toBe('drawn');
  });

  it('a right code opens the page the server named (TC-LGN01-019-J01)', async () => {
    const done = vi.fn();
    render(<SecondFactorSetupRoute onDone={done} transport={transport(READY, { status: 200, body: { role: 'tenant_admin', redirect_to: '/tenant/dashboard' } })} />);
    await screen.findByTestId('setup-key');
    fireEvent.change(screen.getByLabelText(/Six-digit code/), { target: { value: '123456' } });
    fireEvent.submit(screen.getByTestId('setup-form'));
    await waitFor(() => expect(done).toHaveBeenCalledWith('/tenant/dashboard'));
  });

  it('a step that ran out shows the one invalid-link notice (TC-LGN01-019-J01)', async () => {
    render(<SecondFactorSetupRoute onDone={vi.fn()} transport={transport({ status: 410 })} />);
    expect(await screen.findByTestId('link-invalid')).toBeTruthy();
    expect(screen.queryByTestId('setup-form')).toBeNull();
  });

  it('a server that cannot be reached shows the message and no form (TC-LGN01-019-J01)', async () => {
    render(<SecondFactorSetupRoute onDone={vi.fn()} transport={transport({ status: 503 })} />);
    expect(await screen.findByText(/could not be reached/)).toBeTruthy();
    expect(screen.queryByTestId('setup-form')).toBeNull();
  });
});

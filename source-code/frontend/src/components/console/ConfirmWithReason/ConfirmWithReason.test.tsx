/**
 * @file     src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx
 * @module   Front-end shared pieces
 * @description
 *   Unit tests of ConfirmWithReason.
 *   In plain words: the reason is required; one click is one call; the key stays the same for a retry.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/console/ConfirmWithReason/ConfirmWithReason.test.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-010
 * @subtask  ST-SEC01-010-FE-01
 */
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';

import { ApiError } from '../../../lib/api-error';
import { ConfirmWithReason, REASON_MAX } from './ConfirmWithReason';

const submit = () => screen.getByTestId('confirm-submit') as HTMLButtonElement;
const box = () => screen.getByTestId('confirm-reason') as HTMLTextAreaElement;

describe('ConfirmWithReason', () => {
  it('keeps the button off until there is a reason, and a blank reason does not count', async () => {
    const user = userEvent.setup();
    render(<ConfirmWithReason title="Remove user" onConfirm={vi.fn()} onCancel={() => {}} />);
    expect(submit().disabled).toBe(true);
    await user.type(box(), '   ');
    expect(submit().disabled).toBe(true);
    await user.type(box(), 'left the team');
    expect(submit().disabled).toBe(false);
  });

  it('sends the trimmed reason and one key', async () => {
    const user = userEvent.setup();
    const onConfirm = vi.fn().mockResolvedValue(undefined);
    render(<ConfirmWithReason title="Remove user" onConfirm={onConfirm} onCancel={() => {}} />);
    await user.type(box(), '  left the team ');
    await user.click(submit());
    expect(onConfirm).toHaveBeenCalledTimes(1);
    const [reason, key] = onConfirm.mock.calls[0];
    expect(reason).toBe('left the team');
    expect(key).toMatch(/^[0-9a-f-]{36}$/);
  });

  it('is off while sending, so a double click makes one call', async () => {
    const user = userEvent.setup();
    let finish: () => void = () => {};
    const onConfirm = vi.fn().mockReturnValue(new Promise<void>((resolve) => (finish = resolve)));
    render(<ConfirmWithReason title="Remove user" onConfirm={onConfirm} onCancel={() => {}} />);
    await user.type(box(), 'reason');
    await user.dblClick(submit());
    expect(onConfirm).toHaveBeenCalledTimes(1);
    expect(submit().disabled).toBe(true);
    expect((screen.getByTestId('confirm-cancel') as HTMLButtonElement).disabled).toBe(true);
    finish();
    await waitFor(() => expect(submit().disabled).toBe(false));
  });

  it('shows the message and hint of a failure and a retry uses the same key', async () => {
    const user = userEvent.setup();
    const onConfirm = vi.fn().mockRejectedValueOnce(new ApiError(409, 'CONFLICT', 'The user changed.', 'Reload the page.')).mockResolvedValue(undefined);
    render(<ConfirmWithReason title="Remove user" onConfirm={onConfirm} onCancel={() => {}} />);
    await user.type(box(), 'reason');
    await user.click(submit());
    expect((await screen.findByTestId('confirm-error')).textContent).toContain('The user changed. Reload the page.');
    await user.click(submit());
    expect(onConfirm.mock.calls[1][1]).toBe(onConfirm.mock.calls[0][1]);
    await waitFor(() => expect(screen.queryByTestId('confirm-error')).toBeNull());
  });

  it('shows a plain message, not the error text, when something else fails', async () => {
    const user = userEvent.setup();
    render(<ConfirmWithReason title="Remove user" onConfirm={vi.fn().mockRejectedValue(new Error('SQL secret detail'))} onCancel={() => {}} />);
    await user.type(box(), 'reason');
    await user.click(submit());
    const text = (await screen.findByTestId('confirm-error')).textContent ?? '';
    expect(text).toContain('did not complete');
    expect(text).not.toContain('SQL');
  });

  it('makes a new key for each open dialog', async () => {
    const user = userEvent.setup();
    const keys: string[] = [];
    const onConfirm = vi.fn(async (_reason: string, key: string) => void keys.push(key));
    for (let i = 0; i < 2; i += 1) {
      const view = render(<ConfirmWithReason title="Remove user" onConfirm={onConfirm} onCancel={() => {}} />);
      await user.type(box(), 'reason');
      await user.click(submit());
      view.unmount();
    }
    expect(new Set(keys).size).toBe(2);
  });

  it('limits the reason, prints the title as text and cancels', async () => {
    const user = userEvent.setup();
    const onCancel = vi.fn();
    render(<ConfirmWithReason title={'<img src=x onerror=alert(1)>'} onConfirm={vi.fn()} onCancel={onCancel} />);
    expect(box().maxLength).toBe(REASON_MAX);
    expect(screen.getByRole('dialog').querySelector('img')).toBeNull();
    await user.click(screen.getByTestId('confirm-cancel'));
    expect(onCancel).toHaveBeenCalledTimes(1);
  });
});

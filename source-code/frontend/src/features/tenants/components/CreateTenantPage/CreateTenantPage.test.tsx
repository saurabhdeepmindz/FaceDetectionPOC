/**
 * @file     src/features/tenants/components/CreateTenantPage/CreateTenantPage.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of CreateTenantPage.
 *   In plain words: four sections, field messages, banners, region rule, one submit, cancel.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-03
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { CreateTenantState } from '../../hooks/useCreateTenant';
import { CreateTenantPage } from './CreateTenantPage';

function setup(state: CreateTenantState = { kind: 'idle' }, busy = false) {
  const onSubmit = vi.fn();
  const onCancel = vi.fn();
  render(<CreateTenantPage state={state} busy={busy} onSubmit={onSubmit} onCancel={onCancel} />);
  return { onSubmit, onCancel };
}
const type = (label: RegExp, value: string) => fireEvent.change(screen.getByLabelText(label), { target: { value } });

describe('CreateTenantPage', () => {
  it('shows the title and the four sections with the starting limits filled in (TC-PLT01-010-J01)', () => {
    setup();
    expect(screen.getByRole('heading', { level: 1, name: 'Create Tenant' })).toBeTruthy();
    for (const s of ['Company', 'Delivery', 'Starting limits', 'First administrator']) expect(screen.getByRole('heading', { level: 2, name: s })).toBeTruthy();
    expect((screen.getByLabelText(/Requests per minute/) as HTMLInputElement).value).toBe('60');
    expect((screen.getByLabelText(/Monthly check allowance/) as HTMLInputElement).value).toBe('300000');
    expect(screen.queryByTestId('create-tenant-banner')).toBeNull();
  });

  it('hands the typed values to the parent once (TC-PLT01-010-J04)', () => {
    const { onSubmit } = setup();
    type(/Company name/, 'Alpha Industries');
    type(/Short code/, 'ALPHA');
    type(/Primary contact name/, 'R. Menon');
    type(/First administrator, name/, 'Asha Rao');
    type(/First administrator, e-mail/, 'asha@example.com');
    fireEvent.click(screen.getByRole('button', { name: 'Create tenant' }));
    expect(onSubmit).toHaveBeenCalledTimes(1);
    expect(onSubmit.mock.calls[0][0]).toMatchObject({ name: 'Alpha Industries', shortCode: 'ALPHA', deliveryType: 'cloud_hosted', region: 'ap-south-1', adminEmail: 'asha@example.com' });
  });

  it('turns the region off and empty for an on-premise tenant (TC-PLT01-010-J02)', () => {
    const { onSubmit } = setup();
    expect((screen.getByLabelText(/Region/) as HTMLSelectElement).disabled).toBe(false);
    fireEvent.change(screen.getByLabelText(/Deployment type/), { target: { value: 'on_premise' } });
    const region = screen.getByLabelText(/Region/) as HTMLSelectElement;
    expect(region.disabled).toBe(true);
    expect(region.value).toBe('');
    fireEvent.click(screen.getByRole('button', { name: 'Create tenant' }));
    expect(onSubmit.mock.calls[0][0].deliveryType).toBe('on_premise');
  });

  it('shows the banner and a message under each wrong field (TC-PLT01-010-E01)', () => {
    setup({ kind: 'invalid', fields: { name: 'Enter the company name.', shortCode: 'Enter a short code.' } });
    expect(screen.getByTestId('create-tenant-banner').textContent).toContain('Please correct the highlighted fields');
    expect(screen.getByText('Enter the company name.')).toBeTruthy();
    expect(screen.getByText('Enter a short code.')).toBeTruthy();
    expect(document.querySelectorAll('.field.invalid')).toHaveLength(2);
  });

  it('names the tenant that holds the short code and says nothing was created (TC-PLT01-010-E02)', () => {
    setup({ kind: 'duplicate', otherName: 'ABC Industries' });
    expect(screen.getByTestId('create-tenant-banner').textContent).toContain('Short code already in use');
    expect(screen.getByTestId('create-tenant-banner').textContent).toContain('nothing was created');
    expect(screen.getByText(/is already used by ABC Industries\. Choose another\./)).toBeTruthy();
  });

  it('shows a plain banner for a failure and for a refused role (TC-PLT01-010-E04)', () => {
    const { unmount } = render(<CreateTenantPage state={{ kind: 'failed' }} busy={false} onSubmit={vi.fn()} onCancel={vi.fn()} />);
    expect(screen.getByTestId('create-tenant-banner').textContent).toContain('Nothing was created');
    unmount();
    render(<CreateTenantPage state={{ kind: 'forbidden' }} busy={false} onSubmit={vi.fn()} onCancel={vi.fn()} />);
    expect(screen.getByTestId('create-tenant-banner').textContent).toContain('Only the Platform Super Administrator');
  });

  it('does not submit again while busy and leaves on Cancel without a call (TC-PLT01-010-J05)', () => {
    const { onSubmit, onCancel } = setup({ kind: 'idle' }, true);
    expect((screen.getByRole('button', { name: 'Create tenant' }) as HTMLButtonElement).disabled).toBe(true);
    fireEvent.submit(document.querySelector('form') as HTMLFormElement);
    expect(onSubmit).not.toHaveBeenCalled();
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(onCancel).toHaveBeenCalledTimes(1);
  });

  it('shows hostile text as text, not as markup (TC-PLT01-010-E03)', () => {
    setup({ kind: 'duplicate', otherName: '<img src=x onerror=alert(1)>' });
    expect(document.querySelector('img')).toBeNull();
    expect(screen.getByText(/<img src=x onerror=alert\(1\)>/)).toBeTruthy();
  });
});

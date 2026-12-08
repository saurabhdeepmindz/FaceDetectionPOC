/**
 * @file     src/features/tenants/hooks/useCreateTenant.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of useCreateTenant.
 *   In plain words: one call for each submit, a fresh key, local checks first.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-05
 */
import { act, renderHook } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { EMPTY_FORM } from '../schemas/tenantSchema';
import type { TenantFormValues } from '../schemas/tenantSchema';
import { newIdempotencyKey, useCreateTenant } from './useCreateTenant';

const good: TenantFormValues = { ...EMPTY_FORM, name: 'Alpha', shortCode: 'ALPHA', primaryContact: 'R', adminName: 'Asha', adminEmail: 'asha@example.com' };
const created = { kind: 'created' as const, tenant: { id: 'x' } as never };

describe('useCreateTenant', () => {
  it('does not call the server for a form that is not good, and names the fields (TC-PLT01-010-E01)', async () => {
    const createTenant = vi.fn();
    const { result } = renderHook(() => useCreateTenant({ createTenant }));
    await act(() => result.current.submit({ ...good, name: '' }));
    expect(createTenant).not.toHaveBeenCalled();
    expect(result.current.state).toEqual({ kind: 'invalid', fields: { name: 'Enter the company name.' } });
  });

  it('sends a good form once with a key and keeps the answer (TC-PLT01-010-J04)', async () => {
    const createTenant = vi.fn(async (_body: unknown, _key: string) => created);
    const { result } = renderHook(() => useCreateTenant({ createTenant }, () => 'key-0001-abcdef'));
    await act(() => result.current.submit(good));
    expect(createTenant).toHaveBeenCalledTimes(1);
    expect(createTenant.mock.calls[0][1]).toBe('key-0001-abcdef');
    expect(result.current.state.kind).toBe('created');
  });

  it('ignores a second submit while the first is running (TC-PLT01-010-E04)', async () => {
    let release: (v: typeof created) => void = () => {};
    const createTenant = vi.fn(() => new Promise<typeof created>((r) => (release = r)));
    const { result } = renderHook(() => useCreateTenant({ createTenant }));
    let first: Promise<void> = Promise.resolve();
    act(() => {
      first = result.current.submit(good);
    });
    await act(() => result.current.submit(good));
    expect(createTenant).toHaveBeenCalledTimes(1);
    expect(result.current.busy).toBe(true);
    await act(async () => {
      release(created);
      await first;
    });
    expect(result.current.busy).toBe(false);
  });

  it('makes a fresh key for each submit (TC-PLT01-010-J05)', async () => {
    const keys = ['key-0000001-a', 'key-0000002-b'];
    const createTenant = vi.fn(async (_body: unknown, _key: string) => ({ kind: 'failed' as const }));
    const { result } = renderHook(() => useCreateTenant({ createTenant }, () => keys.shift() as string));
    await act(() => result.current.submit(good));
    await act(() => result.current.submit(good));
    expect(createTenant.mock.calls.map((c) => c[1])).toEqual(['key-0000001-a', 'key-0000002-b']);
    expect(newIdempotencyKey()).not.toBe(newIdempotencyKey());
    expect(newIdempotencyKey()).toMatch(/^[0-9a-f-]{36}$/);
  });

  it('turns a thrown error into a plain failure and lets the person try again (TC-PLT01-010-E04)', async () => {
    const createTenant = vi.fn().mockRejectedValueOnce(new Error('boom')).mockResolvedValueOnce(created);
    const { result } = renderHook(() => useCreateTenant({ createTenant }));
    await act(() => result.current.submit(good));
    expect(result.current.state).toEqual({ kind: 'failed' });
    await act(() => result.current.submit(good));
    expect(result.current.state.kind).toBe('created');
  });
});

/**
 * @file     src/features/auth/services/auth.service.test.ts
 * @module   Front-end shared pieces
 * @description
 *   Unit tests of the AuthService, the sign-in schema and the session store.
 *   In plain words: one message for every failure, no token in the store, the state is cleared on sign-out.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/features/auth/services/auth.service.test.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-016, US-SEC01-015
 * @subtask  ST-SEC01-016-FE-01
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';

import { MFA_FAILED, SIGN_IN_FAILED } from '../constants/signInMessages';
import { signInSchema } from '../schemas/signInSchema';
import { sessionStore } from '../../../store/sessionStore';
import { AuthService } from './auth.service';

const DONE = { role: 'tenant_admin', redirect_to: '/dashboard' };
const form = { username: 'admin', password: 'a-long-pass-phrase' };

beforeEach(() => sessionStore.clear());

describe('AuthService.signIn', () => {
  it('goes to the login route and asks for the code, storing nothing yet', async () => {
    const request = vi.fn(async (_path: string, _init: { method: string; body?: string }) => ({ status: 200, body: { mfa_required: true } as unknown }));
    expect(await new AuthService(request).signIn(form)).toEqual({ ok: true, mfaRequired: true });
    expect(request.mock.calls[0][0]).toBe('/admin/v1/auth/login');
    expect(JSON.parse(request.mock.calls[0][1].body!)).toEqual(form);
    expect(sessionStore.get()).toBeNull();
  });

  it('never accepts a session from step 1 (the server gives none), so a success body without mfa_required is a failure', async () => {
    const svc = new AuthService(async () => ({ status: 200, body: { ...DONE, access_token: 'tok' } }));
    expect(await svc.signIn(form)).toEqual({ ok: false, message: SIGN_IN_FAILED });
    expect(sessionStore.get()).toBeNull();
  });

  it.each([401, 403, 423, 429, 500])('shows the one message for status %i', async (status) => {
    const svc = new AuthService(async () => ({ status, body: { detail: 'locked for 15 minutes' } }));
    expect(await svc.signIn(form)).toEqual({ ok: false, message: SIGN_IN_FAILED });
  });

  it('shows the same message when the network fails or the form is invalid, and sends nothing for an invalid form', async () => {
    const down = new AuthService(async () => { throw new Error('offline'); });
    expect(await down.signIn(form)).toEqual({ ok: false, message: SIGN_IN_FAILED });
    const request = vi.fn();
    expect(await new AuthService(request).signIn({ username: '', password: 'x' })).toEqual({ ok: false, message: SIGN_IN_FAILED });
    expect(await new AuthService(request).signIn({ ...form, role: 10001 })).toEqual({ ok: false, message: SIGN_IN_FAILED });
    expect(request).not.toHaveBeenCalled();
  });
});

describe('AuthService second factor, sign-out, refresh', () => {
  it('posts the six digits to the code route and keeps only the role', async () => {
    const request = vi.fn(async (_path: string, _init: { method: string; body?: string }) => ({ status: 200, body: { ...DONE, access_token: 'tok' } as unknown }));
    expect(await new AuthService(request).verifyMfa('123456')).toEqual({ ok: true, mfaRequired: false, redirectTo: '/dashboard' });
    expect(request.mock.calls[0][0]).toBe('/admin/v1/auth/code');
    expect(sessionStore.get()).toEqual({ role: 'tenant_admin' });
  });

  it.each(['12345', '1234567', 'abcdef', '', ' 123456', 123456, null])('does not send a bad code %s', async (code) => {
    const request = vi.fn();
    expect(await new AuthService(request).verifyMfa(code)).toEqual({ ok: false, message: MFA_FAILED });
    expect(request).not.toHaveBeenCalled();
  });

  it('shows one message when the code is refused or the answer is odd', async () => {
    expect(await new AuthService(async () => ({ status: 401, body: {} })).verifyMfa('123456')).toEqual({ ok: false, message: MFA_FAILED });
    for (const body of [{ role: 'root', redirect_to: '/dashboard' }, { role: 'tenant_admin', redirect_to: 'https://evil.example' }, {}]) {
      expect(await new AuthService(async () => ({ status: 200, body })).verifyMfa('123456')).toEqual({ ok: false, message: MFA_FAILED });
    }
    expect(sessionStore.get()).toBeNull();
  });

  it('clears the state on sign-out even when the server cannot be reached', async () => {
    sessionStore.set({ role: 'tenant_viewer' });
    await new AuthService(async () => { throw new Error('offline'); }).signOut();
    expect(sessionStore.get()).toBeNull();
  });

  it('refresh keeps the state when renewed, and a refused refresh clears it', async () => {
    sessionStore.set({ role: 'tenant_viewer' });
    expect(await new AuthService(async () => ({ status: 200, body: {} })).refresh()).toBe(true);
    expect(sessionStore.get()).toEqual({ role: 'tenant_viewer' });
    expect(await new AuthService(async () => ({ status: 401, body: {} })).refresh()).toBe(false);
    expect(sessionStore.get()).toBeNull();
  });
});

describe('sign-in schema and session store', () => {
  it('checks the form', () => {
    expect(signInSchema.safeParse(form).success).toBe(true);
    expect(signInSchema.safeParse({ ...form, extra: 1 }).success).toBe(false);
    expect(signInSchema.safeParse({ username: 'a\u0000b', password: 'x' }).success).toBe(false);
    expect(signInSchema.safeParse({ username: 'a'.repeat(255), password: 'x' }).success).toBe(false);
  });

  it('keeps only the role, is frozen and notifies listeners', () => {
    const seen = vi.fn();
    const off = sessionStore.subscribe(seen);
    sessionStore.set({ role: 'tenant_admin', userId: 'u', token: 'x' } as never);
    expect(Object.keys(sessionStore.get()!)).toEqual(['role']);
    expect(Object.isFrozen(sessionStore.get())).toBe(true);
    sessionStore.clear();
    off();
    sessionStore.clear();
    expect(seen).toHaveBeenCalledTimes(2);
  });
});

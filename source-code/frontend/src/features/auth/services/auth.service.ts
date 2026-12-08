/**
 * @file     src/features/auth/services/auth.service.ts
 * @module   Front-end shared pieces
 * @description
 *   Sign-in, second factor, sign-out and refresh over an injected request function; every failure shows one message.
 *   In plain words: one message for every failed sign-in; the store keeps user, role, tenant, expiry, never a token.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/features/auth/services/auth.service.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-016, US-SEC01-015
 * @subtask  ST-SEC01-016-FE-01
 */
import { MFA_FAILED, SESSION_ENDED, SIGN_IN_FAILED } from '../constants/signInMessages';
import { parseCode } from '../schemas/codeSchema';
import { signInSchema } from '../schemas/signInSchema';
import { readSignedIn } from '../types/auth.types';
import { sessionStore } from '../../../store/sessionStore';

export type Request = (path: string, init: { method: string; body?: string }) => Promise<{ status: number; body: unknown }>;
export type AuthResult = { ok: true; mfaRequired: boolean; redirectTo?: string } | { ok: false; message: string };

/** The login and code paths are the ones the admin API serves; sign-out and refresh follow when their routes are built. */
const PATHS = {
  signIn: '/admin/v1/auth/login',
  secondFactor: '/admin/v1/auth/code',
  signOut: '/admin/v1/auth/logout',
  refresh: '/admin/v1/auth/refresh',
} as const;

/**
 * @class AuthService
 * @story US-SEC01-016, US-SEC01-015, US-LGN01-015
 * @subtask ST-SEC01-016-FE-01
 * In plain words: any failure shows the one message, whatever the cause; the store never gets a token. Step 1 succeeds only on a clear
 * `mfa_required`; step 2 only on a known role and a page of this site. The server sends nothing else about the person.
 */
export class AuthService {
  constructor(private readonly request: Request) {}

  async signIn(form: unknown): Promise<AuthResult> {
    const parsed = signInSchema.safeParse(form);
    if (!parsed.success) return { ok: false, message: SIGN_IN_FAILED };
    try {
      const res = await this.request(PATHS.signIn, { method: 'POST', body: JSON.stringify(parsed.data) });
      const b = (res.body ?? {}) as Record<string, unknown>;
      if (res.status === 200 && b.mfa_required === true) return { ok: true, mfaRequired: true };
      return { ok: false, message: SIGN_IN_FAILED };
    } catch {
      return { ok: false, message: SIGN_IN_FAILED };
    }
  }

  async verifyMfa(code: unknown): Promise<AuthResult> {
    const clean = parseCode(code);
    if (clean === null) return { ok: false, message: MFA_FAILED };
    try {
      const res = await this.request(PATHS.secondFactor, { method: 'POST', body: JSON.stringify({ code: clean }) });
      const done = res.status === 200 ? readSignedIn(res.body) : null;
      if (!done) return { ok: false, message: MFA_FAILED };
      sessionStore.set({ role: done.role });
      return { ok: true, mfaRequired: false, redirectTo: done.redirectTo };
    } catch {
      return { ok: false, message: MFA_FAILED };
    }
  }

  /** Always clears the screen state, even when the server cannot be reached. */
  async signOut(): Promise<void> {
    try {
      await this.request(PATHS.signOut, { method: 'POST' });
    } catch {
      /* the state is cleared below either way */
    } finally {
      sessionStore.clear();
    }
  }

  /** True when the server renewed the session; a refused refresh clears the screen state. */
  async refresh(): Promise<boolean> {
    try {
      const res = await this.request(PATHS.refresh, { method: 'POST' });
      if (res.status === 200) return true;
    } catch {
      /* falls through to the ended session */
    }
    sessionStore.clear();
    return false;
  }
}

export { SESSION_ENDED };

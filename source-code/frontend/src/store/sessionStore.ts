/**
 * @file     src/store/sessionStore.ts
 * @module   Front-end shared pieces
 * @description
 *   Keeps who is signed in on the screen: user, role, tenant and expiry. Never a token.
 *   In plain words: the page knows who you are, never the secret that proves it (that stays in the HttpOnly cookie).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/store/sessionStore.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-016, US-SEC01-015
 * @subtask  ST-SEC01-016-FE-01
 */
import type { AuthRole } from '../features/auth/types/auth.types';

export type SessionView = {
  readonly role: AuthRole;
};

const ALLOWED: ReadonlyArray<keyof SessionView> = ['role'];

let current: SessionView | null = null;
const listeners = new Set<() => void>();

function emit(): void {
  listeners.forEach((fn) => fn());
}

export const sessionStore = {
  get(): SessionView | null {
    return current;
  },
  /** Copies only the allowed field (the role name; the server sends nothing else), so a token that slipped into the input is dropped. */
  set(view: SessionView): void {
    const next = {} as Record<string, unknown>;
    for (const key of ALLOWED) next[key] = view[key];
    current = Object.freeze(next) as SessionView;
    emit();
  },
  clear(): void {
    current = null;
    emit();
  },
  subscribe(fn: () => void): () => void {
    listeners.add(fn);
    return () => listeners.delete(fn);
  },
};

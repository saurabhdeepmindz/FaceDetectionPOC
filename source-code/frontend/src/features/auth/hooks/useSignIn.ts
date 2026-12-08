/**
 * @file     src/features/auth/hooks/useSignIn.ts
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: step 1 of the sign-in: checks the two fields, calls the login route and tells the page what happened; it keeps no password.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useSignIn.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-18
 * @contract C-LGN01-01
 */
import { useCallback, useRef, useState } from 'react';

import { CONSOLE_HEADER } from '../../../lib/api-client';

import { signInSchema } from '../schemas/signInSchema';
import { readAttemptsLeft } from '../types/auth.types';

export const LOGIN_PATH = '/admin/v1/auth/login';

export interface TransportAnswer {
  status: number;
  body: unknown;
}
export type AuthTransport = (path: string, body: unknown) => Promise<TransportAnswer>;

export type SignInState =
  | { kind: 'idle' }
  | { kind: 'invalid' }
  | { kind: 'code_needed' }
  | { kind: 'refused'; attemptsLeft: number | null }
  | { kind: 'throttled' }
  | { kind: 'step_expired' }
  | { kind: 'unreachable' };

/** The call of the sign-in routes: same site, cookies included, the console header on; status 0 means it was not reached. */
export const postAuth: AuthTransport = async (path, body) => {
  try {
    const response = await fetch(path, {
      method: 'POST',
      credentials: 'include',
      headers: { Accept: 'application/json', 'Content-Type': 'application/json', [CONSOLE_HEADER]: '1' },
      body: JSON.stringify(body),
    });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

function read(answer: TransportAnswer): SignInState {
  if (answer.status === 429) return { kind: 'throttled' };
  if (answer.status === 0 || answer.status >= 500) return { kind: 'unreachable' };
  const ok = answer.status === 200 && typeof answer.body === 'object' && answer.body !== null && (answer.body as Record<string, unknown>).mfa_required === true;
  if (ok) return { kind: 'code_needed' };
  return { kind: 'refused', attemptsLeft: readAttemptsLeft(answer.body) };
}

/**
 * @class useSignIn
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-18
 * @contract C-LGN01-01
 * In plain words: `submit(username, password)` checks the fields, posts them once, and sets `state`; only a clear `mfa_required` answer opens the code step.
 */
export function useSignIn(transport: AuthTransport = postAuth) {
  const [state, setState] = useState<SignInState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const running = useRef(false);

  const submit = useCallback(
    async (username: string, password: string): Promise<void> => {
      if (running.current) return;
      const parsed = signInSchema.safeParse({ username, password });
      if (!parsed.success) {
        setState({ kind: 'invalid' });
        return;
      }
      running.current = true;
      setBusy(true);
      try {
        setState(read(await transport(LOGIN_PATH, parsed.data)));
      } finally {
        running.current = false;
        setBusy(false);
      }
    },
    [transport],
  );

  /** Back to step 1: after Back, or when the step-1 pass ran out (then the page says so). */
  const restart = useCallback((expired = false) => setState(expired ? { kind: 'step_expired' } : { kind: 'idle' }), []);

  return { state, busy, submit, restart };
}

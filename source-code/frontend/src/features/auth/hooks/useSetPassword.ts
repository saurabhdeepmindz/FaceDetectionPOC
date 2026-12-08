/**
 * @file     src/features/auth/hooks/useSetPassword.ts
 * @module   Sign-in
 * @description
 *   Sends the new password after the link check.
 *   In plain words: `submit` checks the two fields, posts them once and reads the answer: the next step, the rule the server broke, an ended link, or a slowdown.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useSetPassword.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-07
 * @contract C-LGN01-07
 * @owasp   A07 AC-SEC-LGN-01-06
 */
import { useCallback, useRef, useState } from 'react';

import { isPasswordRule, parseSetPassword } from '../schemas/setPasswordSchema';
import type { PasswordRule } from '../schemas/setPasswordSchema';
import { postAuth } from './useSignIn';
import type { AuthTransport } from './useSignIn';

export const SET_CREDENTIAL_PATH = '/admin/v1/auth/password/set';

export type SetPasswordNext = 'set_up_app' | 'sign_in';

export type SetPasswordState =
  | { kind: 'idle' }
  | { kind: 'broken'; rule: PasswordRule }
  | { kind: 'refused'; rule: PasswordRule | null }
  | { kind: 'link_invalid' }
  | { kind: 'done'; nextStep: SetPasswordNext }
  | { kind: 'throttled' }
  | { kind: 'unreachable' };

function firstRule(body: unknown): PasswordRule | null {
  const error = typeof body === 'object' && body !== null ? (body as Record<string, unknown>).error : undefined;
  const fields = typeof error === 'object' && error !== null ? (error as Record<string, unknown>).fields : undefined;
  const first = Array.isArray(fields) ? (fields[0] as Record<string, unknown> | undefined) : undefined;
  return first && isPasswordRule(first.rule) ? first.rule : null;
}

function read(status: number, body: unknown): SetPasswordState {
  if (status === 429) return { kind: 'throttled' };
  if (status === 0 || status >= 500) return { kind: 'unreachable' };
  if (status === 410) return { kind: 'link_invalid' };
  if (status === 200) {
    const next = typeof body === 'object' && body !== null ? (body as Record<string, unknown>).next_step : undefined;
    return next === 'set_up_app' || next === 'sign_in' ? { kind: 'done', nextStep: next } : { kind: 'refused', rule: null };
  }
  return { kind: 'refused', rule: firstRule(body) };
}

/**
 * @class useSetPassword
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-07
 * @contract C-LGN01-07
 * @owasp A07 AC-SEC-LGN-01-06
 * In plain words: `submit(newPassword, repeat)` first checks the fields here (`broken`, no call); otherwise it posts them once and sets `state`: `done` with the next step
 * (the app, or sign-in after a password reset), `refused` with the rule the server names (the earlier password stays), `link_invalid` (the link or the step ran out),
 * `throttled` or `unreachable`. A second click while one call runs does nothing. The passwords are kept in no state and no log.
 */
export function useSetPassword(transport: AuthTransport = postAuth) {
  const [state, setState] = useState<SetPasswordState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const running = useRef(false);

  const submit = useCallback(
    async (newPassword: string, repeat: string): Promise<void> => {
      if (running.current) return;
      const parsed = parseSetPassword({ newPassword, repeat });
      if (!parsed.ok) {
        setState({ kind: 'broken', rule: parsed.rule });
        return;
      }
      running.current = true;
      setBusy(true);
      try {
        const answer = await transport(SET_CREDENTIAL_PATH, parsed.body);
        setState(read(answer.status, answer.body));
      } finally {
        running.current = false;
        setBusy(false);
      }
    },
    [transport],
  );

  return { state, busy, submit };
}

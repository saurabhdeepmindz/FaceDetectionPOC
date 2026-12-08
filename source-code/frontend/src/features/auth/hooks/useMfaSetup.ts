/**
 * @file     src/features/auth/hooks/useMfaSetup.ts
 * @module   Sign-in
 * @description
 *   Starts the authenticator-app set-up and registers the first code.
 *   In plain words: `start` asks the server once for the secret and the otpauth address; `register(code)` sends the six digits; the secret lives in this hook's state only and is shown once.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useMfaSetup.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-05
 * @contract C-LGN01-08
 * @owasp   A07 AC-SEC-LGN-01-08
 */
import { useCallback, useRef, useState } from 'react';

import { sessionStore } from '../../../store/sessionStore';
import { parseCode } from '../schemas/codeSchema';
import { type AuthRole, readSignedIn } from '../types/auth.types';
import { type AuthTransport, postAuth } from './useSignIn';

export const MFA_SETUP_PATH = '/admin/v1/auth/mfa/setup';
export const MFA_REGISTER_PATH = '/admin/v1/auth/mfa/register';
const SECRET = /^[A-Z2-7]{16,128}$/;
const OTPAUTH = /^otpauth:\/\/totp\/[^\s]{1,512}$/;

export type MfaSetupState =
  | { kind: 'idle' }
  | { kind: 'ready'; secret: string; uri: string }
  | { kind: 'invalid'; secret: string; uri: string }
  | { kind: 'code_refused'; secret: string; uri: string }
  | { kind: 'done'; role: AuthRole; redirectTo: string }
  | { kind: 'link_invalid' }
  | { kind: 'throttled'; secret?: string; uri?: string }
  | { kind: 'unreachable'; secret?: string; uri?: string };

function errorCode(body: unknown): string | undefined {
  const error = typeof body === 'object' && body !== null ? (body as Record<string, unknown>).error : undefined;
  const code = typeof error === 'object' && error !== null ? (error as Record<string, unknown>).code : undefined;
  return typeof code === 'string' ? code : undefined;
}

function readSetup(status: number, body: unknown): MfaSetupState {
  if (status === 429) return { kind: 'throttled' };
  if (status === 200) {
    const data = typeof body === 'object' && body !== null ? (body as Record<string, unknown>) : {};
    const secret = typeof data.secret === 'string' && SECRET.test(data.secret) ? data.secret : null;
    const uri = typeof data.otpauth_uri === 'string' && OTPAUTH.test(data.otpauth_uri) ? data.otpauth_uri : null;
    return secret && uri ? { kind: 'ready', secret, uri } : { kind: 'unreachable' };
  }
  if (status === 410) return { kind: 'link_invalid' };
  return { kind: 'unreachable' };
}

/**
 * @class useMfaSetup
 * @story US-LGN01-019
 * @subtask ST-LGN01-019-FE-05
 * @contract C-LGN01-08
 * @owasp A07 AC-SEC-LGN-01-08
 * In plain words: `start()` runs once (a second call does nothing) and sets `ready` with the secret and the address for the picture; `register(code)` checks the six digits here first (`invalid`, no call),
 * then posts them once: `done` with the role and the page of this site, `code_refused` (the page stays, the secret stays), `link_invalid` (the step ran out), `throttled` or `unreachable`.
 * The secret is kept in this state only: not stored, not logged, not in the address.
 */
export function useMfaSetup(transport: AuthTransport = postAuth) {
  const [state, setState] = useState<MfaSetupState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const started = useRef(false);
  const running = useRef(false);

  const start = useCallback(async (): Promise<void> => {
    if (started.current) return;
    started.current = true;
    const answer = await transport(MFA_SETUP_PATH, {});
    setState(readSetup(answer.status, answer.body));
  }, [transport]);

  const register = useCallback(
    async (code: string): Promise<void> => {
      if (running.current || state.kind === 'idle' || state.kind === 'done' || state.kind === 'link_invalid') return;
      const held = 'secret' in state && state.secret ? { secret: state.secret, uri: state.uri ?? '' } : null;
      if (!held) return;
      const clean = parseCode(code);
      if (clean === null) {
        setState({ kind: 'invalid', ...held });
        return;
      }
      running.current = true;
      setBusy(true);
      try {
        const answer = await transport(MFA_REGISTER_PATH, { code: clean });
        if (answer.status === 200) {
          const done = readSignedIn(answer.body);
          if (done) {
            sessionStore.set({ role: done.role });
            setState({ kind: 'done', ...done });
          } else setState({ kind: 'unreachable', ...held });
        } else if (answer.status === 410) setState({ kind: 'link_invalid' });
        else if (answer.status === 429) setState({ kind: 'throttled', ...held });
        else if (answer.status === 0 || answer.status >= 500) setState({ kind: 'unreachable', ...held });
        else setState(errorCode(answer.body) === 'INVALID_CODE' || answer.status === 401 ? { kind: 'code_refused', ...held } : { kind: 'invalid', ...held });
      } finally {
        running.current = false;
        setBusy(false);
      }
    },
    [transport, state],
  );

  return { state, busy, start, register };
}

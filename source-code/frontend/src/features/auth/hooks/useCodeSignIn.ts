/**
 * @file     src/features/auth/hooks/useCodeSignIn.ts
 * @module   Sign-in
 * @description
 *   Administrator enters the six-digit code and signs in.
 *   In plain words: step 2 of the sign-in: checks the code, calls the code route and tells the page what happened; it opens only a page of this site.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useCodeSignIn.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-04
 * @contract C-LGN01-02
 */
import { useCallback, useRef, useState } from 'react';

import { sessionStore } from '../../../store/sessionStore';
import { parseCode } from '../schemas/codeSchema';
import { type AuthRole, readAttemptsLeft, readSignedIn } from '../types/auth.types';
import { type AuthTransport, postAuth } from './useSignIn';

export const CODE_PATH = '/admin/v1/auth/code';

export type CodeState =
  | { kind: 'idle' }
  | { kind: 'invalid' }
  | { kind: 'code_refused'; attemptsLeft: number | null }
  | { kind: 'step_expired' }
  | { kind: 'signed_in'; role: AuthRole; redirectTo: string }
  | { kind: 'throttled' }
  | { kind: 'unreachable' };

function signedIn(body: unknown): CodeState {
  const done = readSignedIn(body);
  if (!done) return { kind: 'unreachable' };
  sessionStore.set({ role: done.role }); // the screens ask this (the role only) to hide what the person may not use; the server decides again
  return { kind: 'signed_in', ...done };
}

function read(status: number, body: unknown): CodeState {
  if (status === 200) return signedIn(body);
  if (status === 429) return { kind: 'throttled' };
  if (status === 401) {
    const code = typeof body === 'object' && body !== null ? (body as Record<string, unknown>).code : undefined;
    return code === 'INVALID_CODE' ? { kind: 'code_refused', attemptsLeft: readAttemptsLeft(body) } : { kind: 'step_expired' };
  }
  return { kind: 'unreachable' };
}

/**
 * @class useCodeSignIn
 * @story US-LGN01-016
 * @subtask ST-LGN01-016-FE-04
 * @contract C-LGN01-02
 * In plain words: `submit(code)` posts the six digits once (with the page to return to, if any) and sets `state`; a signed-in answer is used only
 * when the role is known and the page is an address of this site.
 */
export function useCodeSignIn(transport: AuthTransport = postAuth, returnTo?: string) {
  const [state, setState] = useState<CodeState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const running = useRef(false);

  const submit = useCallback(
    async (code: string): Promise<void> => {
      if (running.current) return;
      const clean = parseCode(code);
      if (clean === null) {
        setState({ kind: 'invalid' });
        return;
      }
      running.current = true;
      setBusy(true);
      try {
        const answer = await transport(CODE_PATH, returnTo ? { code: clean, return_to: returnTo } : { code: clean });
        setState(read(answer.status, answer.body));
      } finally {
        running.current = false;
        setBusy(false);
      }
    },
    [transport, returnTo],
  );

  return { state, busy, submit };
}

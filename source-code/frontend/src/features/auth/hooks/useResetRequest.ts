/**
 * @file     src/features/auth/hooks/useResetRequest.ts
 * @module   Sign-in
 * @description
 *   Asks for a password or app reset.
 *   In plain words: `submit(username, kind)` checks the form here, posts it once and shows the same confirmation for every username; a limit and a lost connection have their own messages.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-04
 * @contract C-LGN01-10
 * @owasp   A07 AC-SEC-LGN-01-03
 */
import { useCallback, useRef, useState } from 'react';

import { parseResetRequest } from '../schemas/resetRequestSchema';
import { postAuth } from './useSignIn';
import type { AuthTransport } from './useSignIn';

export const RESET_REQUEST_PATH = '/admin/v1/auth/reset-requests';

export type ResetRequestState =
  | { kind: 'idle' }
  | { kind: 'invalid' }
  | { kind: 'asked' }
  | { kind: 'throttled' }
  | { kind: 'unreachable' };

function read(status: number): ResetRequestState {
  if (status === 202) return { kind: 'asked' };
  if (status === 429) return { kind: 'throttled' };
  if (status === 400) return { kind: 'invalid' };
  return { kind: 'unreachable' };
}

/**
 * @class useResetRequest
 * @story US-LGN01-020
 * @subtask ST-LGN01-020-FE-04
 * @contract C-LGN01-10
 * @owasp A07 AC-SEC-LGN-01-03
 * In plain words: `state` is `invalid` (no call was made, or the server refused the form), `asked` (the same for a known and an unknown username), `throttled` or `unreachable`.
 * A second click while one call runs does nothing. The page never learns whether the account exists.
 */
export function useResetRequest(transport: AuthTransport = postAuth) {
  const [state, setState] = useState<ResetRequestState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const running = useRef(false);

  const submit = useCallback(
    async (username: string, kind: string): Promise<void> => {
      if (running.current) return;
      const form = parseResetRequest({ username, kind });
      if (form === null) {
        setState({ kind: 'invalid' });
        return;
      }
      running.current = true;
      setBusy(true);
      try {
        setState(read((await transport(RESET_REQUEST_PATH, form)).status));
      } finally {
        running.current = false;
        setBusy(false);
      }
    },
    [transport],
  );

  return { state, busy, submit };
}

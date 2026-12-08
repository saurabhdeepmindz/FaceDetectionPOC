/**
 * @file     src/features/auth/hooks/useLinkCheck.ts
 * @module   Sign-in
 * @description
 *   Checks the one-time link of an invitation or a reset.
 *   In plain words: `check(token)` asks the server once whether the link is open; an odd value is refused here without a call, and every refusal reads as the same invalid link.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useLinkCheck.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-06
 * @contract C-LGN01-06
 * @owasp   A07 AC-SEC-LGN-01-07
 */
import { useCallback, useRef, useState } from 'react';

import { postAuth } from './useSignIn';
import type { AuthTransport } from './useSignIn';

export const LINK_CHECK_PATH = '/admin/v1/auth/link/check';
const TOKEN = /^[A-Za-z0-9_-]{43,200}$/;
const PURPOSES = ['invitation', 'reset', 'mfa_reset', 'both'] as const;
const STEPS = ['set_password', 'set_up_app'] as const;

export type LinkPurpose = (typeof PURPOSES)[number];
export type LinkNextStep = (typeof STEPS)[number];

export type LinkCheckState =
  | { kind: 'idle' }
  | { kind: 'open'; purpose: LinkPurpose; nextStep: LinkNextStep }
  | { kind: 'invalid' }
  | { kind: 'throttled' }
  | { kind: 'unreachable' };

function read(status: number, body: unknown): LinkCheckState {
  if (status === 429) return { kind: 'throttled' };
  if (status === 0 || status >= 500) return { kind: 'unreachable' };
  const data = typeof body === 'object' && body !== null ? (body as Record<string, unknown>) : {};
  const purpose = PURPOSES.find((p) => p === data.purpose);
  const nextStep = STEPS.find((s) => s === data.next_step);
  return status === 200 && purpose && nextStep ? { kind: 'open', purpose, nextStep } : { kind: 'invalid' };
}

/**
 * @class useLinkCheck
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-06
 * @contract C-LGN01-06
 * @owasp A07 AC-SEC-LGN-01-07
 * In plain words: `check(token)` posts the token once (the same token twice at the same time is one call) and sets `state`: open (with the purpose and the next step), invalid (used,
 * expired, replaced, unknown or odd, one text for all), throttled or unreachable. The server sets the flow cookie; this hook never sees it and keeps the token in no state.
 */
export function useLinkCheck(transport: AuthTransport = postAuth) {
  const [state, setState] = useState<LinkCheckState>({ kind: 'idle' });
  const running = useRef(false);

  const check = useCallback(
    async (token: string): Promise<void> => {
      if (running.current) return;
      if (typeof token !== 'string' || !TOKEN.test(token)) {
        setState({ kind: 'invalid' });
        return;
      }
      running.current = true;
      try {
        const answer = await transport(LINK_CHECK_PATH, { token });
        setState(read(answer.status, answer.body));
      } finally {
        running.current = false;
      }
    },
    [transport],
  );

  return { state, check };
}

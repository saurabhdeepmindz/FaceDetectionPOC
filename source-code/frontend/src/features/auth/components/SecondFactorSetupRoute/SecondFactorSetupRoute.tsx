/**
 * @file     src/features/auth/components/SecondFactorSetupRoute/SecondFactorSetupRoute.tsx
 * @module   Sign-in
 * @description
 *   The second-factor set-up route: start, the page, the first code, the way on.
 *   In plain words: `render` asks the server for the key once, shows the page, and after a right code names the console page the server chose.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/SecondFactorSetupRoute/SecondFactorSetupRoute.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-01
 * @contract C-LGN01-08
 * @owasp   A07 AC-SEC-LGN-01-08
 */
import { useEffect } from 'react';
import type { ReactNode } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { AUTH_TEXT } from '../../constants/auth.constants';
import { useMfaSetup } from '../../hooks/useMfaSetup';
import type { AuthTransport } from '../../hooks/useSignIn';
import { LinkInvalidNotice } from '../LinkInvalidNotice';
import { SecondFactorSetupPage } from '../SecondFactorSetupPage';

export interface SecondFactorSetupRouteProps {
  /** Called with the console page the server chose once the first code is right. */
  onDone: (to: string) => void;
  transport?: AuthTransport;
  /** Draws the picture of the set-up address; given the address text. */
  renderPicture?: (uri: string) => ReactNode;
}

/**
 * @class SecondFactorSetupRoute
 * @story US-LGN01-019
 * @subtask ST-LGN01-019-FE-01
 * @contract C-LGN01-08
 * @owasp A07 AC-SEC-LGN-01-08
 * In plain words: opens by asking for the key (once); a step that ran out shows the invalid-link notice; otherwise the page; a right first code opens the page the server named.
 */
export function SecondFactorSetupRoute({ onDone, transport, renderPicture }: SecondFactorSetupRouteProps) {
  const setup = useMfaSetup(transport);
  const { start } = setup;

  useEffect(() => {
    void start();
  }, [start]);

  const to = setup.state.kind === 'done' ? setup.state.redirectTo : null;
  useEffect(() => {
    if (to) onDone(to);
  }, [to, onDone]);

  const { state } = setup;
  if (state.kind === 'link_invalid') return <LinkInvalidNotice />;
  if (state.kind === 'idle') return null;
  if (!('secret' in state) || !state.secret) {
    if (state.kind === 'done') return null;
    return <Alert kind="danger">{state.kind === 'throttled' ? AUTH_TEXT.throttled : AUTH_TEXT.unreachable}</Alert>;
  }
  return <SecondFactorSetupPage state={state} busy={setup.busy} onSubmit={setup.register} picture={state.uri ? renderPicture?.(state.uri) : undefined} />;
}

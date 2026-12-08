/**
 * @file     src/features/auth/components/SetPasswordRoute/SetPasswordRoute.tsx
 * @module   Sign-in
 * @description
 *   The set-password route: link check, then the form or the invalid-link notice.
 *   In plain words: `render` reads the link value from the address once, checks it, shows the page or the notice, and after the password step names where to go next (the app step or sign-in).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/SetPasswordRoute/SetPasswordRoute.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-01
 * @contract C-LGN01-06, C-LGN01-07
 * @owasp   A07 AC-SEC-LGN-01-06
 */
import { useEffect, useRef } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { ROUTES } from '../../../../constants/addressMap';
import { AUTH_TEXT } from '../../constants/auth.constants';
import { useLinkCheck } from '../../hooks/useLinkCheck';
import { useSetPassword } from '../../hooks/useSetPassword';
import type { AuthTransport } from '../../hooks/useSignIn';
import { takeLinkToken } from '../../utils/linkTokenUtil';
import { LinkInvalidNotice } from '../LinkInvalidNotice';
import { SetPasswordPage } from '../SetPasswordPage';

export interface SetPasswordRouteProps {
  /** Called with the address of the next page once the password is set. */
  onDone: (to: string) => void;
  transport?: AuthTransport;
  /** Reads and clears the address; replaced in tests. */
  readToken?: () => string | null;
}

/**
 * @class SetPasswordRoute
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-01
 * @contract C-LGN01-06, C-LGN01-07
 * @owasp A07 AC-SEC-LGN-01-06
 * In plain words: opens with the link check; an invalid, used or missing link shows the one notice; an open link shows the form (the reset wording for a password reset);
 * a done password goes to the app step for an invitation or sign-in for a reset; a link that ran out meanwhile shows the notice again.
 */
export function SetPasswordRoute({ onDone, transport, readToken = takeLinkToken }: SetPasswordRouteProps) {
  const link = useLinkCheck(transport);
  const password = useSetPassword(transport);
  const started = useRef(false);

  useEffect(() => {
    if (started.current) return;
    started.current = true;
    void link.check(readToken() ?? '');
  }, [link, readToken]);

  const next = password.state.kind === 'done' ? password.state.nextStep : null;
  useEffect(() => {
    if (next) onDone(next === 'set_up_app' ? ROUTES.secondFactorSetup : ROUTES.login);
  }, [next, onDone]);

  if (link.state.kind === 'invalid' || password.state.kind === 'link_invalid') return <LinkInvalidNotice />;
  if (link.state.kind === 'throttled') return <Alert kind="warning">{AUTH_TEXT.throttled}</Alert>;
  if (link.state.kind === 'unreachable') return <Alert kind="danger">{AUTH_TEXT.unreachable}</Alert>;
  if (link.state.kind !== 'open') return null;
  const purpose = link.state.purpose === 'invitation' ? 'invitation' : 'reset';
  return <SetPasswordPage state={password.state} busy={password.busy} purpose={purpose} onSubmit={password.submit} />;
}

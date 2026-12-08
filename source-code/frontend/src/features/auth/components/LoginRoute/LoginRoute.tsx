/**
 * @file     src/features/auth/components/LoginRoute/LoginRoute.tsx
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: the sign-in page: it holds the step-1 call and shows the password step, or the code step once the server asks for the code.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/LoginRoute/LoginRoute.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-14
 * @contract C-LGN01-01, C-LGN01-02
 */
import { useCallback, useEffect, useRef } from 'react';

import { PublicShell } from '../../../../components/layout/PublicShell';
import { useCodeSignIn } from '../../hooks/useCodeSignIn';
import { type AuthTransport, type SignInState, postAuth, useSignIn } from '../../hooks/useSignIn';
import { CodeStep } from '../CodeStep';
import { SignInPage } from '../SignInPage';

export type LoginStep = 'password' | 'code';

export interface LoginRouteProps {
  onForgot: () => void;
  /** Called with the page the server names once the code is right. */
  onSignedIn?: (redirectTo: string) => void;
  /** The help for a lost authenticator app. */
  onCannotUseApp?: () => void;
  /** A page of this site to open after sign-in, when the person was sent here from one. */
  returnTo?: string;
  transport?: AuthTransport;
}

/** The step to show: the code step only after a clear answer that the code is needed. */
export function selectState(state: SignInState): LoginStep {
  return state.kind === 'code_needed' ? 'code' : 'password';
}

interface PanelProps {
  transport: AuthTransport;
  returnTo?: string;
  onBack: () => void;
  onExpired: () => void;
  onSignedIn?: (redirectTo: string) => void;
  onCannotUseApp: () => void;
}

function CodePanel({ transport, returnTo, onBack, onExpired, onSignedIn, onCannotUseApp }: PanelProps) {
  const { state, busy, submit } = useCodeSignIn(transport, returnTo);
  const calls = useRef({ onExpired, onSignedIn });
  calls.current = { onExpired, onSignedIn };
  useEffect(() => {
    if (state.kind === 'step_expired') calls.current.onExpired();
    if (state.kind === 'signed_in') calls.current.onSignedIn?.(state.redirectTo);
  }, [state]);
  return <CodeStep state={state} busy={busy} onSubmit={(c) => void submit(c)} onBack={onBack} onCannotUseApp={onCannotUseApp} />;
}

/**
 * @class LoginRoute
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-14
 * @contract C-LGN01-01, C-LGN01-02
 * In plain words: `render` puts the chosen step in the public shell; `selectState` chooses it from the answer of the server. Back, or a step-1
 * pass that ran out, returns to the password step.
 */
export function LoginRoute({ onForgot, onSignedIn, onCannotUseApp, returnTo, transport = postAuth }: LoginRouteProps) {
  const { state, busy, submit, restart } = useSignIn(transport);
  const step = selectState(state);
  const expire = useCallback(() => restart(true), [restart]);
  return (
    <PublicShell>
      {step === 'code' ? (
        <CodePanel
          transport={transport}
          returnTo={returnTo}
          onBack={() => restart()}
          onExpired={expire}
          onSignedIn={onSignedIn}
          onCannotUseApp={onCannotUseApp ?? onForgot}
        />
      ) : (
        <SignInPage state={state} busy={busy} onSubmit={(u, p) => void submit(u, p)} onForgot={onForgot} />
      )}
    </PublicShell>
  );
}

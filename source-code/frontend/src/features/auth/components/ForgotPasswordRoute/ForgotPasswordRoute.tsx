/**
 * @file     src/features/auth/components/ForgotPasswordRoute/ForgotPasswordRoute.tsx
 * @module   Sign-in
 * @description
 *   Joins the forgot-password page to the reset request call.
 *   In plain words: `ForgotPasswordRoute` shows the page, sends the request through the hook and goes back to sign-in on Back.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-01
 * @contract C-LGN01-10
 * @owasp   A07 AC-SEC-LGN-01-03
 */
import { useResetRequest } from '../../hooks/useResetRequest';
import type { AuthTransport } from '../../hooks/useSignIn';
import type { ResetKind } from '../../schemas/resetRequestSchema';
import { ForgotPasswordPage } from '../ForgotPasswordPage';

export interface ForgotPasswordRouteProps {
  onBack: () => void;
  initialKind?: ResetKind;
  transport?: AuthTransport;
}

/**
 * @class ForgotPasswordRoute
 * @story US-LGN01-020
 * @subtask ST-LGN01-020-FE-01
 * @contract C-LGN01-10
 * In plain words: the page and the hook together; nothing else.
 */
export function ForgotPasswordRoute({ onBack, initialKind, transport }: ForgotPasswordRouteProps) {
  const { state, busy, submit } = useResetRequest(transport);
  return <ForgotPasswordPage state={state} busy={busy} initialKind={initialKind} onSubmit={(username, kind) => void submit(username, kind)} onBack={onBack} />;
}

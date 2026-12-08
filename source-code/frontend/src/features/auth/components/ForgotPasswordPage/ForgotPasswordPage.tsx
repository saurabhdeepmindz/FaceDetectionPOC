/**
 * @file     src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.tsx
 * @module   Sign-in
 * @description
 *   Person asks for a password or app reset on the forgot-password page.
 *   In plain words: the HF 'Forgot your password?' page: the intro, the username, who approves it, a choice of what to reset, the button and Back to sign in; after a request it shows the one confirmation whoever the person is.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-020
 * @subtask  ST-LGN01-020-FE-02
 * @contract C-LGN01-10
 * @owasp   A07 AC-SEC-LGN-01-03
 */
import { useState } from 'react';
import type { FormEvent } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { Select } from '../../../../components/ui/Select';
import { AUTH_TEXT } from '../../constants/auth.constants';
import type { ResetRequestState } from '../../hooks/useResetRequest';
import { isResetKind } from '../../schemas/resetRequestSchema';
import type { ResetKind } from '../../schemas/resetRequestSchema';

export interface ForgotPasswordPageProps {
  state: ResetRequestState;
  busy: boolean;
  /** What is chosen when the page opens (the I cannot use my app link starts at the app). */
  initialKind?: ResetKind;
  onSubmit: (username: string, kind: ResetKind) => void;
  onBack: () => void;
}

const TEXT = AUTH_TEXT.HF.forgotPassword;
const FORGOT = AUTH_TEXT.forgot;

function Message({ state }: { state: ResetRequestState }) {
  if (state.kind === 'asked') {
    return (
      <Alert kind="success" title={FORGOT.askedTitle} testId="reset-asked">
        {FORGOT.asked}
      </Alert>
    );
  }
  if (state.kind === 'invalid') return <Alert kind="danger">{FORGOT.needUsername}</Alert>;
  if (state.kind === 'throttled') return <Alert kind="warning">{AUTH_TEXT.throttled}</Alert>;
  if (state.kind === 'unreachable') return <Alert kind="danger">{AUTH_TEXT.unreachable}</Alert>;
  return null;
}

/**
 * @class ForgotPasswordPage
 * @story US-LGN01-020
 * @subtask ST-LGN01-020-FE-02
 * @contract C-LGN01-10
 * @owasp A07 AC-SEC-LGN-01-03
 * In plain words: `onSubmit(username, kind)` gives the two values to the caller; the confirmation is the same for every username and says nothing of the account;
 * no address is asked for (the approver is chosen by rule L-D3, not by the person).
 */
export function ForgotPasswordPage({ state, busy, initialKind = 'password', onSubmit, onBack }: ForgotPasswordPageProps) {
  const [username, setUsername] = useState('');
  const [kind, setKind] = useState<ResetKind>(initialKind);

  const submit = (event: FormEvent) => {
    event.preventDefault();
    onSubmit(username, kind);
  };

  return (
    <form className="card" onSubmit={submit} noValidate data-testid="forgot-password-form">
      <div className="card-body">
        <h1>{TEXT.title}</h1>
        <p className="sub">{TEXT.intro}</p>
        <Message state={state} />
        <div className="stack">
          <Input label={TEXT.username} required autoComplete="username" value={username} onChange={(e) => setUsername(e.target.value)} />
          <Select label={FORGOT.kindLegend} value={kind} options={FORGOT.kinds} onChange={(v) => isResetKind(v) && setKind(v)} />
          <div className="note" data-testid="forgot-who">
            <strong>{TEXT.whoTitle}</strong>
            <p>{TEXT.who}</p>
          </div>
          <Button type="submit" full busy={busy}>
            {TEXT.submit}
          </Button>
          <Button variant="text" small onClick={onBack}>
            {TEXT.back}
          </Button>
        </div>
      </div>
    </form>
  );
}

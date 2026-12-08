/**
 * @file     src/features/auth/components/SignInPage/SignInPage.tsx
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: step 1 of the sign-in as the high-fidelity page shows it: two fields, Continue, Forgot password, and one message for every refusal.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/SignInPage/SignInPage.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-15
 * @contract C-LGN01-01
 */
import { useState } from 'react';
import type { FormEvent } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { AUTH_TEXT } from '../../constants/auth.constants';
import type { SignInState } from '../../hooks/useSignIn';
import { AttemptsLeftNotice } from '../AttemptsLeftNotice';

export interface SignInPageProps {
  state: SignInState;
  busy: boolean;
  onSubmit: (username: string, password: string) => void;
  onForgot: () => void;
}

const TEXT = AUTH_TEXT.HF.main;

function Message({ state }: { state: SignInState }) {
  if (state.kind === 'refused') {
    return (
      <>
        <Alert kind="danger" title={AUTH_TEXT.HF.signInError.title} testId="sign-in-error">
          {AUTH_TEXT.HF.signInError.body}
        </Alert>
        <AttemptsLeftNotice attemptsLeft={state.attemptsLeft} />
      </>
    );
  }
  if (state.kind === 'invalid') return <Alert kind="danger">{AUTH_TEXT.needBoth}</Alert>;
  if (state.kind === 'step_expired') return <Alert kind="warning">{AUTH_TEXT.stepExpired}</Alert>;
  if (state.kind === 'throttled') return <Alert kind="warning">{AUTH_TEXT.throttled}</Alert>;
  if (state.kind === 'unreachable') return <Alert kind="danger">{AUTH_TEXT.unreachable}</Alert>;
  return null;
}

/**
 * @class SignInPage
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-15
 * @owasp A07 AC-SEC-LGN-01-02
 * In plain words: `render` shows the form and the message of the state; `onSubmit` gives the two values to the caller and does not keep them
 * after the call; `onForgot` is the Forgot password link. A refusal is one text whatever the cause.
 */
export function SignInPage({ state, busy, onSubmit, onForgot }: SignInPageProps) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');

  const submit = (event: FormEvent) => {
    event.preventDefault();
    onSubmit(username, password);
  };

  return (
    <form className="card" onSubmit={submit} noValidate data-testid="sign-in-form">
      <div className="card-body">
        <div className="steps" data-testid="sign-in-steps">
          {TEXT.steps.map((step, index) => (
            <span key={step} className={index === 0 ? 'on' : undefined} aria-current={index === 0 ? 'step' : undefined}>
              {step}
            </span>
          ))}
        </div>
        <h1>{TEXT.title}</h1>
        <p className="sub">{TEXT.intro}</p>
        <Message state={state} />
        <div className="stack">
          <Input label={TEXT.username} required autoComplete="username" value={username} onChange={(e) => setUsername(e.target.value)} />
          <Input label={TEXT.password} required type="password" autoComplete="current-password" value={password} onChange={(e) => setPassword(e.target.value)} help={TEXT.help} />
          <div className="row">
            <Button variant="text" small onClick={onForgot}>
              {TEXT.forgot}
            </Button>
          </div>
          <Button type="submit" full busy={busy}>
            {TEXT.submit}
          </Button>
        </div>
      </div>
    </form>
  );
}

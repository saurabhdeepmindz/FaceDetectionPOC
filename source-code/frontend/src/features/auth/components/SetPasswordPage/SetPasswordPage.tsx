/**
 * @file     src/features/auth/components/SetPasswordPage/SetPasswordPage.tsx
 * @module   Sign-in
 * @description
 *   The Set your password page.
 *   In plain words: two password fields, the rule line, the message of the state; the two values go to the caller once and a refusal keeps what was typed.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/SetPasswordPage/SetPasswordPage.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-02
 * @contract C-LGN01-07
 * @owasp   A07 AC-SEC-LGN-01-06
 */
import { useState } from 'react';
import type { FormEvent } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { AUTH_TEXT } from '../../constants/auth.constants';
import type { SetPasswordState } from '../../hooks/useSetPassword';
import { PasswordRuleHint } from '../PasswordRuleHint';

export interface SetPasswordPageProps {
  state: SetPasswordState;
  busy: boolean;
  /** Invitation by default; a reset says its own sentence. */
  purpose?: 'invitation' | 'reset';
  onSubmit: (newPassword: string, repeat: string) => void;
}

const TEXT = AUTH_TEXT.HF.setPassword;

function Message({ state }: { state: SetPasswordState }) {
  if (state.kind === 'refused') {
    return (
      <Alert kind="danger" title={AUTH_TEXT.passwordRefused} testId="set-password-refused">
        {AUTH_TEXT.passwordRefusedBody}
      </Alert>
    );
  }
  if (state.kind === 'throttled') return <Alert kind="warning">{AUTH_TEXT.throttled}</Alert>;
  if (state.kind === 'unreachable') return <Alert kind="danger">{AUTH_TEXT.unreachable}</Alert>;
  return null;
}

function brokenRule(state: SetPasswordState) {
  return state.kind === 'broken' || state.kind === 'refused' ? state.rule : null;
}

/**
 * @class SetPasswordPage
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-02
 * @contract C-LGN01-07
 * @owasp A07 AC-SEC-LGN-01-06
 * In plain words: `render` shows the HF "Set your password" page: the intro (invitation or reset), the two fields, the rule line (with the broken rule when the check here or the
 * server named one) and the button. `onSubmit` gives the two values to the caller; what was typed stays after a refusal, so the old password stays and the person can fix the new one.
 * Both fields are password fields that the browser is told are new passwords, and the page shows no value back.
 */
export function SetPasswordPage({ state, busy, purpose = 'invitation', onSubmit }: SetPasswordPageProps) {
  const [newPassword, setNewPassword] = useState('');
  const [repeat, setRepeat] = useState('');
  const rule = brokenRule(state);

  const submit = (event: FormEvent) => {
    event.preventDefault();
    onSubmit(newPassword, repeat);
  };

  return (
    <form className="card" onSubmit={submit} noValidate data-testid="set-password-form">
      <div className="card-body">
        <h1>{TEXT.title}</h1>
        <p className="sub">{purpose === 'reset' ? AUTH_TEXT.resetIntro : TEXT.intro}</p>
        <Message state={state} />
        <div className="stack">
          <Input label={TEXT.newPassword} required type="password" autoComplete="new-password" value={newPassword} onChange={(e) => setNewPassword(e.target.value)} />
          <PasswordRuleHint rule={rule} />
          <Input label={TEXT.repeat} required type="password" autoComplete="new-password" value={repeat} onChange={(e) => setRepeat(e.target.value)} />
          <Button type="submit" full busy={busy}>
            {TEXT.submit}
          </Button>
        </div>
      </div>
    </form>
  );
}

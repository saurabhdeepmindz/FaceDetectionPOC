/**
 * @file     src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.tsx
 * @module   Sign-in
 * @description
 *   The HF 'Set up your second factor' page.
 *   In plain words: `render` shows the picture slot, the key to type, the six-digit field and the button; `onSubmit` gives the digits; a refused code keeps the page and the key.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-02
 * @contract C-LGN01-08
 * @owasp   A07 AC-SEC-LGN-01-08
 */
import { useState } from 'react';
import type { FormEvent, ReactNode } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { AUTH_TEXT } from '../../constants/auth.constants';
import type { MfaSetupState } from '../../hooks/useMfaSetup';
import { SixDigitInput } from '../SixDigitInput';

export interface SecondFactorSetupPageProps {
  state: MfaSetupState;
  busy: boolean;
  onSubmit: (code: string) => void;
  /** The picture of the set-up address, drawn by the caller; the key below it is always shown. */
  picture?: ReactNode;
}

const TEXT = AUTH_TEXT.HF.firstTimeSecondFactor;

/** The key in groups of four, as the HF page shows it. */
export function groupKey(secret: string): string {
  return secret.replace(/(.{4})/g, '$1 ').trim();
}

function Message({ state }: { state: MfaSetupState }) {
  if (state.kind === 'code_refused') {
    return (
      <Alert kind="danger" title={AUTH_TEXT.HF.codeStep.wrongTitle} testId="setup-code-error">
        {AUTH_TEXT.HF.codeStep.wrongBody}
      </Alert>
    );
  }
  if (state.kind === 'invalid') return <Alert kind="danger">{AUTH_TEXT.needSixDigits}</Alert>;
  if (state.kind === 'throttled') return <Alert kind="warning">{AUTH_TEXT.throttled}</Alert>;
  if (state.kind === 'unreachable') return <Alert kind="danger">{AUTH_TEXT.unreachable}</Alert>;
  return null;
}

/**
 * @class SecondFactorSetupPage
 * @story US-LGN01-019
 * @subtask ST-LGN01-019-FE-02
 * @contract C-LGN01-08
 * @owasp A07 AC-SEC-LGN-01-08
 * In plain words: `render` shows the HF "Set up your second factor" page: the intro, the picture the caller gives, the key in groups of four, the six-digit field and "Confirm and sign in".
 * The key is shown only while the state holds it; what was typed stays after a refusal.
 */
export function SecondFactorSetupPage({ state, busy, onSubmit, picture }: SecondFactorSetupPageProps) {
  const [code, setCode] = useState('');
  const secret = 'secret' in state ? state.secret : undefined;

  const submit = (event: FormEvent) => {
    event.preventDefault();
    onSubmit(code);
  };

  return (
    <section className="card" data-testid="second-factor-setup">
      <div className="card-body">
        <h1>{TEXT.title}</h1>
        <p className="sub">{TEXT.intro}</p>
        <div className="stack">
          {picture}
          {secret ? (
            <div className="secret" data-testid="setup-key">
              {groupKey(secret)}
            </div>
          ) : null}
          <form className="stack" onSubmit={submit} noValidate data-testid="setup-form">
            <Message state={state} />
            <SixDigitInput label={TEXT.label} value={code} onChange={setCode} help={TEXT.help} />
            <Button type="submit" full busy={busy}>
              {TEXT.submit}
            </Button>
          </form>
        </div>
      </div>
    </section>
  );
}

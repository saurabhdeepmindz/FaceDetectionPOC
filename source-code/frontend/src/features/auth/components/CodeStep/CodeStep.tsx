/**
 * @file     src/features/auth/components/CodeStep/CodeStep.tsx
 * @module   Sign-in
 * @description
 *   Administrator enters the six-digit code and signs in.
 *   In plain words: step 2 of the sign-in as the high-fidelity page shows it: one six-digit field, Sign in, Back and the help for a lost app; a wrong code has its own message.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/CodeStep/CodeStep.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-01
 * @contract C-LGN01-02
 */
import { useState } from 'react';
import type { FormEvent } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { AUTH_TEXT } from '../../constants/auth.constants';
import type { CodeState } from '../../hooks/useCodeSignIn';
import { AttemptsLeftNotice } from '../AttemptsLeftNotice';
import { SixDigitInput } from '../SixDigitInput';

export interface CodeStepProps {
  state: CodeState;
  busy: boolean;
  onSubmit: (code: string) => void;
  onBack: () => void;
  onCannotUseApp: () => void;
}

const TEXT = AUTH_TEXT.HF.codeStep;
const STEPS = AUTH_TEXT.HF.main.steps;

function Message({ state }: { state: CodeState }) {
  if (state.kind === 'code_refused') {
    return (
      <>
        <Alert kind="danger" title={TEXT.wrongTitle} testId="code-error">
          {TEXT.wrongBody}
        </Alert>
        <AttemptsLeftNotice attemptsLeft={state.attemptsLeft} />
      </>
    );
  }
  if (state.kind === 'invalid') return <Alert kind="danger">{AUTH_TEXT.needSixDigits}</Alert>;
  if (state.kind === 'throttled') return <Alert kind="warning">{AUTH_TEXT.throttled}</Alert>;
  if (state.kind === 'unreachable') return <Alert kind="danger">{AUTH_TEXT.unreachable}</Alert>;
  return null;
}

/**
 * @class CodeStep
 * @story US-LGN01-016
 * @subtask ST-LGN01-016-FE-01
 * In plain words: `render` shows the field and the message of the state; `onSubmit` gives the six digits to the caller; `onBack` returns to step 1;
 * `onCannotUseApp` opens the help for a lost app. The field keeps digits only and never says whether the password was right.
 */
export function CodeStep({ state, busy, onSubmit, onBack, onCannotUseApp }: CodeStepProps) {
  const [code, setCode] = useState('');

  const submit = (event: FormEvent) => {
    event.preventDefault();
    onSubmit(code);
  };

  return (
    <form className="card" onSubmit={submit} noValidate data-testid="code-form">
      <div className="card-body">
        <div className="steps" data-testid="code-steps">
          {STEPS.map((step, index) => (
            <span key={step} className={index === 1 ? 'on' : undefined} aria-current={index === 1 ? 'step' : undefined}>
              {step}
            </span>
          ))}
        </div>
        <h1>{TEXT.title}</h1>
        <p className="sub">{TEXT.intro}</p>
        <Message state={state} />
        <div className="stack">
          <SixDigitInput label={TEXT.label} value={code} onChange={setCode} />
          <Button type="submit" full busy={busy}>
            {TEXT.submit}
          </Button>
          <div className="row">
            <Button variant="text" small onClick={onBack}>
              {TEXT.back}
            </Button>
            <Button variant="text" small onClick={onCannotUseApp}>
              {TEXT.noApp}
            </Button>
          </div>
        </div>
      </div>
    </form>
  );
}

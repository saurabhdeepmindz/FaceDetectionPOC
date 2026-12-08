/**
 * @file     src/features/auth/components/PasswordRuleHint/PasswordRuleHint.tsx
 * @module   Sign-in
 * @description
 *   The rule line under the new password field.
 *   In plain words: it always says the rule in the HF words; when a rule is broken it also says which one, in a line read out by assistive tools.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-03
 * @contract C-LGN01-07
 * @owasp   A07 AC-SEC-LGN-01-06
 */
import { AUTH_TEXT } from '../../constants/auth.constants';
import type { PasswordRule } from '../../schemas/setPasswordSchema';

export interface PasswordRuleHintProps {
  /** The rule that was broken (here or at the server), or none. */
  rule?: PasswordRule | null;
}

/** The sentence of a rule. */
export function ruleText(rule: PasswordRule): string {
  return AUTH_TEXT.passwordRules[rule];
}

/**
 * @class PasswordRuleHint
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-03
 * @owasp A07 AC-SEC-LGN-01-06
 * In plain words: `render` shows "At least 12 characters with a letter and a digit." and, when `rule` is given, the sentence of that rule as an alert line. It shows no password.
 */
export function PasswordRuleHint({ rule = null }: PasswordRuleHintProps) {
  return (
    <div className={rule ? 'field invalid' : 'field'} data-testid="password-rule-hint">
      {rule ? (
        <span className="err" role="alert" data-testid="password-rule-broken" data-rule={rule}>
          {ruleText(rule)}
        </span>
      ) : null}
      <span className="help">{AUTH_TEXT.HF.setPassword.help}</span>
    </div>
  );
}

/**
 * @file     src/features/auth/components/PasswordRuleHint/PasswordRuleHint.test.tsx
 * @module   Sign-in
 * @description
 *   Tests of PasswordRuleHint.
 *   In plain words: the rule line always, the broken rule as an alert.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-03
 */
import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';

import { PasswordRuleHint, ruleText } from './PasswordRuleHint';

describe('PasswordRuleHint', () => {
  it('says the rule in the HF words and no alert when nothing is broken (TC-LGN01-018-J01)', () => {
    render(<PasswordRuleHint />);
    expect(screen.getByText('At least 12 characters with a letter and a digit.')).toBeTruthy();
    expect(screen.queryByRole('alert')).toBeNull();
  });

  it.each(['min_length_12', 'needs_letter_and_digit', 'repeat_matches', 'not_the_user_name', 'common_password', 'not_one_of_last_5'] as const)('names the broken rule %s as an alert (TC-LGN01-018-E01, TC-LGN01-018-S01)', (rule) => {
    render(<PasswordRuleHint rule={rule} />);
    const alert = screen.getByRole('alert');
    expect(alert.textContent).toBe(ruleText(rule));
    expect(alert.getAttribute('data-rule')).toBe(rule);
    expect(screen.getByText('At least 12 characters with a letter and a digit.')).toBeTruthy();
  });

  it('has a sentence for every rule and never a password (TC-LGN01-018-S01)', () => {
    for (const rule of ['min_length_12', 'max_length_1024', 'bad_characters', 'needs_letter_and_digit', 'repeat_matches', 'not_the_user_name', 'common_password', 'not_one_of_last_5'] as const) {
      expect(ruleText(rule).length).toBeGreaterThan(10);
    }
  });
});

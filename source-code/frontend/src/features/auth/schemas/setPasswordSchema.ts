/**
 * @file     src/features/auth/schemas/setPasswordSchema.ts
 * @module   Sign-in
 * @description
 *   The form check of the set-password page.
 *   In plain words: one function says the first rule a new password and its repeat break, or gives the body to send; the server decides again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/schemas/setPasswordSchema.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-05
 * @contract C-LGN01-07
 * @owasp   A07 AC-SEC-LGN-01-06
 */
export const PASSWORD_MIN = 12;
export const PASSWORD_MAX = 1024;

export const CLIENT_RULES = ['min_length_12', 'max_length_1024', 'bad_characters', 'needs_letter_and_digit', 'repeat_matches'] as const;
export const SERVER_RULES = ['not_the_user_name', 'common_password', 'not_one_of_last_5'] as const;
export type PasswordRule = (typeof CLIENT_RULES)[number] | (typeof SERVER_RULES)[number];

export function isPasswordRule(value: unknown): value is PasswordRule {
  return typeof value === 'string' && ([...CLIENT_RULES, ...SERVER_RULES] as readonly string[]).includes(value);
}

export type SetPasswordForm = { newPassword: string; repeat: string };
export type SetPasswordParse = { ok: true; body: { new_password: string; repeat_password: string } } | { ok: false; rule: PasswordRule };

// eslint-disable-next-line no-control-regex
const CONTROL = /[\u0000-\u001f\u007f-\u009f\u2028\u2029]/;

/**
 * @class setPasswordSchema
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-05
 * @contract C-LGN01-07
 * @owasp A07 AC-SEC-LGN-01-06
 * In plain words: `parseSetPassword` checks length (12 to 1024), control characters, a letter and a digit, and that the repeat is the same, in that order, and gives the first broken
 * rule or the body for the server. The text is never trimmed (a space may be part of a password) and never logged. The rules about the user name, the common list and the last five
 * are the server's; its answer names them.
 */
export function parseSetPassword(form: SetPasswordForm): SetPasswordParse {
  const { newPassword, repeat } = form;
  if (typeof newPassword !== 'string' || typeof repeat !== 'string' || newPassword.length < PASSWORD_MIN) return { ok: false, rule: 'min_length_12' };
  if (newPassword.length > PASSWORD_MAX || repeat.length > PASSWORD_MAX) return { ok: false, rule: 'max_length_1024' };
  if (CONTROL.test(newPassword) || CONTROL.test(repeat)) return { ok: false, rule: 'bad_characters' };
  if (!/\p{L}/u.test(newPassword) || !/\p{Nd}/u.test(newPassword)) return { ok: false, rule: 'needs_letter_and_digit' };
  if (newPassword !== repeat) return { ok: false, rule: 'repeat_matches' };
  return { ok: true, body: { new_password: newPassword, repeat_password: repeat } };
}

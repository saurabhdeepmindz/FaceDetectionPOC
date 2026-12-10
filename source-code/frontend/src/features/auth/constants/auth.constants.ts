/**
 * @file     src/features/auth/constants/auth.constants.ts
 * @module   Sign-in
 * @description
 *   AUTH_TEXT HF wording of all eight states.
 *   In plain words: every word of the sign-in states in one place, taken from the high-fidelity page without its demo parts and decision tags.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/constants/auth.constants.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-21
 */

/**
 * @class AUTH_TEXT
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-21
 * In plain words: the wording of the eight states (sign-in, set password, locked notice, code step, wrong pair, forgot password,
 * second-factor set-up, session ended). No demo accounts, no demo codes.
 */
export const AUTH_TEXT = {
  HF: {
    main: {
      steps: ['1 \u00b7 Username and password', '2 \u00b7 Code'],
      title: 'Sign in',
      intro: 'Platform and tenant administrators sign in here.',
      username: 'Username',
      password: 'Password',
      help: 'Two steps: password first, then the code from your authenticator app.',
      forgot: 'Forgot password?',
      submit: 'Continue',
    },
    signInError: {
      title: 'The username or password is not right',
      body: 'We do not say which one was wrong.',
    },
    codeStep: {
      title: 'Enter your code',
      intro: 'Open your authenticator app and enter the six-digit code for FaceDetectAPI. Authenticator app only: no text message and no recovery codes.',
      wrongTitle: 'That code is not right',
      wrongBody: 'The code may have changed. Enter the new one.',
      label: 'Six-digit code',
      help: 'A wrong code has its own message and never reveals whether the password was right.',
      submit: 'Sign in',
      back: 'Back',
      noApp: 'I cannot use my app',
    },
    setPassword: {
      title: 'Set your password',
      intro: 'You were invited to FaceDetectAPI. The invitation link is valid for 7 days; an administrator can send it again, and a new link cancels the earlier one.',
      newPassword: 'New password',
      help: 'At least 12 characters with a letter and a digit.',
      repeat: 'Repeat the new password',
      submit: 'Set password and continue',
    },
    forgotPassword: {
      title: 'Forgot your password?',
      intro: 'A password reset is approved by an administrator. Enter your username and we ask the right person to approve it.',
      username: 'Username',
      whoTitle: 'Who approves it',
      who: 'A tenant user is reset by an Administrator of the same tenant. A tenant Administrator is reset by a Platform Super Administrator. A platform user is reset by another Super Administrator.',
      submit: 'Ask for a reset',
      back: 'Back to sign in',
    },
    accountLocked: {
      title: 'This account is locked after too many wrong attempts',
      body: 'An administrator unlocks it. You are reading this because you opened the link in the recovery notice mailed to the account address; the sign-in form never shows this page.',
      who: 'A tenant user is reset by an Administrator of the same tenant; a tenant Administrator by a Platform Super Administrator; a platform user by another Super Administrator.',
      unlockedBy: { tenant_user: 'Your account is unlocked by an Administrator of your tenant.', tenant_admin: 'Your account is unlocked by a Platform Super Administrator.', platform: 'Your account is unlocked by another Platform Super Administrator.' } as Record<string, string>,
      back: 'Back to sign in',
    },
    firstTimeSecondFactor: {
      title: 'Set up your second factor',
      intro: 'Use an authenticator app on your phone. No text message code and no recovery codes.',
      label: 'Six-digit code from the app',
      help: 'Enter the first code to finish set-up.',
      submit: 'Confirm and sign in',
    },
    sessionExpired: {
      title: 'Your session ended',
      body: 'Sign in again and you return to the page you were on.',
      idle: (minutes: number) => `You were signed out after ${minutes} minutes of inactivity`,
      idleUnknown: 'You were signed out after a period of inactivity',
      unsaved: 'Anything you had typed and not saved is lost.',
      submit: 'Sign in again',
    },
  },
  /** Wording the HF page does not show (suggested; to be confirmed): the reset variant of the page, the refusals by rule and the invalid link. */
  resetIntro: 'Choose a new password for your account. The earlier password stops working when you save the new one.',
  passwordRules: {
    min_length_12: 'The password must have at least 12 characters.',
    max_length_1024: 'The password must have at most 1024 characters.',
    needs_letter_and_digit: 'The password must have at least one letter and one digit.',
    repeat_matches: 'The two passwords are not the same.',
    bad_characters: 'The password must not contain control characters.',
    not_the_user_name: 'The password must not be the same as the user name.',
    common_password: 'The password is on the list of common or breached passwords; choose another.',
    not_one_of_last_5: 'The password must not be one of the last 5 passwords used.',
  },
  passwordRefused: 'The password was not accepted',
  passwordRefusedBody: 'Check both fields and try again. Your earlier password stays as it is.',
  linkInvalid: {
    title: 'This link is no longer valid',
    body: 'It was already used, has expired or was replaced by a newer one. Ask an administrator to send it again.',
  },
  forgot: {
    kindLegend: 'What do you need to reset?',
    kinds: [
      { value: 'password', label: 'My password' },
      { value: 'second_factor', label: 'My authenticator app (I cannot use it)' },
      { value: 'both', label: 'My password and my authenticator app' },
    ],
    needUsername: 'Enter your username.',
    askedTitle: 'The approver was asked',
    asked: 'If the username is right, the person who approves it has been asked. You get a link by e-mail once they approve. Nothing is sent before that, and no text message or recovery code is used.',
  },
  throttled: 'Too many tries. Wait a minute and try again.',
  unreachable: 'The server could not be reached. Check the connection and try again.',
  stepExpired: 'Your sign-in step ran out. Enter your username and password again.',
  needSixDigits: 'Enter the six digits of the code.',
  needBoth: 'Enter your username and your password.',
} as const;

/** The notice of the attempts left; empty when there is nothing to say (unknown number, or none left). */
export function attemptsLeftText(left: number | null): string {
  if (left === null || !Number.isInteger(left) || left < 1) return '';
  return `${left} ${left === 1 ? 'attempt' : 'attempts'} left before the account locks.`;
}

/** The session is renewed this often, and only when the person has been active since the last renewal (a parameter, to be set by the owner). */
export const REFRESH_EVERY_MS = 4 * 60 * 1000;

/**
 * @file     src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.tsx
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: a line that says how many tries are left; it is shown by the password step and by the code step.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-16
 */
import { Alert } from '../../../../components/ui/Alert';

import { attemptsLeftText } from '../../constants/auth.constants';

export interface AttemptsLeftNoticeProps {
  attemptsLeft: number | null;
}

/**
 * @class AttemptsLeftNotice
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-16
 * In plain words: nothing when the server gave no number (it gives none for an unknown or locked account); otherwise a warning with the count.
 */
export function AttemptsLeftNotice({ attemptsLeft }: AttemptsLeftNoticeProps) {
  const text = attemptsLeftText(attemptsLeft);
  if (text === '') return null;
  return (
    <Alert kind="warning" testId="attempts-left-box">
      <span data-testid="attempts-left">{text}</span>
    </Alert>
  );
}

/**
 * @file     src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.tsx
 * @module   Session
 * @description
 *   Signed-out administrator sees the Session ended page and returns to the same page.
 *   In plain words: the Session ended card: how long the idle time was, a warning about unsaved input, and the button that signs in again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-01
 * @contract C-LGN01-02, C-LGN01-04
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { AUTH_TEXT } from '../../constants/auth.constants';

export interface SessionExpiredNoticeProps {
  /** The idle time from the server answer; anything but a whole number above zero is shown without a figure. */
  idleMinutes: number | null;
  onSignInAgain: () => void;
}

const TEXT = AUTH_TEXT.HF.sessionExpired;

/**
 * @class SessionExpiredNotice
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-01
 * @owasp A01 AC-SEC-LGN-01-12
 * In plain words: `render` shows the notice; `onSignInAgain` is the button. The page to return to is kept by the address and checked by the
 * server; this card shows no page name and takes no address from the person.
 */
export function SessionExpiredNotice({ idleMinutes, onSignInAgain }: SessionExpiredNoticeProps) {
  const known = typeof idleMinutes === 'number' && Number.isInteger(idleMinutes) && idleMinutes > 0;
  return (
    <section className="card" data-testid="session-expired">
      <div className="card-body">
        <h1>{TEXT.title}</h1>
        <Alert kind="warning" title={known ? TEXT.idle(idleMinutes) : TEXT.idleUnknown}>
          {' '}
          {TEXT.body} {TEXT.unsaved}
        </Alert>
        <div className="stack" style={{ marginTop: 12 }}>
          <Button full onClick={onSignInAgain}>
            {TEXT.submit}
          </Button>
        </div>
      </div>
    </section>
  );
}

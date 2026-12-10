/**
 * @file     src/features/auth/components/AccountLockedNotice/AccountLockedNotice.tsx
 * @module   Sign-in
 * @description
 *   A locked administrator reads who unlocks the account (the page the mailed recovery notice links to).
 *   In plain words: the notice names who unlocks the account for the kind of account named in the link; an unknown kind shows the general rule.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-017
 * @subtask  ST-LGN01-017-FE-01
 * @contract C-LGN01-01
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { AUTH_TEXT } from '../../constants/auth.constants';

export interface AccountLockedNoticeProps {
  /** The kind of account from the link (tenant_user, tenant_admin, platform); anything else shows the general rule only. */
  who: string | null;
  onBack: () => void;
}

const TEXT = AUTH_TEXT.HF.accountLocked;

/**
 * @class AccountLockedNotice
 * @story US-LGN01-017
 * @subtask ST-LGN01-017-FE-01
 * @owasp A07 AC-SEC-LGN-01-01
 * In plain words: `render` shows who unlocks; it shows no name, no address and nothing about the account, only text chosen from a fixed list.
 */
export function AccountLockedNotice({ who, onBack }: AccountLockedNoticeProps) {
  const own = who !== null && Object.prototype.hasOwnProperty.call(TEXT.unlockedBy, who) ? TEXT.unlockedBy[who] : null;
  return (
    <section className="card" data-testid="account-locked">
      <div className="card-body">
        <h1>{TEXT.title}</h1>
        <Alert kind="warning" title={own ?? TEXT.who}>
          {' '}
          {TEXT.body}
        </Alert>
        {own ? <p className="help" data-testid="account-locked-rule">{TEXT.who}</p> : null}
        <div className="stack" style={{ marginTop: 12 }}>
          <Button full onClick={onBack}>
            {TEXT.back}
          </Button>
        </div>
      </div>
    </section>
  );
}

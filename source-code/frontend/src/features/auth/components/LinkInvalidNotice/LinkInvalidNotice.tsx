/**
 * @file     src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.tsx
 * @module   Sign-in
 * @description
 *   The notice for a link that cannot be used.
 *   In plain words: one plain message whatever the reason; no word says which reason it was, and nothing on the page can be used with the link.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-04
 * @contract C-LGN01-06
 * @owasp   A07 AC-SEC-LGN-01-07
 */
import { Alert } from '../../../../components/ui/Alert';
import { AUTH_TEXT } from '../../constants/auth.constants';

/**
 * @class LinkInvalidNotice
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-04
 * @owasp A07 AC-SEC-LGN-01-07
 * In plain words: `render` shows "This link is no longer valid" and the way on (ask an administrator to send it again). The wording of the HF page is not drawn, so this wording is
 * suggested and to be confirmed.
 */
export function LinkInvalidNotice() {
  return (
    <Alert kind="warning" title={AUTH_TEXT.linkInvalid.title} testId="link-invalid">
      {AUTH_TEXT.linkInvalid.body}
    </Alert>
  );
}

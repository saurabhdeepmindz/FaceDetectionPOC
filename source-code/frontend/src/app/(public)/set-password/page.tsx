/**
 * @file     src/app/(public)/set-password/page.tsx
 * @module   Sign-in
 * @description
 *   The /set-password page file.
 *   In plain words: the default export renders `SetPasswordRoute`; after the password it opens the next page, replacing this one so Back does not return to the form.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/app/(public)/set-password/page.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-01
 * @contract C-LGN01-06, C-LGN01-07
 */
'use client';

import { useRouter } from 'next/navigation';

import { PublicShell } from '../../../components/layout/PublicShell';
import { SetPasswordRoute } from '../../../features/auth/components/SetPasswordRoute';

/**
 * @class page
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-01
 * In plain words: the public page behind the link in the invitation or reset mail; it shows the form or the invalid-link notice inside the public shell (brand line and the narrow column).
 */
export default function SetPasswordPage() {
  const router = useRouter();
  return (
    <PublicShell>
      <SetPasswordRoute onDone={(to) => router.replace(to)} />
    </PublicShell>
  );
}

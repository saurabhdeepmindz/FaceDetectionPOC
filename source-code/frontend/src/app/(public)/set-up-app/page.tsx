/**
 * @file     src/app/(public)/set-up-app/page.tsx
 * @module   Sign-in
 * @description
 *   The /set-up-app page file.
 *   In plain words: the default export renders `SecondFactorSetupRoute` inside the public shell; after the first right code it opens the page the server named, replacing this one.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/app/(public)/set-up-app/page.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-019
 * @subtask  ST-LGN01-019-FE-01
 * @contract C-LGN01-08
 */
'use client';

import { useRouter } from 'next/navigation';

import { PublicShell } from '../../../components/layout/PublicShell';
import { QrCodeImage } from '../../../features/auth/components/QrCodeImage';
import { SecondFactorSetupRoute } from '../../../features/auth/components/SecondFactorSetupRoute';

/**
 * @class page
 * @story US-LGN01-019
 * @subtask ST-LGN01-019-FE-01
 * In plain words: the public page that follows the password step of an invitation (or an app reset); it shows the key and the code field, and on a right code opens the person's console page.
 */
export default function SetUpAppPage() {
  const router = useRouter();
  return (
    <PublicShell>
      <SecondFactorSetupRoute onDone={(to) => router.replace(to)} renderPicture={(uri) => <QrCodeImage value={uri} />} />
    </PublicShell>
  );
}

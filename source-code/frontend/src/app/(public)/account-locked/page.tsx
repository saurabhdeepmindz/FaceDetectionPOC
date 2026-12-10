/**
 * @file     src/app/(public)/account-locked/page.tsx
 * @module   Sign-in
 * @description
 *   The page the mailed recovery notice links to.
 *   In plain words: shows who unlocks the account; it needs no session and reads only the kind of account from the link.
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
'use client';

import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense } from 'react';

import { PublicShell } from '../../../components/layout/PublicShell';
import { ROUTES } from '../../../constants/addressMap';
import { AccountLockedNotice } from '../../../features/auth/components/AccountLockedNotice';

function LockedNotice() {
  const router = useRouter();
  const query = useSearchParams();
  return (
    <PublicShell>
      <AccountLockedNotice who={query.get('who')} onBack={() => router.replace(ROUTES.login)} />
    </PublicShell>
  );
}

/** @class page: the default export shows the notice. */
export default function AccountLockedPage() {
  return (
    <Suspense>
      <LockedNotice />
    </Suspense>
  );
}

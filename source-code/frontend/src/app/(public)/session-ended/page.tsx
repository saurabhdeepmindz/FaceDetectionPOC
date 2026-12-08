/**
 * @file     src/app/(public)/session-ended/page.tsx
 * @module   Session
 * @description
 *   The Session ended page.
 *   In plain words: shows the notice and sends the person to sign-in again with the page to return to; the idle figure and the page come from the address and are checked here.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-01
 */
'use client';

import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense } from 'react';

import { PublicShell } from '../../../components/layout/PublicShell';
import { SessionExpiredNotice } from '../../../features/auth/components/SessionExpiredNotice';
import { loginAddressFor } from '../../../proxy';

function readMinutes(raw: string | null): number | null {
  return raw !== null && /^[0-9]{1,4}$/.test(raw) ? Number(raw) : null;
}

function EndedNotice() {
  const router = useRouter();
  const query = useSearchParams();
  return (
    <PublicShell>
      <SessionExpiredNotice idleMinutes={readMinutes(query.get('idle_minutes'))} onSignInAgain={() => router.replace(loginAddressFor(query.get('return_to')))} />
    </PublicShell>
  );
}

/** @class page: the default export shows the notice (the card list names the notice; the page is the place it is shown). */
export default function SessionEndedPage() {
  return (
    <Suspense>
      <EndedNotice />
    </Suspense>
  );
}

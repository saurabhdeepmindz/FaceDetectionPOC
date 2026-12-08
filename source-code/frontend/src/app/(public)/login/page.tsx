/**
 * @file     src/app/(public)/login/page.tsx
 * @module   Sign-in
 * @description
 *   Administrator enters username and password on the sign-in page.
 *   In plain words: the page of the sign-in: it shows the sign-in route and moves on with the router.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/app/(public)/login/page.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-01
 * @contract C-LGN01-01
 */
'use client';

import { useRouter, useSearchParams } from 'next/navigation';
import { Suspense } from 'react';

import { LoginRoute } from '../../../features/auth';
import { ROUTES } from '../../../constants/addressMap';
import { keepReturnPage } from '../../../proxy';

function LoginWithReturn() {
  const router = useRouter();
  const returnTo = keepReturnPage(useSearchParams().get('return_to')) ?? undefined;
  const toForgot = () => router.push(ROUTES.forgotPassword);
  return <LoginRoute onForgot={toForgot} onCannotUseApp={() => router.push(`${ROUTES.forgotPassword}?kind=second_factor`)} returnTo={returnTo} onSignedIn={(to) => router.replace(to)} />;
}

/**
 * @class page
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-01
 * In plain words: the default export renders `LoginRoute`; the page in `?return_to=` is passed on only when it is a console page of this site; after the
 * right code it opens the page the server named (replacing this page, so Back does not return to the form).
 */
export default function LoginPage() {
  return (
    <Suspense>
      <LoginWithReturn />
    </Suspense>
  );
}

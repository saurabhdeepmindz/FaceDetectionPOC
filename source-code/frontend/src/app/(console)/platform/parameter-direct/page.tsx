/**
 * @file     src/app/(console)/platform/parameter-direct/page.tsx
 * @module   Tenant parameters
 * @description
 *   The Change a Parameter Directly page of the platform.
 *   In plain words: the default export shows `DirectRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-005
 * @subtask  ST-PLT05-005-FE-04
 * @contract C-PLT05-03
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { DirectRoute, DIRECT_PATH } from '../../../../features/parameters';

/**
 * @class page
 * @story US-PLT05-005
 * @subtask ST-PLT05-005-FE-04
 * In plain words: the page behind the menu item.
 */
export default function Screen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(DIRECT_PATH)}`), [router]);
  return <DirectRoute onSessionEnded={toEnded} />;
}

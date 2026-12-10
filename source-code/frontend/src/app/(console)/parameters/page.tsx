/**
 * @file     src/app/(console)/parameters/page.tsx
 * @module   Tenant parameters
 * @description
 *   The Parameters page of the console.
 *   In plain words: the default export shows `ParametersRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003
 * @subtask  ST-PLT05-003-FE-06
 * @contract C-PLT05-03
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { ParametersRoute, PARAMETERS_PATH } from '../../../features/parameters';

/**
 * @class page
 * @story US-PLT05-003
 * @subtask ST-PLT05-003-FE-06
 * In plain words: the page behind the menu item.
 */
export default function Screen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(PARAMETERS_PATH)}`), [router]);
  return <ParametersRoute onSessionEnded={toEnded} />;
}

/**
 * @file     src/app/(console)/platform/parameter-history/page.tsx
 * @module   Tenant parameters
 * @description
 *   The Parameter History page of the platform.
 *   In plain words: the default export shows `HistoryRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-008
 * @subtask  ST-PLT05-003-FE-06
 * @contract C-PLT05-03
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { HistoryRoute, PLATFORM_HISTORY_PATH } from '../../../../features/parameters';

/**
 * @class page
 * @story US-PLT05-008
 * @subtask ST-PLT05-003-FE-06
 * In plain words: the page behind the menu item.
 */
export default function Screen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(PLATFORM_HISTORY_PATH)}`), [router]);
  return <HistoryRoute platform onSessionEnded={toEnded} />;
}

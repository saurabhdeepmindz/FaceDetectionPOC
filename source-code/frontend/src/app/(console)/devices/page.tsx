/**
 * @file     src/app/(console)/devices/page.tsx
 * @module   Device registry
 * @description
 *   The Devices page of the console.
 *   In plain words: the default export shows `DevicesRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003
 * @subtask  ST-API10-003-FE-08
 * @contract C-API10-03
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { DEVICES_PATH, DevicesRoute } from '../../../features/devices';

/**
 * @class page
 * @story US-API10-003
 * @subtask ST-API10-003-FE-08
 * In plain words: the page behind the menu item.
 */
export default function Screen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(DEVICES_PATH)}`), [router]);
  return <DevicesRoute onSessionEnded={toEnded} />;
}

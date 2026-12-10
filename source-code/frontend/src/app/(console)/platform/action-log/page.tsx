/**
 * @file     src/app/(console)/platform/action-log/page.tsx
 * @module   Platform action log
 * @description
 *   The Action Log page of the platform.
 *   In plain words: the default export shows `ActionLogRoute`; a Super Administrator and a Support person read it; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-06
 * @contract C-PLT04-07
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { ACTION_LOG_PATH, ActionLogRoute } from '../../../../features/actionlog';
import { sessionStore } from '../../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-PLT04-007
 * @subtask ST-PLT04-007-FE-06
 * In plain words: the page behind the Action Log menu item.
 */
export default function ActionLogScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(ACTION_LOG_PATH)}`), [router]);
  return <ActionLogRoute isSupport={view?.role === 'platform_support'} onSessionEnded={toEnded} />;
}

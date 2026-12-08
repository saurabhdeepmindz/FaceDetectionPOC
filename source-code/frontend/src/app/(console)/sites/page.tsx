/**
 * @file     src/app/(console)/sites/page.tsx
 * @module   Sites
 * @description
 *   The Sites and Groups page of the console.
 *   In plain words: the default export shows `SitesRoute`; a tenant administrator may change, a viewer only reads; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006
 * @subtask  ST-TEN04-006-FE-06
 * @contract C-TEN04-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { SITES_PATH, SitesRoute } from '../../../features/sites';
import { sessionStore } from '../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-TEN04-006
 * @subtask ST-TEN04-006-FE-06
 * In plain words: the page behind the Sites and Groups menu item.
 */
export default function SitesScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(SITES_PATH)}`), [router]);
  return <SitesRoute canChange={view?.role === 'tenant_admin'} onSessionEnded={toEnded} />;
}

/**
 * @file     src/app/(console)/platform/overview/page.tsx
 * @module   Platform overview
 * @description
 *   The Platform Overview page of the console.
 *   In plain words: the default export shows `PlatformOverviewRoute`; only a Super Administrator sees the Create tenant button; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-006
 * @subtask  ST-PLT03-006-FE-05
 * @contract C-PLT03-03
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { PlatformDashboardRoute } from '../../../../features/monitoring';
import { PlatformOverviewRoute } from '../../../../features/tenants';
import { sessionStore } from '../../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-PLT03-006
 * @subtask ST-PLT03-006-FE-05
 * In plain words: the page behind the Platform Overview menu item.
 */
export default function PlatformOverviewScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const go = useCallback((path: string) => router.push(path), [router]);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(ROUTES.platformOverview)}`), [router]);
  return (
    <>
      <PlatformOverviewRoute canCreate={view?.role === 'platform_super_admin'} onGo={go} onSessionEnded={toEnded} />
      <PlatformDashboardRoute onSessionEnded={toEnded} />
    </>
  );
}

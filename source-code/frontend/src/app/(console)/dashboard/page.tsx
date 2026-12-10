/**
 * @file     src/app/(console)/dashboard/page.tsx
 * @module   Tenant dashboard
 * @description
 *   The Tenant Dashboard page of the console.
 *   In plain words: the default export shows `DashboardRoute`; a tenant administrator and a viewer both read and export; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-008
 * @subtask  ST-TEN01-008-FE-06
 * @contract C-TEN01-03
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { API_KEYS_PATH, DASHBOARD_PATH, DashboardRoute } from '../../../features/monitoring';
import { sessionStore } from '../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-TEN01-008
 * @subtask ST-TEN01-008-FE-06
 * In plain words: the page behind the Dashboard menu item.
 */
export default function DashboardScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(DASHBOARD_PATH)}`), [router]);
  const toKeys = useCallback(() => router.push(API_KEYS_PATH), [router]);
  return <DashboardRoute isViewer={view?.role === 'tenant_viewer'} onSessionEnded={toEnded} onOpenKeys={toKeys} />;
}

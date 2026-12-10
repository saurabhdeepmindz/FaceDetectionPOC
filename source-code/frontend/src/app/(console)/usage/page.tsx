/**
 * @file     src/app/(console)/usage/page.tsx
 * @module   Tenant usage
 * @description
 *   The Tenant Usage page of the console.
 *   In plain words: the default export shows `UsageRoute`; a tenant administrator and a viewer both read and export; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001
 * @subtask  ST-TEN08-001-FE-06
 * @contract C-TEN08-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { USAGE_PATH, UsageRoute } from '../../../features/usage';
import { sessionStore } from '../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-TEN08-001
 * @subtask ST-TEN08-001-FE-06
 * In plain words: the page behind the Tenant Usage menu item.
 */
export default function UsageScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(USAGE_PATH)}`), [router]);
  return <UsageRoute isViewer={view?.role === 'tenant_viewer'} onSessionEnded={toEnded} />;
}

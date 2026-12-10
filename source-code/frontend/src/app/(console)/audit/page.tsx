/**
 * @file     src/app/(console)/usage/page.tsx
 * @module   Tenant usage
 * @description
 *   The Audit Log Viewer page of the console.
 *   In plain words: the default export shows `AuditLogRoute`; a tenant administrator and a viewer both read and export; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002
 * @subtask  ST-TEN07-002-FE-06
 * @contract C-TEN07-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { AUDIT_PATH, AuditLogRoute } from '../../../features/monitoring';
import { sessionStore } from '../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-TEN07-002
 * @subtask ST-TEN07-002-FE-06
 * In plain words: the page behind the Audit Log Viewer menu item.
 */
export default function AuditLogScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(AUDIT_PATH)}`), [router]);
  return <AuditLogRoute isViewer={view?.role === 'tenant_viewer'} onSessionEnded={toEnded} />;
}

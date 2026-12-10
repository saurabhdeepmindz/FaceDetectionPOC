/**
 * @file     src/app/(console)/accuracy/page.tsx
 * @module   Accuracy and speed dashboard
 * @description
 *   The Accuracy and Speed Dashboard page of the console.
 *   In plain words: the default export shows `AccuracyRoute`; a tenant administrator and a viewer both read and export; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-009
 * @subtask  ST-TEN10-009-FE-07
 * @contract C-TEN10-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { ACCURACY_PATH, AccuracyRoute } from '../../../features/monitoring';
import { sessionStore } from '../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-TEN10-009
 * @subtask ST-TEN10-009-FE-07
 * In plain words: the page behind the Accuracy menu item.
 */
export default function AccuracyScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(ACCURACY_PATH)}`), [router]);
  return <AccuracyRoute isViewer={view?.role === 'tenant_viewer'} onSessionEnded={toEnded} />;
}

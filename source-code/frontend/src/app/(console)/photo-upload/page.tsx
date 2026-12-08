/**
 * @file     src/app/(console)/photo-upload/page.tsx
 * @module   Employees
 * @description
 *   The Employee Photo Upload page of the console.
 *   In plain words: the default export shows `PhotoUploadRoute`; a tenant administrator may change, a viewer only reads; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-06
 * @contract C-TEN03-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useEffect, useState, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { PHOTO_UPLOAD_PATH, PhotoUploadRoute } from '../../../features/photo-upload';
import { sessionStore } from '../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-TEN03-005
 * @subtask ST-TEN03-005-FE-06
 * In plain words: the page behind the Employee Photo Upload menu item.
 */
export default function PhotoUploadScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(PHOTO_UPLOAD_PATH)}`), [router]);
  // An upload is opened again from its address (`?job=<id>`); the id is kept in the address, not in any employee data.
  const [jobId, setJobId] = useState<string | null>(null);
  const [ready, setReady] = useState(false);
  useEffect(() => {
    const id = new URLSearchParams(window.location.search).get('job');
    setJobId(id !== null && /^[0-9a-fA-F-]{36}$/.test(id) ? id : null);
    setReady(true);
  }, []);
  const started = useCallback((id: string) => window.history.replaceState(null, '', `${PHOTO_UPLOAD_PATH}?job=${id}`), []);
  return ready ? <PhotoUploadRoute canChange={view?.role === 'tenant_admin'} onSessionEnded={toEnded} jobId={jobId} onJobStarted={started} /> : null;
}

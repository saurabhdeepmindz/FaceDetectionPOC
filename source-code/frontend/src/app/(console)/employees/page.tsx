/**
 * @file     src/app/(console)/employees/page.tsx
 * @module   Employees
 * @description
 *   The Employee List page of the console.
 *   In plain words: the default export shows `EmployeesRoute`; a tenant administrator may change, a viewer only reads; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005
 * @subtask  ST-TEN02-005-FE-06
 * @contract C-TEN02-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useSyncExternalStore } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { EMPLOYEES_PATH, EmployeesRoute } from '../../../features/employees';
import { sessionStore } from '../../../store/sessionStore';

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class page
 * @story US-TEN02-005
 * @subtask ST-TEN02-005-FE-06
 * In plain words: the page behind the Employee List menu item.
 */
export default function EmployeesScreen() {
  const router = useRouter();
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(EMPLOYEES_PATH)}`), [router]);
  return <EmployeesRoute canChange={view?.role === 'tenant_admin'} onSessionEnded={toEnded} />;
}

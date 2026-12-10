/**
 * @file     src/app/(console)/reports/page.tsx
 * @module   Reports
 * @description
 *   The Reports page of the console.
 *   In plain words: the default export shows `ReportsRoute`; only a tenant Administrator may open it; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API06-001
 * @subtask  ST-API06-001-FE-04
 * @contract C-API06-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { REPORTS_PATH, ReportsRoute } from '../../../features/reports';

/**
 * @class page
 * @story US-API06-001
 * @subtask ST-API06-001-FE-04
 * In plain words: the page behind the Reports menu item.
 */
export default function ReportsScreen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(REPORTS_PATH)}`), [router]);
  return <ReportsRoute onSessionEnded={toEnded} />;
}

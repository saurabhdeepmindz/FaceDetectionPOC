/**
 * @file     src/app/(console)/platform/models/page.tsx
 * @module   Platform models and parameters
 * @description
 *   The Models and Parameters page of the console.
 *   In plain words: the default export shows `PlatformModelsRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-07
 * @contract C-PLT05-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { PlatformModelsRoute } from '../../../../features/platform-models';

/**
 * @class page
 * @story US-PLT05-001
 * @subtask ST-PLT05-001-FE-07
 * In plain words: the page behind the Models and Parameters menu item.
 */
export default function PlatformModelsScreen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent('/platform/models')}`), [router]);
  return <PlatformModelsRoute onSessionEnded={toEnded} />;
}

/**
 * @file     src/app/(console)/api-keys/page.tsx
 * @module   ApiKeys
 * @description
 *   The API keys page of the console.
 *   In plain words: the default export shows `KeysRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001
 * @subtask  ST-TEN05-001-FE-06
 * @contract C-TEN05-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { API_KEYS_PATH, KeysRoute } from '../../../features/api-keys';

/**
 * @class page
 * @story US-TEN05-001
 * @subtask ST-TEN05-001-FE-06
 * In plain words: the page behind the API Keys menu item.
 */
export default function ApiKeysScreen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(API_KEYS_PATH)}`), [router]);
  return <KeysRoute onSessionEnded={toEnded} />;
}

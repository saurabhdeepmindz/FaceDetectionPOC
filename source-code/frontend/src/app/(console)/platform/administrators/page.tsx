/**
 * @file     src/app/(console)/platform/administrators/page.tsx
 * @module   Users
 * @description
 *   The platform user list page of the console.
 *   In plain words: the default export shows `UsersRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-06
 * @contract C-LGN01-03
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { PLATFORM_USERS_PATH, UsersRoute } from '../../../../features/users';

/**
 * @class page
 * @story US-LGN01-003
 * @subtask ST-LGN01-003-FE-06
 * In plain words: the page behind the platform user list menu item.
 */
export default function UsersScreen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(PLATFORM_USERS_PATH)}`), [router]);
  return <UsersRoute variant="platform" onSessionEnded={toEnded} />;
}

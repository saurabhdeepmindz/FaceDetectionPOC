/**
 * @file     src/app/(console)/platform/sign-in-settings/page.tsx
 * @module   Sign-in settings
 * @description
 *   The Sign-in Settings page of the platform.
 *   In plain words: the default export shows `AuthSettingsRoute`; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-06
 * @contract C-LGN01-05
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { AUTH_SETTINGS_PATH, AuthSettingsRoute } from '../../../../features/authsettings';

/**
 * @class page
 * @story US-LGN01-005
 * @subtask ST-LGN01-005-FE-06
 * In plain words: the page behind the Sign-in Settings menu item.
 */
export default function SignInSettingsScreen() {
  const router = useRouter();
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(AUTH_SETTINGS_PATH)}`), [router]);
  return <AuthSettingsRoute onSessionEnded={toEnded} />;
}

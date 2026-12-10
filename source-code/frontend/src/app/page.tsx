/**
 * @file     src/app/page.tsx
 * @module   Sign-in
 * @description
 *   The address of the console with no path.
 *   In plain words: opening the console's plain address takes the person to the sign-in page (before this it showed a 404).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-01
 * @contract C-LGN01-01
 */
import { redirect } from 'next/navigation';

export default function RootPage(): never {
  redirect('/login');
}

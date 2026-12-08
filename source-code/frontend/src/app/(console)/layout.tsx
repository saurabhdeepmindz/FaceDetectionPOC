/**
 * @file     src/app/(console)/layout.tsx
 * @module   Console
 * @description
 *   The layout of every signed-in page.
 *   In plain words: the default export puts the page inside the console frame.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/app/(console)/layout.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 * @contract C-LGN01-05, C-LGN01-10
 */
'use client';

import { usePathname, useRouter } from 'next/navigation';
import type { ReactNode } from 'react';

import { ConsoleLayoutRoute } from '../../features/console';

/**
 * @class layout
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-12
 * In plain words: the signed-in pages live in this group; the frame, the menu of the role and Sign out come from `ConsoleLayoutRoute`.
 */
export default function ConsoleLayout({ children }: { children: ReactNode }) {
  const router = useRouter();
  const path = usePathname() ?? '/';
  return (
    <ConsoleLayoutRoute path={path} navigate={(to) => router.replace(to)}>
      {children}
    </ConsoleLayoutRoute>
  );
}

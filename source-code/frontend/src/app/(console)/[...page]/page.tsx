/**
 * @file     src/app/(console)/[...page]/page.tsx
 * @module   Console
 * @description
 *   Page of a menu item that is not built yet.
 *   In plain words: the default export shows the coming-soon page for a known menu address and the not-found page for any other.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/app/(console)/[...page]/page.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 */
'use client';

import { notFound, usePathname } from 'next/navigation';

import { ComingSoonPage, NAV_ITEMS } from '../../../features/console';

/**
 * @class page
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-12
 * In plain words: a page that has its own file wins; the other menu addresses land here and say they are built later; an address that is no menu item is not found.
 */
export default function UnbuiltPage() {
  const path = usePathname();
  const item = NAV_ITEMS.find((candidate) => candidate.href === path);
  if (!item) notFound();
  return <ComingSoonPage title={item.label} />;
}

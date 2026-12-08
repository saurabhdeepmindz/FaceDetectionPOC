/**
 * @file     src/app/(public)/layout.tsx
 * @module   Front-end shared pieces
 * @description
 *   PublicLayout: the frame of every page that needs no session.
 *   In plain words: a main area for the page and nothing else: no menu, no user name, no call to the server.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/app/(public)/layout.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-02
 */
import type { ReactNode } from 'react';

/**
 * @class PublicLayout
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-02
 * In plain words: shows the page inside one `main` area; it reads no session and shows no console menu, so a signed-out visitor sees nothing of the console.
 */
export default function PublicLayout({ children }: { children: ReactNode }) {
  return (
    <div data-testid="public-layout">
      <main id="main" data-testid="public-main">
        {children}
      </main>
    </div>
  );
}

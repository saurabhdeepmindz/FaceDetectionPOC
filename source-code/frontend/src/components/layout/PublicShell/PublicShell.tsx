/**
 * @file     src/components/layout/PublicShell/PublicShell.tsx
 * @module   Layout
 * @description
 *   PublicShell: the brand and the narrow column of the sign-in pages.
 *   In plain words: the product name above the page card; nothing of the console.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/components/layout/PublicShell/PublicShell.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-10
 */
import type { ReactNode } from 'react';

export interface PublicShellProps {
  children: ReactNode;
}

/**
 * @class PublicShell
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-10
 * In plain words: `lg` column with the `lg-brand` line (logo, FaceDetectAPI, Administration console) and the page under it.
 */
export function PublicShell({ children }: PublicShellProps) {
  return (
    <div className="lg" data-testid="public-shell">
      <div className="lg-brand">
        <span className="lg-logo" aria-hidden="true">FD</span>
        <span>
          <b>FaceDetectAPI</b>
          <small>Administration console</small>
        </span>
      </div>
      {children}
    </div>
  );
}

/**
 * @file     src/app/layout.tsx
 * @module   Sign-in
 * @description
 *   The root layout of the console.
 *   In plain words: loads the two style files of the high-fidelity pages once; the pages sit inside it.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-01
 */
import type { ReactNode } from 'react';

import '../styles/hf-tokens.css';
import '../styles/hf-ui.css';
import '../styles/hf-login.css';

export const metadata = { title: 'FaceDetectAPI administration console' };

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

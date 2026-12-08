/**
 * @file     src/features/auth/hooks/useSignOut.ts
 * @module   Session
 * @description
 *   Signed-out administrator sees the Session ended page and returns to the same page.
 *   In plain words: the sign-out entry of every console menu: the server first, then the screen state, then the sign-in page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/hooks/useSignOut.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-05
 * @contract C-LGN01-05
 */
import { useCallback } from 'react';

import { ROUTES } from '../../../constants/addressMap';
import { sessionStore } from '../../../store/sessionStore';

export interface SignOutOptions {
  /** The call that ends the session on the server (`AuthService.signOut`). */
  signOut: () => Promise<void>;
  navigate: (path: string) => void;
}

/**
 * @class useSignOut
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-05
 * @contract C-LGN01-05
 * In plain words: `signOut()` ends the session on the server first; whatever the answer, the screen state is cleared and the sign-in page opens.
 */
export function useSignOut({ signOut, navigate }: SignOutOptions) {
  const run = useCallback(async (): Promise<void> => {
    try {
      await signOut();
    } catch {
      /* the screen state is cleared below either way */
    } finally {
      sessionStore.clear();
      navigate(ROUTES.login);
    }
  }, [signOut, navigate]);
  return { signOut: run };
}

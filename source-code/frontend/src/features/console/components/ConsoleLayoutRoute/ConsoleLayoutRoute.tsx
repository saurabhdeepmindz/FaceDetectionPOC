/**
 * @file     src/features/console/components/ConsoleLayoutRoute/ConsoleLayoutRoute.tsx
 * @module   Console
 * @description
 *   The frame of every signed-in page.
 *   In plain words: `render` looks up the role (once), shows the console frame with the menu of the role, sends an ended session to the Session ended page with this page to return to, and signs out through the server.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/console/components/ConsoleLayoutRoute/ConsoleLayoutRoute.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-12
 * @contract C-LGN01-05, C-LGN01-10
 */
import { useEffect, useSyncExternalStore } from 'react';
import type { ReactNode } from 'react';

import { ConsoleShell } from '../../../../components/layout/ConsoleShell';
import { ROUTES } from '../../../../constants/addressMap';
import { sessionStore } from '../../../../store/sessionStore';
import { type MeRequest, useCurrentRole } from '../../../auth/hooks/useCurrentRole';
import { type AuthTransport, postAuth } from '../../../auth/hooks/useSignIn';
import { useSignOut } from '../../../auth/hooks/useSignOut';

export const LOGOUT_PATH = '/admin/v1/auth/logout';

export interface ConsoleLayoutRouteProps {
  path: string;
  navigate: (to: string) => void;
  children: ReactNode;
  whoAmI?: MeRequest;
  transport?: AuthTransport;
}

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class ConsoleLayoutRoute
 * @story US-LGN01-021
 * @subtask ST-LGN01-021-FE-12
 * @contract C-LGN01-05, C-LGN01-10
 * In plain words: the role comes from the screen state (asked from the server once when it is not there); an ended session opens Session ended with this page as the one to return to
 * (the page is not shown); a lookup that cannot be answered still shows the frame (the server decides each action); Sign out ends the session on the server, clears the state and opens sign-in.
 */
export function ConsoleLayoutRoute({ path, navigate, children, whoAmI, transport = postAuth }: ConsoleLayoutRouteProps) {
  const lookup = useCurrentRole(whoAmI);
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  const { signOut } = useSignOut({
    signOut: async () => {
      await transport(LOGOUT_PATH, {});
    },
    navigate,
  });

  useEffect(() => {
    if (lookup === 'ended') navigate(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(path)}`);
  }, [lookup, navigate, path]);

  if (lookup === 'ended') return null;
  return (
    <ConsoleShell role={view?.role ?? null} path={path} onSignOut={() => void signOut()}>
      {children}
    </ConsoleShell>
  );
}

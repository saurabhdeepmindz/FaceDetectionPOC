/**
 * @file     src/features/users/components/UsersRoute/UsersRoute.tsx
 * @module   Users
 * @description
 *   The user list route.
 *   In plain words: the page and the hook together; an ended session opens the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-05
 * @contract C-LGN01-03
 */
import { useEffect } from 'react';

import { useUsers } from '../../hooks/useUsers';
import type { UsersService } from '../../services/users.service';
import { UsersPage } from '../UsersPage';

export interface UsersRouteProps {
  variant: 'tenant' | 'platform';
  onSessionEnded: () => void;
  service?: Pick<UsersService, 'list' | 'unlock' | 'change' | 'invite' | 'setRole' | 'invitation' | 'remove' | 'resetFactor'>;
}

/**
 * @class UsersRoute
 * @story US-LGN01-003
 * @subtask ST-LGN01-003-FE-05
 * @contract C-LGN01-03
 */
export function UsersRoute({ variant, onSessionEnded, service }: UsersRouteProps) {
  const { state, unlocks, changes, inviteOutcome, removed, remove, resetFactor, unlock, disable, enable, setRole, invite, resend, cancel, reload } = useUsers(service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return (
    <UsersPage
      variant={variant}
      state={state}
      unlocks={unlocks}
      changes={changes}
      onUnlock={(id) => void unlock(id)}
      onDisable={(id) => void disable(id)}
      onEnable={(id) => void enable(id)}
      invite={inviteOutcome}
      onInvite={(name, role) => void invite(name, role)}
      onChangeRole={(id, role) => void setRole(id, role)}
      onResend={(id) => void resend(id)}
      onCancelInvitation={(id) => void cancel(id)}
      onRetry={() => void reload()}
      onRemove={(id, name) => void remove(id, name)}
      onResetFactor={(id) => void resetFactor(id)}
      removed={removed}
    />
  );
}

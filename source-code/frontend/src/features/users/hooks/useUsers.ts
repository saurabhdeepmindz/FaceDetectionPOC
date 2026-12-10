/**
 * @file     src/features/users/hooks/useUsers.ts
 * @module   Users
 * @description
 *   useUsers: the account list, the unlock of one row, and disabling or enabling it.
 *   In plain words: `unlocks` holds the outcome of each unlock by id; a second click while it runs does nothing; a 401 ends the screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-03
 * @contract C-LGN01-03
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { usersService } from '../services/users.service';
import type { UsersService } from '../services/users.service';
import type { UserRow } from '../types/users.types';

export type UsersState = { kind: 'loading' } | { kind: 'ready'; items: UserRow[]; readOnly?: boolean } | { kind: 'session_ended' } | { kind: 'failed' };
export type InviteOutcome = { kind: 'idle' } | { kind: 'inviting' } | { kind: 'invited'; username: string } | { kind: 'forbidden' } | { kind: 'conflict' } | { kind: 'mail_failed' } | { kind: 'invalid' } | { kind: 'failed' };
export type ChangeOutcome =
  | { kind: 'working' }
  | { kind: 'sent' }
  | { kind: 'cancelled' }
  | { kind: 'conflict' }
  | { kind: 'mail_failed' }
  | { kind: 'role_changed' }
  | { kind: 'disabled' }
  | { kind: 'enabled' }
  | { kind: 'factor_reset' }
  | { kind: 'nothing_to_reset' }
  | { kind: 'factor_mail_failed' }
  | { kind: 'last_super_admin' }
  | { kind: 'last_tenant_admin' }
  | { kind: 'forbidden' }
  | { kind: 'not_found' }
  | { kind: 'failed' };
export type UnlockOutcome = { kind: 'unlocking' } | { kind: 'unlocked' } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'failed' };

/**
 * @class useUsers
 * @story US-LGN01-003
 * @subtask ST-LGN01-003-FE-03
 * @contract C-LGN01-03
 */
export function useUsers(service: Pick<UsersService, 'list' | 'unlock' | 'change' | 'invite' | 'setRole' | 'invitation' | 'remove' | 'resetFactor'> = usersService) {
  const [state, setState] = useState<UsersState>({ kind: 'loading' });
  const [unlocks, setUnlocks] = useState<Record<string, UnlockOutcome>>({});
  const [changes, setChanges] = useState<Record<string, ChangeOutcome>>({});
  const [inviteOutcome, setInviteOutcome] = useState<InviteOutcome>({
    kind: 'idle',
  });
  const [removed, setRemoved] = useState<string | null>(null);
  const running = useRef(new Set<string>());

  const reload = useCallback(async (): Promise<void> => {
    setState({ kind: 'loading' });
    try {
      const r = await service.list();
      setState(r.kind === 'ok' ? { kind: 'ready', items: r.items, readOnly: r.readOnly } : r);
      if (r.kind === 'ok') {
        setUnlocks({});
        setChanges({});
        setRemoved(null);
      }
    } catch {
      setState({ kind: 'failed' });
    }
  }, [service]);

  useEffect(() => {
    void reload();
  }, [reload]);

  const unlock = useCallback(
    async (id: string): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setUnlocks((now) => ({ ...now, [id]: { kind: 'unlocking' } }));
      try {
        const r = await service.unlock(id);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else setUnlocks((now) => ({ ...now, [id]: { kind: r.kind } }));
      } catch {
        setUnlocks((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [service],
  );

  const change = useCallback(
    async (id: string, action: 'disable' | 'enable'): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setChanges((now) => ({ ...now, [id]: { kind: 'working' } }));
      try {
        const r = await service.change(id, action);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'changed') {
          setChanges((now) => ({
            ...now,
            [id]: { kind: action === 'disable' ? 'disabled' : 'enabled' },
          }));
          setState((now) =>
            now.kind === 'ready'
              ? {
                  kind: 'ready',
                  items: now.items.map((p) => (p.id === id ? { ...p, status: r.status } : p)),
                }
              : now,
          );
        } else setChanges((now) => ({ ...now, [id]: { kind: r.kind } }));
      } catch {
        setChanges((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [service],
  );
  const disable = useCallback((id: string) => change(id, 'disable'), [change]);
  const enable = useCallback((id: string) => change(id, 'enable'), [change]);

  const setRole = useCallback(
    async (id: string, role: string): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setChanges((now) => ({ ...now, [id]: { kind: 'working' } }));
      try {
        const r = await service.setRole(id, role);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'changed') {
          setChanges((now) => ({ ...now, [id]: { kind: 'role_changed' } }));
          setState((now) =>
            now.kind === 'ready'
              ? {
                  kind: 'ready',
                  items: now.items.map((p) => (p.id === id ? { ...p, role: r.role } : p)),
                }
              : now,
          );
        } else setChanges((now) => ({ ...now, [id]: { kind: r.kind } }));
      } catch {
        setChanges((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [service],
  );

  const invitation = useCallback(
    async (id: string, action: 'resend' | 'cancel'): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setChanges((now) => ({ ...now, [id]: { kind: 'working' } }));
      try {
        const r = await service.invitation(id, action);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else
          setChanges((now) => ({
            ...now,
            [id]: {
              kind: r.kind === 'done' ? (action === 'resend' ? 'sent' : 'cancelled') : r.kind,
            },
          }));
      } catch {
        setChanges((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [service],
  );
  const resend = useCallback((id: string) => invitation(id, 'resend'), [invitation]);
  const cancel = useCallback((id: string) => invitation(id, 'cancel'), [invitation]);

  const remove = useCallback(
    async (id: string, username: string): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setChanges((now) => ({ ...now, [id]: { kind: 'working' } }));
      try {
        const r = await service.remove(id);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'removed') {
          setChanges((now) => {
            const { [id]: _gone, ...rest } = now;
            return rest;
          });
          setRemoved(username);
          setState((now) => (now.kind === 'ready' ? { ...now, items: now.items.filter((p) => p.id !== id) } : now));
        } else setChanges((now) => ({ ...now, [id]: { kind: r.kind } }));
      } catch {
        setChanges((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [service],
  );

  const resetFactor = useCallback(
    async (id: string): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setChanges((now) => ({ ...now, [id]: { kind: 'working' } }));
      try {
        const r = await service.resetFactor(id);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else
          setChanges((now) => ({
            ...now,
            [id]: {
              kind: r.kind === 'sent' ? 'factor_reset' : r.kind === 'conflict' ? 'nothing_to_reset' : r.kind === 'mail_failed' ? 'factor_mail_failed' : r.kind,
            },
          }));
      } catch {
        setChanges((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [service],
  );

  const inviting = useRef(false);
  const invite = useCallback(
    async (username: string, role: string): Promise<void> => {
      if (inviting.current) return;
      inviting.current = true;
      setInviteOutcome({ kind: 'inviting' });
      try {
        const r = await service.invite(username, role);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'invited') {
          setInviteOutcome({ kind: 'invited', username: r.person.username });
          setState((now) => (now.kind === 'ready' ? { kind: 'ready', items: [...now.items, r.person] } : now));
        } else setInviteOutcome({ kind: r.kind });
      } catch {
        setInviteOutcome({ kind: 'failed' });
      } finally {
        inviting.current = false;
      }
    },
    [service],
  );

  return {
    state,
    unlocks,
    changes,
    inviteOutcome,
    removed,
    remove,
    resetFactor,
    unlock,
    disable,
    enable,
    setRole,
    invite,
    resend,
    cancel,
    reload,
  };
}

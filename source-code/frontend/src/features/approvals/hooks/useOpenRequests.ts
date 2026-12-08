/**
 * @file     src/features/approvals/hooks/useOpenRequests.ts
 * @module   Approvals
 * @description
 *   Loads the open reset requests and approves one.
 *   In plain words: `useOpenRequests` loads the list on open; `approve(id)` sends one approval with a key made for that click, shows its outcome on the row and takes an approved row off the list.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-05
 * @contract C-LGN01-11
 * @owasp   A04 AC-SEC-LGN-01-11
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { resetRequestsService } from '../services/resetRequests.service';
import type { ResetRequestsService } from '../services/resetRequests.service';
import type { OpenRequest } from '../types/resetRequests.types';

export type ListState = { kind: 'loading' } | { kind: 'ready'; items: readonly OpenRequest[] } | { kind: 'session_ended' } | { kind: 'failed' };
export type UnlockState = { kind: 'unlocking' } | { kind: 'unlocked' } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'failed' };
export type RowState = { kind: 'approving' } | { kind: 'approved' } | { kind: 'forbidden' } | { kind: 'already_decided' } | { kind: 'not_found' } | { kind: 'mail_down' } | { kind: 'failed' };

const newKey = (): string => `approve-${crypto.randomUUID()}`;

/**
 * @class useOpenRequests
 * @story US-LGN01-011
 * @subtask ST-LGN01-011-FE-05
 * @contract C-LGN01-11
 * @owasp A04 AC-SEC-LGN-01-11
 * In plain words: `rows` holds the outcome of each approval by request id; a second click on the same row while its call runs does nothing; an approved row stays on screen as approved
 * until the list is loaded again (`reload`). A 401 on a click ends the screen like a 401 on the load.
 */
export function useOpenRequests(service: Pick<ResetRequestsService, 'list' | 'approve' | 'unlock'> = resetRequestsService) {
  const [list, setList] = useState<ListState>({ kind: 'loading' });
  const [rows, setRows] = useState<Record<string, RowState>>({});
  const [unlocks, setUnlocks] = useState<Record<string, UnlockState>>({});
  const running = useRef(new Set<string>());
  const unlocking = useRef(new Set<string>());

  const reload = useCallback(async (): Promise<void> => {
    setList({ kind: 'loading' });
    try {
      const result = await service.list();
      setList(result.kind === 'ok' ? { kind: 'ready', items: result.items } : result);
      if (result.kind === 'ok') {
        setRows({});
        setUnlocks({});
      }
    } catch {
      setList({ kind: 'failed' });
    }
  }, [service]);

  useEffect(() => {
    void reload();
  }, [reload]);

  const approve = useCallback(
    async (id: string): Promise<void> => {
      if (running.current.has(id)) return;
      running.current.add(id);
      setRows((now) => ({ ...now, [id]: { kind: 'approving' } }));
      try {
        const result = await service.approve(id, newKey());
        if (result.kind === 'session_ended') setList({ kind: 'session_ended' });
        else setRows((now) => ({ ...now, [id]: { kind: result.kind } }));
      } catch {
        setRows((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        running.current.delete(id);
      }
    },
    [service],
  );

  const unlock = useCallback(
    async (id: string): Promise<void> => {
      if (unlocking.current.has(id)) return;
      unlocking.current.add(id);
      setUnlocks((now) => ({ ...now, [id]: { kind: 'unlocking' } }));
      try {
        const result = await service.unlock(id);
        if (result.kind === 'session_ended') setList({ kind: 'session_ended' });
        else setUnlocks((now) => ({ ...now, [id]: { kind: result.kind } }));
      } catch {
        setUnlocks((now) => ({ ...now, [id]: { kind: 'failed' } }));
      } finally {
        unlocking.current.delete(id);
      }
    },
    [service],
  );

  return { list, rows, unlocks, approve, unlock, reload };
}

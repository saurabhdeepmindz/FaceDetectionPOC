/**
 * @file     src/features/api-keys/hooks/useKeys.ts
 * @module   ApiKeys
 * @description
 *   useKeys: the key list, making a key and revoking one.
 *   In plain words: the whole key is held only in memory until the person closes the panel; a second click while a call runs does nothing; a 401 ends the screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-03
 * @contract C-TEN05-01
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { keysService } from '../services/keys.service';
import type { KeysService } from '../services/keys.service';
import type { CreatedKey, KeyRow } from '../types/keys.types';

export type KeysState = { kind: 'loading' } | { kind: 'ready'; items: KeyRow[] } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type CreateOutcome = { kind: 'idle' } | { kind: 'making' } | { kind: 'invalid' } | { kind: 'forbidden' } | { kind: 'failed' };
export type RevokeOutcome = { kind: 'working' } | { kind: 'revoked' } | { kind: 'forbidden' } | { kind: 'conflict' } | { kind: 'failed' };

/**
 * @class useKeys
 * @story US-TEN05-001
 * @subtask ST-TEN05-001-FE-03
 * @contract C-TEN05-01
 */
export function useKeys(service: Pick<KeysService, 'list' | 'create' | 'revoke'> = keysService) {
  const [state, setState] = useState<KeysState>({ kind: 'loading' });
  const [createOutcome, setCreateOutcome] = useState<CreateOutcome>({ kind: 'idle' });
  const [created, setCreated] = useState<CreatedKey | null>(null);
  const [revokes, setRevokes] = useState<Record<string, RevokeOutcome>>({});
  const running = useRef(new Set<string>());

  const load = useCallback(
    async (quiet: boolean): Promise<void> => {
      if (!quiet) setState({ kind: 'loading' });
      try {
        const r = await service.list();
        setState(r.kind === 'ok' ? { kind: 'ready', items: r.items } : r);
      } catch {
        setState({ kind: 'failed' });
      }
    },
    [service],
  );

  useEffect(() => {
    void load(false);
  }, [load]);

  const reload = useCallback(() => load(false), [load]);

  const create = useCallback(
    async (label: string, scopes: string[]): Promise<void> => {
      if (running.current.has('create')) return;
      running.current.add('create');
      setCreateOutcome({ kind: 'making' });
      setCreated(null);
      try {
        const r = await service.create(label, scopes);
        if (r.kind === 'created') {
          setCreated(r.key);
          setCreateOutcome({ kind: 'idle' });
          await load(true);
        } else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else setCreateOutcome({ kind: r.kind });
      } catch {
        setCreateOutcome({ kind: 'failed' });
      } finally {
        running.current.delete('create');
      }
    },
    [service, load],
  );

  const revoke = useCallback(
    async (keyId: string): Promise<void> => {
      if (running.current.has(keyId)) return;
      running.current.add(keyId);
      setRevokes((now) => ({ ...now, [keyId]: { kind: 'working' } }));
      try {
        const r = await service.revoke(keyId);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else {
          setRevokes((now) => ({ ...now, [keyId]: { kind: r.kind } }));
          if (r.kind === 'revoked' || r.kind === 'conflict') await load(true);
        }
      } catch {
        setRevokes((now) => ({ ...now, [keyId]: { kind: 'failed' } }));
      } finally {
        running.current.delete(keyId);
      }
    },
    [service, load],
  );

  const closeSecret = useCallback(() => setCreated(null), []);

  return { state, createOutcome, created, revokes, create, revoke, closeSecret, reload };
}

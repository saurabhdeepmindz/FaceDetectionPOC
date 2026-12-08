/**
 * @file     src/features/sites/hooks/useSites.ts
 * @module   Sites
 * @description
 *   useSites: the list, adding an entry, renaming it and changing its state.
 *   In plain words: one outcome per row; a second click while a call runs does nothing; a 401 ends the screen; the list is read again quietly after a change.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-03
 * @contract C-TEN04-01
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { sitesService } from '../services/sites.service';
import type { SitesService } from '../services/sites.service';
import type { SiteRow } from '../types/sites.types';

export type SitesState = { kind: 'loading' } | { kind: 'ready'; items: SiteRow[] } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type AddOutcome = { kind: 'idle' } | { kind: 'adding' } | { kind: 'added' } | { kind: 'invalid' } | { kind: 'duplicate' } | { kind: 'too_many' } | { kind: 'forbidden' } | { kind: 'failed' };
export type RowOutcome = { kind: 'working' } | { kind: 'renamed' } | { kind: 'activated' } | { kind: 'deactivated' } | { kind: 'invalid' } | { kind: 'duplicate' } | { kind: 'invalid_transition' } | { kind: 'forbidden' } | { kind: 'failed' };

/**
 * @class useSites
 * @story US-TEN04-006
 * @subtask ST-TEN04-006-FE-03
 * @contract C-TEN04-01
 */
export function useSites(service: Pick<SitesService, 'list' | 'add' | 'rename' | 'setState'> = sitesService) {
  const [state, setState] = useState<SitesState>({ kind: 'loading' });
  const [addOutcome, setAddOutcome] = useState<AddOutcome>({ kind: 'idle' });
  const [rows, setRows] = useState<Record<string, RowOutcome>>({});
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

  const add = useCallback(
    async (name: string): Promise<void> => {
      if (running.current.has('add')) return;
      running.current.add('add');
      setAddOutcome({ kind: 'adding' });
      try {
        const r = await service.add(name);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'done') {
          setAddOutcome({ kind: 'added' });
          await load(true);
        } else setAddOutcome({ kind: r.kind === 'invalid_transition' ? 'failed' : r.kind });
      } catch {
        setAddOutcome({ kind: 'failed' });
      } finally {
        running.current.delete('add');
      }
    },
    [service, load],
  );

  const change = useCallback(
    async (siteId: string, call: () => ReturnType<SitesService['rename']>, done: 'renamed' | 'activated' | 'deactivated'): Promise<void> => {
      if (running.current.has(siteId)) return;
      running.current.add(siteId);
      setRows((now) => ({ ...now, [siteId]: { kind: 'working' } }));
      try {
        const r = await call();
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'done') {
          setRows((now) => ({ ...now, [siteId]: { kind: done } }));
          await load(true);
        } else setRows((now) => ({ ...now, [siteId]: { kind: r.kind === 'too_many' ? 'failed' : r.kind } }));
      } catch {
        setRows((now) => ({ ...now, [siteId]: { kind: 'failed' } }));
      } finally {
        running.current.delete(siteId);
      }
    },
    [load],
  );

  const rename = useCallback((siteId: string, name: string) => change(siteId, () => service.rename(siteId, name), 'renamed'), [change, service]);
  const setSiteState = useCallback((siteId: string, to: 'active' | 'deactivated') => change(siteId, () => service.setState(siteId, to), to === 'active' ? 'activated' : 'deactivated'), [change, service]);

  return { state, addOutcome, rows, add, rename, setSiteState, reload };
}

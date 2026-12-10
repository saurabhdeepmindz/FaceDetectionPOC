/**
 * @file     src/features/parameters/hooks/useDirectChange.ts
 * @module   Tenant parameters
 * @description
 *   The state of the direct change page.
 *   In plain words: reads the tenants for the picker, reads the values of the chosen tenant, and sends one change at a time.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-005
 * @subtask  ST-PLT05-005-FE-01
 * @contract C-PLT05-05
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import type { TenantListItem } from '../../tenants/types/tenant.types';
import { parametersService } from '../services/parameters.service';
import type { ParametersService } from '../services/parameters.service';
import type { TenantParametersAnswer } from '../types/parameters.types';

export type DirectState = { kind: 'idle' } | { kind: 'loading' } | { kind: 'ready'; data: TenantParametersAnswer } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'not_found' } | { kind: 'failed' };
export type TenantsState = { kind: 'loading' } | { kind: 'ready'; items: TenantListItem[] } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type DirectNote = { kind: 'none' } | { kind: 'done'; key: string } | { kind: 'error'; error: string };
type Service = Pick<ParametersService, 'tenantValues' | 'setDirect'>;
export interface TenantLister {
  listTenants: (query?: { limit?: number; offset?: number }) => Promise<{ kind: string; page?: { items: TenantListItem[] } }>;
}

/**
 * @class useDirectChange
 * @story US-PLT05-005
 * @subtask ST-PLT05-005-FE-01
 * @contract C-PLT05-05
 * @owasp A01
 * In plain words: `choose` loads the values of a tenant; `apply` sends one change and reloads the values; a second change at the same moment is ignored.
 */
export function useDirectChange(tenantLister: TenantLister, service: Service = parametersService) {
  const [tenants, setTenants] = useState<TenantsState>({ kind: 'loading' });
  const [tenantId, setTenantId] = useState('');
  const [state, setState] = useState<DirectState>({ kind: 'idle' });
  const [note, setNote] = useState<DirectNote>({ kind: 'none' });
  const [busy, setBusy] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const working = useRef(false);

  useEffect(() => {
    let live = true;
    tenantLister
      .listTenants({ limit: 100 })
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok' && r.page) setTenants({ kind: 'ready', items: r.page.items });
        else setTenants({ kind: r.kind === 'forbidden' || r.kind === 'session_ended' ? r.kind : 'failed' });
      })
      .catch(() => {
        if (live) setTenants({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [tenantLister, attempt]);

  useEffect(() => {
    if (!tenantId) return;
    let live = true;
    service
      .tenantValues(tenantId)
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', data: r.data });
        else setState({ kind: r.kind === 'forbidden' || r.kind === 'session_ended' || r.kind === 'not_found' ? r.kind : 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, tenantId, attempt]);

  const choose = useCallback((id: string) => {
    setNote({ kind: 'none' });
    setTenantId(id);
    setState(id ? { kind: 'loading' } : { kind: 'idle' });
  }, []);

  const retry = useCallback(() => {
    setTenants((t) => (t.kind === 'ready' ? t : { kind: 'loading' }));
    if (tenantId) setState({ kind: 'loading' });
    setAttempt((n) => n + 1);
  }, [tenantId]);

  const apply = useCallback(
    async (key: string, value: number, reason: string): Promise<boolean> => {
      if (working.current || !tenantId) return false;
      working.current = true;
      setBusy(true);
      setNote({ kind: 'none' });
      try {
        const r = await service.setDirect(tenantId, key, value, reason);
        if (r.kind === 'ok') {
          setNote({ kind: 'done', key });
          setAttempt((n) => n + 1);
          return true;
        }
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else setNote({ kind: 'error', error: r.kind });
        return false;
      } catch {
        setNote({ kind: 'error', error: 'failed' });
        return false;
      } finally {
        working.current = false;
        setBusy(false);
      }
    },
    [service, tenantId],
  );

  return { tenants, tenantId, state, note, busy, choose, apply, retry };
}

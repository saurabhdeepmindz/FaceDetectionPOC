/**
 * @file     src/features/tenants/hooks/useTenantList.ts
 * @module   Tenant administration
 * @description
 *   useTenantList: the tenant list with its search, status filter and page.
 *   In plain words: a change of the search or the status goes back to the first page; only the newest answer is shown; a 401 ends the screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-15
 * @contract C-PLT01-01
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { tenantsService } from '../services/tenants.service';
import type { TenantsService } from '../services/tenants.service';
import type { TenantListItem, TenantStatus } from '../types/tenant.types';

export const PAGE_SIZE = 25;
export type TenantListState =
  | { kind: 'loading' }
  | { kind: 'ready'; items: TenantListItem[]; total: number }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

/**
 * @class useTenantList
 * @story US-PLT01-007
 * @subtask ST-PLT01-007-FE-15
 * @contract C-PLT01-01
 * In plain words: `state` is the page now shown; `setSearch` and `setStatus` start again from the first page; a slow old answer never replaces a newer one.
 */
export function useTenantList(service: Pick<TenantsService, 'listTenants'> = tenantsService) {
  const [search, setSearchValue] = useState('');
  const [status, setStatusValue] = useState<TenantStatus | ''>('');
  const [offset, setOffset] = useState(0);
  const [attempt, setAttempt] = useState(0);
  const [state, setState] = useState<TenantListState>({ kind: 'loading' });
  const latest = useRef(0);

  useEffect(() => {
    const mine = ++latest.current;
    setState({ kind: 'loading' });
    service
      .listTenants({ q: search.trim() || undefined, status: status || undefined, offset, limit: PAGE_SIZE })
      .then((r) => {
        if (mine !== latest.current) return;
        setState(r.kind === 'ok' ? { kind: 'ready', items: r.page.items, total: r.page.total } : { kind: r.kind });
      })
      .catch(() => {
        if (mine === latest.current) setState({ kind: 'failed' });
      });
  }, [service, search, status, offset, attempt]);

  const setSearch = useCallback((v: string) => {
    setSearchValue(v);
    setOffset(0);
  }, []);
  const setStatus = useCallback((v: TenantStatus | '') => {
    setStatusValue(v);
    setOffset(0);
  }, []);
  const clear = useCallback(() => {
    setSearchValue('');
    setStatusValue('');
    setOffset(0);
  }, []);
  const retry = useCallback(() => setAttempt((n) => n + 1), []);
  return { state, search, status, offset, setSearch, setStatus, setOffset, clear, retry };
}

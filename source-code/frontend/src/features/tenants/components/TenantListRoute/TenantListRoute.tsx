/**
 * @file     src/features/tenants/components/TenantListRoute/TenantListRoute.tsx
 * @module   Tenant administration
 * @description
 *   The tenant list route.
 *   In plain words: the page and the hook together; the Create tenant button shows for a super administrator only; an ended session opens the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-17
 * @contract C-PLT01-01
 */
import { useEffect, useSyncExternalStore } from 'react';

import { sessionStore } from '../../../../store/sessionStore';
import { useTenantList } from '../../hooks/useTenantList';
import type { TenantsService } from '../../services/tenants.service';
import { TenantListPage } from '../TenantListPage';

export interface TenantListRouteProps {
  onCreate: () => void;
  onOpen?: (id: string) => void;
  onSessionEnded: () => void;
  service?: Pick<TenantsService, 'listTenants'>;
}

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class TenantListRoute
 * @story US-PLT01-007
 * @subtask ST-PLT01-007-FE-17
 * @contract C-PLT01-01
 * In plain words: wires the list hook to the page; `canCreate` is true only for a super administrator.
 */
export function TenantListRoute({ onCreate, onOpen, onSessionEnded, service }: TenantListRouteProps) {
  const list = useTenantList(service);
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  useEffect(() => {
    if (list.state.kind === 'session_ended') onSessionEnded();
  }, [list.state.kind, onSessionEnded]);
  return (
    <TenantListPage
      state={list.state}
      search={list.search}
      status={list.status}
      offset={list.offset}
      canCreate={view?.role === 'platform_super_admin'}
      onSearch={list.setSearch}
      onStatus={list.setStatus}
      onPage={list.setOffset}
      onClear={list.clear}
      onRetry={list.retry}
      onCreate={onCreate}
      onOpen={onOpen}
    />
  );
}

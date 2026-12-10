/**
 * @file     src/features/parameters/components/DirectRoute/DirectRoute.tsx
 * @module   Tenant parameters
 * @description
 *   Connects the direct change screen to its data.
 *   In plain words: reads through the hook and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-005
 * @subtask  ST-PLT05-005-FE-03
 * @contract C-PLT05-05
 */
import { useEffect } from 'react';

import { tenantsService } from '../../../tenants/services/tenants.service';
import { useDirectChange } from '../../hooks/useDirectChange';
import type { TenantLister } from '../../hooks/useDirectChange';
import type { ParametersService } from '../../services/parameters.service';
import { DirectPage } from '../DirectPage';

export interface DirectRouteProps {
  onSessionEnded: () => void;
  service?: Pick<ParametersService, 'tenantValues' | 'setDirect'>;
  tenants?: TenantLister;
}

/**
 * @class DirectRoute
 * @story US-PLT05-005
 * @subtask ST-PLT05-005-FE-03
 * @contract C-PLT05-05
 */
export function DirectRoute({ onSessionEnded, service, tenants = tenantsService }: DirectRouteProps) {
  const d = useDirectChange(tenants, service);
  useEffect(() => {
    if (d.state.kind === 'session_ended' || d.tenants.kind === 'session_ended') onSessionEnded();
  }, [d.state.kind, d.tenants.kind, onSessionEnded]);
  return <DirectPage tenants={d.tenants} tenantId={d.tenantId} state={d.state} note={d.note} busy={d.busy} onChoose={d.choose} onApply={d.apply} onRetry={d.retry} />;
}

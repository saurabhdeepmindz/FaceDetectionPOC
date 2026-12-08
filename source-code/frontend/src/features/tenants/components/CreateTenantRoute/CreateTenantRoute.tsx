/**
 * @file     src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx
 * @module   Tenant administration
 * @description
 *   CreateTenantRoute: render.
 *   In plain words: joins the form, the create hook and the result page; shows no form to a role that may not create.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/components/CreateTenantRoute/CreateTenantRoute.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-02
 * @contract C-PLT01-02
 */
import { useEffect, useSyncExternalStore } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { useCurrentRole } from '../../../auth';
import type { MeRequest } from '../../../auth';
import { sessionStore } from '../../../../store/sessionStore';
import { TENANT_TEXT } from '../../constants/tenant.constants';
import { useCreateTenant } from '../../hooks/useCreateTenant';
import { useResendInvitation } from '../../hooks/useResendInvitation';
import type { TenantsService } from '../../services/tenants.service';
import { CreateTenantPage } from '../CreateTenantPage';
import { TenantCreatedResult } from '../TenantCreatedResult';
import type { CreatedTenant } from '../../types/tenant.types';

export interface CreateTenantRouteProps {
  onCancel: () => void;
  onBackToList: () => void;
  onSessionEnded: () => void;
  /** For tests: stand-ins for the calls. */
  service?: Pick<TenantsService, 'createTenant' | 'resendInvitation'>;
  /** For tests: stand-in for the "who am I" call. */
  whoAmI?: MeRequest;
}

const roleNow = () => sessionStore.get()?.role ?? null;

function Result({ tenant, service, onBackToList }: { tenant: CreatedTenant; service?: CreateTenantRouteProps['service']; onBackToList: () => void }) {
  const resend = useResendInvitation(tenant.id, service);
  return <TenantCreatedResult tenant={tenant} resend={resend.state} resendBusy={resend.busy} onResend={() => void resend.resend()} onBackToList={onBackToList} />;
}

/**
 * @class CreateTenantRoute
 * @story US-PLT01-010
 * @subtask ST-PLT01-010-FE-02
 * @contract C-PLT01-02
 * @owasp A01 AC-SEC-PLT-05-01
 * In plain words: after a page load the role is asked of the server (CD-15) and nothing is shown until it answers; a role that is known and is not the Platform Super
 * Administrator sees a sentence and no form; a role that could not be learnt (the server was not reached) sees the form, and the server decides (it answers 403).
 * A session that ended, here or at the lookup, goes to the Session ended page.
 */
export function CreateTenantRoute({ onCancel, onBackToList, onSessionEnded, service, whoAmI }: CreateTenantRouteProps) {
  const lookup = useCurrentRole(whoAmI);
  const role = useSyncExternalStore(sessionStore.subscribe, roleNow, () => null);
  const create = useCreateTenant(service);
  const ended = create.state.kind === 'session_ended' || lookup === 'ended';
  useEffect(() => {
    if (ended) onSessionEnded();
  }, [ended, onSessionEnded]);
  if (role !== null && role !== 'platform_super_admin') {
    return (
      <Alert kind="info" testId="create-tenant-view-only">
        {TENANT_TEXT.viewOnly}
      </Alert>
    );
  }
  if (ended || lookup === 'checking') return null;
  if (create.state.kind === 'created') return <Result tenant={create.state.tenant} service={service} onBackToList={onBackToList} />;
  return <CreateTenantPage state={create.state} busy={create.busy} onSubmit={(v) => void create.submit(v)} onCancel={onCancel} />;
}

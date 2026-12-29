/**
 * @file     src/features/tenants/components/TenantDetailRoute/TenantDetailRoute.tsx
 * @module   Tenant administration
 * @description
 *   The tenant detail route.
 *   In plain words: the page and the hook together; only a super administrator may change anything; an ended session opens the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-05
 * @contract C-PLT01-04
 */
import { useEffect, useSyncExternalStore } from 'react';

import { sessionStore } from '../../../../store/sessionStore';
import { useInvitationLink } from '../../hooks/useInvitationLink';
import { useResendInvitation } from '../../hooks/useResendInvitation';
import { useTenantDetail } from '../../hooks/useTenantDetail';
import { useTenantKeep } from '../../hooks/useTenantKeep';
import { useTenantLimits } from '../../hooks/useTenantLimits';
import type { TenantKeepService } from '../../services/tenant-keep.service';
import type { TenantLimitsService } from '../../services/tenant-limits.service';
import type { TenantsService } from '../../services/tenants.service';
import { TenantDetailPage } from '../TenantDetailPage';
import { TenantInvitationPanel } from '../TenantInvitationPanel';
import { TenantKeepPanel } from '../TenantKeepPanel';
import { TenantLimitsPanel } from '../TenantLimitsPanel';

export interface TenantDetailRouteProps {
  tenantId: string;
  onBack: () => void;
  onSessionEnded: () => void;
  service?: Pick<TenantsService, 'getTenant' | 'changeStatus' | 'setLimits' | 'resendInvitation' | 'newInvitationLink'> & Partial<Pick<TenantsService, 'deleteTenant'>>;
  limitsService?: Pick<TenantLimitsService, 'getFeatures' | 'setFeatures' | 'getAllowance'>;
  keepService?: Pick<TenantKeepService, 'setKeepMonths'>;
}

const subscribe = (notify: () => void) => sessionStore.subscribe(notify);
const snapshot = () => sessionStore.get();

/**
 * @class TenantDetailRoute
 * @story US-PLT01-004
 * @subtask ST-PLT01-004-FE-05
 * @contract C-PLT01-04
 * In plain words: wires the detail hook to the page; `canChange` is true only for a super administrator.
 */
export function TenantDetailRoute({ tenantId, onBack, onSessionEnded, service, limitsService, keepService }: TenantDetailRouteProps) {
  const detail = useTenantDetail(tenantId, service);
  const limits = useTenantLimits(tenantId, limitsService);
  const keep = useTenantKeep(tenantId, detail.retry, onSessionEnded, keepService);
  const resend = useResendInvitation(tenantId, service);
  const invitationLink = useInvitationLink(tenantId, service);
  const view = useSyncExternalStore(subscribe, snapshot, snapshot);
  useEffect(() => {
    if (detail.state.kind === 'session_ended' || limits.state.kind === 'session_ended') onSessionEnded();
  }, [detail.state.kind, limits.state.kind, onSessionEnded]);
  const canChange = view?.role === 'platform_super_admin';
  return (
    <TenantDetailPage
      state={detail.state}
      statusNote={detail.statusNote}
      limitsNote={detail.limitsNote}
      deleteNote={detail.deleteNote}
      canChange={canChange}
      onStatus={(target, reason, confirm, done) => void detail.changeStatus(target, reason, confirm, done)}
      onLimits={(a, b) => void detail.saveLimits(a, b)}
      onDelete={(confirm, reason) => {
        void detail.deleteTenant(confirm, reason).then((ok) => {
          if (ok) onBack();
        });
      }}
      onRetry={detail.retry}
      onBack={onBack}
      extra={
        <>
          <TenantLimitsPanel
            state={limits.state}
            note={limits.note}
            canChange={canChange}
            finished={detail.state.kind === 'ready' && detail.state.tenant.status === 'offboarded'}
            onSave={(f) => void limits.save(f)}
            onRetry={limits.retry}
          />
          {canChange && detail.state.kind === 'ready' && detail.state.tenant.status !== 'offboarded' ? <TenantInvitationPanel state={resend.state} busy={resend.busy} onResend={() => void resend.resend()} link={{ state: invitationLink.state, busy: invitationLink.busy, onMake: () => void invitationLink.make(), onHide: invitationLink.clear }} /> : null}
          {detail.state.kind === 'ready' ? <TenantKeepPanel key={`k-${detail.state.tenant.keep_months ?? 12}`} months={detail.state.tenant.keep_months ?? 12} canChange={canChange} note={keep.note} onSave={(m) => void keep.save(m)} /> : null}
        </>
      }
    />
  );
}

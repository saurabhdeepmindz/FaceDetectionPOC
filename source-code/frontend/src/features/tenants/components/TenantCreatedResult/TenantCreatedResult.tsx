/**
 * @file     src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx
 * @module   Tenant administration
 * @description
 *   TenantCreatedResult: render, renderNotSent.
 *   In plain words: the success box and the next steps; when the invitation was not sent, a warning with Send again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/components/TenantCreatedResult/TenantCreatedResult.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-01
 * @contract C-PLT01-02, C-PLT01-06
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Card } from '../../../../components/ui/Card';
import { DELIVERY_OPTIONS, REGIONS, RESULT_TEXT } from '../../constants/tenant.constants';
import type { ResendState } from '../../hooks/useResendInvitation';
import type { CreatedTenant } from '../../types/tenant.types';

export interface TenantCreatedResultProps {
  tenant: CreatedTenant;
  resend: ResendState;
  resendBusy: boolean;
  onResend: () => void;
  onBackToList: () => void;
}

const R = RESULT_TEXT;
const labelOf = (list: ReadonlyArray<{ value: string; label: string }>, value: string | null) => list.find((o) => o.value === value)?.label ?? '';

function resendNote(state: ResendState): { kind: 'success' | 'danger' | 'warning'; text: string } | null {
  switch (state.kind) {
    case 'sent':
      return { kind: 'success', text: R.resentOk };
    case 'already_accepted':
      return { kind: 'warning', text: R.alreadyAccepted };
    case 'not_sent':
    case 'failed':
    case 'forbidden':
    case 'session_ended':
      return { kind: 'danger', text: R.resentFailed };
    default:
      return null;
  }
}

/**
 * @class TenantCreatedResult
 * @story US-PLT01-011
 * @subtask ST-PLT01-011-FE-01
 * @owasp A03 AC-SEC-PLT-05-03
 * In plain words: `render` shows what was created and where the invitation went (the address as the server masked it); `renderNotSent` replaces the
 * sentence with a warning and a Send again button. Names and addresses are shown as text only.
 */
export function TenantCreatedResult({ tenant, resend, resendBusy, onResend, onBackToList }: TenantCreatedResultProps) {
  const sent = tenant.invitation_sent || resend.kind === 'sent';
  const type = labelOf(DELIVERY_OPTIONS, tenant.delivery_type);
  const region = labelOf(REGIONS, tenant.region);
  const number = tenant.display_no === null ? '' : `TEN-${String(tenant.display_no).padStart(3, '0')} `;
  const note = resendNote(resend);
  return (
    <div data-testid="tenant-created">
      <Alert kind="success" title={R.createdTitle} testId="tenant-created-box">
        {` Tenant ${number}(${tenant.name}, code ${tenant.short_code}) was issued its unique identifier. `}
        {sent ? (
          <>
            An invitation was sent to <b>{tenant.first_admin.email}</b>; it is valid for 7 days.
          </>
        ) : null}
      </Alert>
      {sent ? null : renderNotSent(onResend, resendBusy)}
      {note ? (
        <div style={{ marginTop: 12 }}>
          <Alert kind={note.kind} testId="resend-note">
            {note.text}
          </Alert>
        </div>
      ) : null}
      <div style={{ height: 16 }} />
      <Card>
        <h2>{R.nextSteps}</h2>
        <ul className="tl">
          {R.steps.map((s, i) => {
            const done = i === 0 || (i === 1 && sent);
            return (
              <li key={s.title}>
                <span className={`dot ${done ? 'done' : i === 1 ? 'cur' : ''}`}>{done ? '\u2713' : String(i + 1)}</span>
                <b>{i === 1 && !sent ? R.notSentTitle : s.title}</b>
                <span>{s.note(type, region)}</span>
              </li>
            );
          })}
        </ul>
        <div style={{ display: 'flex', gap: 8, marginTop: 16 }}>
          <Button variant="neutral" onClick={onBackToList}>
            {R.backToList}
          </Button>
        </div>
      </Card>
    </div>
  );
}

/** The warning of a tenant whose invitation was not sent: it says so and offers Send again. */
function renderNotSent(onResend: () => void, busy: boolean) {
  return (
    <div style={{ marginTop: 12 }} data-testid="invitation-not-sent">
      <Alert kind="warning" title={R.notSentTitle}>
        {` ${R.notSentBody}`}
      </Alert>
      <div style={{ marginTop: 8 }}>
        <Button variant="outline" busy={busy} onClick={onResend}>
          {R.sendAgain}
        </Button>
      </div>
    </div>
  );
}

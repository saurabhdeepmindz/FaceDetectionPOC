/**
 * @file     src/features/tenants/components/TenantDetailPage/TenantDetailPage.tsx
 * @module   Tenant administration
 * @description
 *   The state and limits of one tenant.
 *   In plain words: shows the facts, the state buttons (suspend, reactivate, offboard with the short code typed again) and the limits form; a role that may not change sees them as text only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-04
 * @contract C-PLT01-04
 */
import { useState } from 'react';
import type { ReactNode } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { ALLOWANCE_RANGE, REASON_MAX, REASON_MIN, RPM_RANGE, TENANT_DETAIL_TEXT as T, TENANT_LIST_TEXT as L } from '../../constants/tenant.constants';
import type { DetailState, Note } from '../../hooks/useTenantDetail';
import type { TenantStatus } from '../../types/tenant.types';

export interface TenantDetailPageProps {
  state: DetailState;
  statusNote: Note | null;
  limitsNote: Note | null;
  deleteNote?: Note | null;
  canChange: boolean;
  onStatus: (target: TenantStatus, reason: string, confirm: string | undefined, done: string) => void;
  onLimits: (requestsPerMinute: number, monthlyAllowance: number) => void;
  onDelete?: (confirm: string, reason?: string) => void;
  onRetry: () => void;
  onBack: () => void;
  /** More cards of the same tenant (the allowance and the capabilities), shown under the limits. */
  extra?: ReactNode;
}

const inRange = (n: number, r: readonly [number, number]) => Number.isInteger(n) && n >= r[0] && n <= r[1];
const NOTE_CLASS = { ok: 'help', error: 'alert danger' } as const;

function NoteLine({ note, okText, id }: { note: Note | null; okText: string; id: string }) {
  if (!note || note.kind === 'busy') return null;
  const ok = note.kind === 'ok';
  return (
    <div className={NOTE_CLASS[note.kind]} role={ok ? 'status' : 'alert'} data-testid={id}>
      {ok ? okText : (T.errors[note.error] ?? T.errors.failed)}
    </div>
  );
}

function StateCard({ tenant, canChange, note, onStatus }: { tenant: { status: TenantStatus; short_code: string; usage_retain_until?: string }; canChange: boolean; note: Note | null; onStatus: TenantDetailPageProps['onStatus'] }) {
  const [asking, setAsking] = useState<TenantStatus | null>(null);
  const [reason, setReason] = useState('');
  const [typed, setTyped] = useState('');
  const busy = note?.kind === 'busy';
  const S = T.state;
  const finished = tenant.status === 'offboarded';
  const close = () => {
    setAsking(null);
    setReason('');
    setTyped('');
  };
  const reasonOk = reason.trim().length >= REASON_MIN;
  const codeOk = asking !== 'offboarded' || typed.trim().toLowerCase() === tenant.short_code.toLowerCase();
  const question = asking === 'suspended' ? S.suspendQuestion : asking === 'active' ? S.reactivateQuestion : S.offboardNote;
  const confirmText = asking === 'suspended' ? S.confirmSuspend : asking === 'active' ? S.confirmReactivate : S.confirmOffboard;
  return (
    <div className="card" data-testid="state-card">
      <div className="card-body">
        <h2>{S.title}</h2>
        <p>
          <span className={`badge ${tenant.status === 'active' ? 'b-success' : tenant.status === 'suspended' ? 'b-warning' : 'b-neutral'}`} data-testid="status-badge">
            {L.statusName[tenant.status]}
          </span>
        </p>
        {finished && tenant.usage_retain_until ? <p className="help" data-testid="kept-until">{S.keptUntil(tenant.usage_retain_until.slice(0, 10))}</p> : null}
        {canChange && !finished ? (
          <>
            <div>
              {tenant.status === 'active' ? (
                <Button variant="outline" busy={busy} onClick={() => setAsking('suspended')}>
                  {S.suspend}
                </Button>
              ) : (
                <Button busy={busy} onClick={() => setAsking('active')}>
                  {S.reactivate}
                </Button>
              )}{' '}
              <Button variant="danger-outline" disabled={busy} onClick={() => setAsking('offboarded')}>
                {S.offboard}
              </Button>
            </div>
            {tenant.status === 'active' && !asking ? <p className="help">{S.suspendNote}</p> : null}
            {asking ? (
              <div data-testid="status-dialog" role="group" aria-label={confirmText}>
                <p className="help" data-testid="status-question">{question}</p>
                <Input label={S.reasonLabel} value={reason} maxLength={REASON_MAX} onChange={(e) => setReason(e.target.value)} />
                <p className="help" data-testid="reason-left">{S.reasonLeft(REASON_MAX - reason.length)}</p>
                {reason !== '' && !reasonOk ? <p className="help" data-testid="reason-required">{S.reasonRequired}</p> : null}
                {asking === 'offboarded' ? <Input label={`${S.confirmLabel} (${tenant.short_code})`} value={typed} maxLength={16} onChange={(e) => setTyped(e.target.value)} /> : null}
                {asking === 'offboarded' && typed !== '' && !codeOk ? <p className="help" data-testid="code-mismatch" role="alert">{S.codeMismatch(tenant.short_code)}</p> : null}
                <Button
                  variant={asking === 'offboarded' ? 'danger' : 'primary'}
                  busy={busy}
                  disabled={!reasonOk || !codeOk}
                  onClick={() => {
                    onStatus(asking, reason.trim(), asking === 'offboarded' ? typed.trim() : undefined, S.done[asking]);
                    close();
                  }}
                >
                  {confirmText}
                </Button>{' '}
                <Button variant="text" onClick={close}>
                  {S.cancel}
                </Button>
              </div>
            ) : null}
          </>
        ) : null}
        <NoteLine note={note} okText={note?.kind === 'ok' ? note.text : ''} id="status-note" />
      </div>
    </div>
  );
}

function LimitsCard({ limits, finished, canChange, note, onLimits }: { limits: { requests_per_minute: number; monthly_allowance: number } | null; finished: boolean; canChange: boolean; note: Note | null; onLimits: TenantDetailPageProps['onLimits'] }) {
  const [rpm, setRpm] = useState(limits ? String(limits.requests_per_minute) : '');
  const [allowance, setAllowance] = useState(limits ? String(limits.monthly_allowance) : '');
  const [shown, setShown] = useState(false);
  const R = T.limits;
  const rpmN = rpm.trim() === '' ? NaN : Number(rpm);
  const allowanceN = allowance.trim() === '' ? NaN : Number(allowance);
  const rpmError = shown && !inRange(rpmN, RPM_RANGE) ? R.rpmRange : undefined;
  const allowanceError = shown && !inRange(allowanceN, ALLOWANCE_RANGE) ? R.allowanceRange : undefined;
  const editable = canChange && !finished && limits !== null;
  const submit = () => {
    setShown(true);
    if (inRange(rpmN, RPM_RANGE) && inRange(allowanceN, ALLOWANCE_RANGE)) onLimits(rpmN, allowanceN);
  };
  return (
    <div className="card" data-testid="limits-card">
      <div className="card-body">
        <h2>{R.title}</h2>
        {limits === null ? <p className="help">{R.none}</p> : null}
        {finished ? <p className="help">{R.offboarded}</p> : null}
        {limits !== null ? (
          <>
            <Input label={R.rpm} inputMode="numeric" value={rpm} disabled={!editable} error={rpmError} onChange={(e) => setRpm(e.target.value)} />
            <Input label={R.allowance} inputMode="numeric" value={allowance} disabled={!editable} error={allowanceError} onChange={(e) => setAllowance(e.target.value)} />
          </>
        ) : null}
        {editable ? (
          <Button busy={note?.kind === 'busy'} onClick={submit}>
            {note?.kind === 'busy' ? R.saving : R.save}
          </Button>
        ) : null}
        <NoteLine note={note} okText={R.saved} id="limits-note" />
      </div>
    </div>
  );
}

function DeleteCard({ shortCode, note, onDelete }: { shortCode: string; note: Note | null; onDelete: (confirm: string, reason?: string) => void }) {
  const [asking, setAsking] = useState(false);
  const [typed, setTyped] = useState('');
  const [reason, setReason] = useState('');
  const busy = note?.kind === 'busy';
  const D = T.remove;
  const codeOk = typed.trim().toLowerCase() === shortCode.toLowerCase();
  const close = () => {
    setAsking(false);
    setTyped('');
    setReason('');
  };
  return (
    <div className="card" data-testid="delete-card">
      <div className="card-body">
        <h2>{D.title}</h2>
        <p className="help">{D.note}</p>
        {!asking ? (
          <Button variant="danger-outline" disabled={busy} onClick={() => setAsking(true)}>
            {D.button}
          </Button>
        ) : (
          <div data-testid="delete-dialog" role="group" aria-label={D.confirmButton}>
            <p className="help" data-testid="delete-question">{D.question}</p>
            <Input label={`${D.confirmLabel} (${shortCode})`} value={typed} maxLength={16} onChange={(e) => setTyped(e.target.value)} />
            {typed !== '' && !codeOk ? <p className="help" data-testid="delete-code-mismatch" role="alert">{T.state.codeMismatch(shortCode)}</p> : null}
            <Input label={D.reasonLabel} value={reason} maxLength={REASON_MAX} onChange={(e) => setReason(e.target.value)} />
            <Button
              variant="danger"
              busy={busy}
              disabled={!codeOk}
              onClick={() => onDelete(typed.trim(), reason.trim() || undefined)}
            >
              {D.confirmButton}
            </Button>{' '}
            <Button variant="text" disabled={busy} onClick={close}>
              {D.cancel}
            </Button>
          </div>
        )}
        <NoteLine note={note} okText="" id="delete-note" />
      </div>
    </div>
  );
}

/**
 * @class TenantDetailPage
 * @story US-PLT01-004
 * @subtask ST-PLT01-004-FE-04
 * @contract C-PLT01-04
 * @owasp A01 A03 AC-SEC-PLT-05-03
 * In plain words: the buttons are a convenience for a super administrator; the server decides each change again. The tenant name is shown as text only.
 */
export function TenantDetailPage({ state, statusNote, limitsNote, deleteNote = null, canChange, onStatus, onLimits, onDelete, onRetry, onBack, extra }: TenantDetailPageProps) {
  return (
    <section data-testid="tenant-detail">
      <p>
        <Button variant="text" small onClick={onBack}>
          {T.back}
        </Button>
      </p>
      {state.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'not_found' ? <Alert kind="danger" testId="not-found">{T.notFound}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="load-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' ? (
        <>
          <div className="page-head">
            <h1>
              <SafeText value={state.tenant.name} max={200} />
            </h1>
            <p className="sub">{T.intro}</p>
          </div>
          {!canChange ? <Alert kind="info" testId="view-only">{T.viewOnly}</Alert> : null}
          <dl className="facts" data-testid="facts">
            <dt>{T.facts.code}</dt>
            <dd>{state.tenant.display_no === null ? state.tenant.short_code : `TEN-${String(state.tenant.display_no).padStart(3, '0')} (${state.tenant.short_code})`}</dd>
            <dt>{T.facts.delivery}</dt>
            <dd>{L.delivery[state.tenant.delivery_type] ?? ''}</dd>
            <dt>{T.facts.region}</dt>
            <dd>{state.tenant.region ?? '-'}</dd>
            <dt>{T.facts.contact}</dt>
            <dd>
              <SafeText value={state.tenant.primary_contact} max={200} />
            </dd>
          </dl>
          <StateCard key={`s-${state.tenant.status}`} tenant={state.tenant} canChange={canChange} note={statusNote} onStatus={onStatus} />
          <LimitsCard key={`l-${state.tenant.limits?.requests_per_minute}-${state.tenant.limits?.monthly_allowance}`} limits={state.tenant.limits} finished={state.tenant.status === 'offboarded'} canChange={canChange} note={limitsNote} onLimits={onLimits} />
          {extra}
          {canChange && onDelete ? <DeleteCard key={`d-${state.tenant.id}`} shortCode={state.tenant.short_code} note={deleteNote} onDelete={onDelete} /> : null}
        </>
      ) : null}
    </section>
  );
}

/**
 * @file     src/features/tenants/components/TenantLimitsPanel/TenantLimitsPanel.tsx
 * @module   Tenant limits
 * @description
 *   The allowance of this month and the capability switches of one tenant.
 *   In plain words: shows the checks used with a warning from 80 per cent; the switches are boxes a super administrator ticks and saves; any other role sees them as text. The figures are the server's own.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009, US-PLT02-010
 * @subtask  ST-PLT02-009-FE-04
 * @contract C-PLT02-03
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { TENANT_LIMITS_TEXT as T } from '../../constants/tenant.constants';
import type { LimitsState, SaveNote } from '../../hooks/useTenantLimits';
import { FEATURE_NAMES } from '../../types/tenant-limits.types';
import type { Allowance, Features } from '../../types/tenant-limits.types';

export interface TenantLimitsPanelProps {
  state: LimitsState;
  note: SaveNote | null;
  canChange: boolean;
  finished: boolean;
  onSave: (features: Features) => void;
  onRetry: () => void;
}

function AllowanceCard({ allowance }: { allowance: Allowance | null }) {
  return (
    <div className="card" data-testid="allowance-card">
      <div className="card-body">
        <h2>{T.allowanceTitle}</h2>
        {allowance === null ? (
          <p className="help" data-testid="allowance-missing">{T.noAllowance}</p>
        ) : (
          <>
            <p data-testid="allowance-used">{T.used(allowance.used, allowance.monthly_allowance, allowance.percent)}</p>
            <progress value={Math.min(allowance.used, allowance.monthly_allowance)} max={Math.max(1, allowance.monthly_allowance)} aria-label={T.allowanceTitle} />
            {allowance.percent >= 100 ? <Alert kind="danger" testId="allowance-exhausted">{T.exhausted}</Alert> : null}
            {allowance.percent >= 80 && allowance.percent < 100 ? <Alert kind="warning" testId="allowance-warning">{T.warning}</Alert> : null}
            {allowance.warned ? <p className="help" data-testid="allowance-warned">{T.warned}</p> : null}
          </>
        )}
      </div>
    </div>
  );
}

function CapabilitiesCard({ features, note, canChange, finished, onSave }: { features: Features; note: SaveNote | null; canChange: boolean; finished: boolean; onSave: (f: Features) => void }) {
  const [draft, setDraft] = useState<Features>(features);
  const editable = canChange && !finished;
  const changed = FEATURE_NAMES.some((n) => draft[n] !== features[n]);
  const busy = note?.kind === 'busy';
  return (
    <div className="card" data-testid="capabilities-card">
      <div className="card-body">
        <h2>{T.capabilitiesTitle}</h2>
        <p className="help">{T.capabilitiesHelp}</p>
        {!canChange ? <p className="help" data-testid="capabilities-view-only">{T.viewOnly}</p> : null}
        {FEATURE_NAMES.map((name) => (
          <div key={name}>
            <label>
              <input type="checkbox" checked={draft[name]} disabled={!editable || busy} onChange={(e) => setDraft({ ...draft, [name]: e.target.checked })} /> {T.names[name]}
            </label>
          </div>
        ))}
        {editable ? (
          <Button busy={busy} disabled={!changed} onClick={() => onSave(draft)}>
            {busy ? T.saving : T.save}
          </Button>
        ) : null}
        {note?.kind === 'ok' ? <div className="help" role="status" data-testid="capabilities-note">{T.saved}</div> : null}
        {note?.kind === 'error' ? <div className="alert danger" role="alert" data-testid="capabilities-note">{T.errors[note.error] ?? T.errors.failed}</div> : null}
      </div>
    </div>
  );
}

/**
 * @class TenantLimitsPanel
 * @story US-PLT02-009, US-PLT02-010
 * @subtask ST-PLT02-009-FE-04
 * @contract C-PLT02-03
 * @owasp A01
 * In plain words: the ticks are a convenience for a super administrator; the server decides each change again.
 */
export function TenantLimitsPanel({ state, note, canChange, finished, onSave, onRetry }: TenantLimitsPanelProps) {
  if (state.kind === 'loading') return <p data-testid="limits-loading">{T.loading}</p>;
  if (state.kind === 'forbidden') return <Alert kind="danger" testId="limits-forbidden">{T.forbidden}</Alert>;
  if (state.kind === 'session_ended') return null;
  if (state.kind === 'failed') {
    return (
      <Alert kind="danger" testId="limits-failed">
        {T.loadFailed}{' '}
        <Button variant="text" small onClick={onRetry}>
          {T.retry}
        </Button>
      </Alert>
    );
  }
  return (
    <>
      <AllowanceCard allowance={state.allowance} />
      <CapabilitiesCard key={FEATURE_NAMES.map((n) => String(state.features[n])).join('-')} features={state.features} note={note} canChange={canChange} finished={finished} onSave={onSave} />
    </>
  );
}

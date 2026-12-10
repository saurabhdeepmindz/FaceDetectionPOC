/**
 * @file     src/features/parameters/components/DirectPage/DirectPage.tsx
 * @module   Tenant parameters
 * @description
 *   The Change a Parameter Directly screen.
 *   In plain words: pick a tenant, see its values, and change one at once with a reason; Support reads.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-005
 * @subtask  ST-PLT05-005-FE-02
 * @contract C-PLT05-05
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { DIRECT_TEXT as T, PARAMETER_NAMES, readTyped, showValue } from '../../constants/parameters.constants';
import type { DirectNote, DirectState, TenantsState } from '../../hooks/useDirectChange';
import type { ParameterItem } from '../../types/parameters.types';

export interface DirectPageProps {
  tenants: TenantsState;
  tenantId: string;
  state: DirectState;
  note: DirectNote;
  busy: boolean;
  onChoose: (id: string) => void;
  onApply: (key: string, value: number, reason: string) => Promise<boolean>;
  onRetry: () => void;
}

const nameOf = (i: ParameterItem): string => PARAMETER_NAMES[i.key] ?? i.name;

/**
 * @class DirectPage
 * @story US-PLT05-005
 * @subtask ST-PLT05-005-FE-02
 * @contract C-PLT05-05
 * @owasp A01 A03
 * In plain words: the server decides who may change; this page hides the buttons from a Support person, checks the range and the reason before it asks, and shows text from the server as text.
 */
export function DirectPage({ tenants, tenantId, state, note, busy, onChoose, onApply, onRetry }: DirectPageProps) {
  const [editing, setEditing] = useState<string | null>(null);
  const [value, setValue] = useState('');
  const [reason, setReason] = useState('');
  const [bad, setBad] = useState<{ value?: boolean; reason?: boolean }>({});
  const ready = state.kind === 'ready' ? state.data : null;

  const open = (i: ParameterItem) => {
    setEditing(i.key);
    setValue('');
    setReason('');
    setBad({});
  };
  const submit = (i: ParameterItem) => {
    const n = readTyped(i.key, value);
    const wrong = { value: n === null || n < i.min || n > i.max, reason: reason.trim().length < 3 || reason.trim().length > 500 };
    setBad(wrong);
    if (wrong.value || wrong.reason || n === null) return;
    void onApply(i.key, n, reason).then((ok) => {
      if (ok) setEditing(null);
    });
  };

  return (
    <section data-testid="direct-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {tenants.kind === 'loading' ? <p data-testid="direct-loading">{T.loading}</p> : null}
      {tenants.kind === 'forbidden' || state.kind === 'forbidden' ? <Alert kind="danger" testId="direct-forbidden">{T.forbidden}</Alert> : null}
      {tenants.kind === 'failed' || state.kind === 'failed' ? (
        <Alert kind="danger" testId="direct-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'not_found' ? <Alert kind="danger" testId="direct-not-found">{T.notFound}</Alert> : null}
      {note.kind === 'error' ? <Alert kind="danger" testId="direct-error">{T.refused[note.error] ?? T.refused.failed}</Alert> : null}
      {note.kind === 'done' ? <Alert kind="success" testId="direct-done">{T.done(PARAMETER_NAMES[note.key] ?? note.key, ready?.tenant ?? '')}</Alert> : null}
      {tenants.kind === 'ready' ? (
        <div>
          <label htmlFor="direct-tenant">{T.tenantLabel}</label>{' '}
          <select id="direct-tenant" data-testid="direct-tenant" value={tenantId} onChange={(e) => onChoose(e.target.value)}>
            <option value="">{T.tenantNone}</option>
            {tenants.items.map((t) => (
              <option key={t.id} value={t.id}>
                {t.name} ({t.short_code})
              </option>
            ))}
          </select>
        </div>
      ) : null}
      {state.kind === 'loading' ? <p data-testid="direct-values-loading">{T.loading}</p> : null}
      {ready ? (
        <>
          {ready.read_only ? <Alert kind="info" testId="direct-readonly">{T.readOnly}</Alert> : null}
          <h2><SafeText value={ready.tenant} max={120} /></h2>
          <div className="table-wrap">
            <table className="table" data-testid="direct-table">
              <thead>
                <tr>
                  {T.columns.map((c) => (
                    <th key={c} scope="col">
                      {c}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {ready.items.map((i) => (
                  <tr key={i.key} data-testid="direct-row">
                    <td>{nameOf(i)}</td>
                    <td>{showValue(i.key, i.value)} {i.source === 'default' ? '(standard)' : ''}</td>
                    <td>{showValue(i.key, i.min)} to {showValue(i.key, i.max)}</td>
                    <td>
                      {ready.read_only ? null : editing === i.key ? (
                        <form
                          onSubmit={(e) => {
                            e.preventDefault();
                            submit(i);
                          }}
                        >
                          <Input label={T.valueLabel} value={value} maxLength={8} inputMode="decimal" error={bad.value ? T.badValue(showValue(i.key, i.min), showValue(i.key, i.max)) : undefined} onChange={(e) => setValue(e.target.value)} data-testid="direct-value" />
                          <Input label={T.reasonLabel} help={T.reasonHelp} value={reason} maxLength={500} error={bad.reason ? T.badReason : undefined} onChange={(e) => setReason(e.target.value)} data-testid="direct-reason" />
                          <Button type="submit" variant="primary" small disabled={busy} busy={busy}>
                            {busy ? T.working : T.confirm}
                          </Button>{' '}
                          <Button variant="text" small onClick={() => setEditing(null)}>
                            {T.cancel}
                          </Button>
                        </form>
                      ) : (
                        <Button variant="outline" small onClick={() => open(i)}>
                          {T.change}
                        </Button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </>
      ) : null}
    </section>
  );
}

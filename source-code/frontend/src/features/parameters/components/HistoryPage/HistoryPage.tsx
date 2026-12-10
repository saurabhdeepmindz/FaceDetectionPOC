/**
 * @file     src/features/parameters/components/HistoryPage/HistoryPage.tsx
 * @module   Tenant parameters
 * @description
 *   The Parameter History screen.
 *   In plain words: a filter, the rows with who asked and who decided, more rows on request and a CSV export of the same filter; the same screen serves a tenant and the platform.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-008, US-PLT05-009
 * @subtask  ST-PLT05-008-FE-02
 * @contract C-PLT05-07, C-PLT05-08
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { SafeText } from '../../../../components/ui/SafeText';
import { HISTORY_TEXT as T, PARAMETER_NAMES, showValue } from '../../constants/parameters.constants';
import type { ExportNote, HistoryState } from '../../hooks/useParameterHistory';
import type { HistoryFilter } from '../../types/parameters.types';

export interface HistoryPageProps {
  platform: boolean;
  /** The tenants to choose from; null when the list could not be read (a typed id is then offered). */
  tenantOptions?: { id: string; label: string }[] | null;
  state: HistoryState;
  note: ExportNote | null;
  onApply: (filter: HistoryFilter) => boolean;
  onMore: () => void;
  onExport: () => void;
  onRetry: () => void;
}

/**
 * @class HistoryPage
 * @story US-PLT05-008, US-PLT05-009
 * @subtask ST-PLT05-008-FE-02
 * @contract C-PLT05-07, C-PLT05-08
 * @owasp A01 A03
 * In plain words: the server limits a tenant to its own rows; this page never sends a tenant for a tenant person; every cell is shown as text.
 */
export function HistoryPage({ platform, tenantOptions = null, state, note, onApply, onMore, onExport, onRetry }: HistoryPageProps) {
  const [from, setFrom] = useState('');
  const [to, setTo] = useState('');
  const [key, setKey] = useState('');
  const [tenant, setTenant] = useState('');
  const [bad, setBad] = useState(false);
  const busy = note?.kind === 'busy';
  return (
    <section data-testid="history-page">
      <h1>{T.title}</h1>
      <p className="help">{platform ? T.introPlatform : T.introTenant}</p>
      <form
        data-testid="history-filter"
        onSubmit={(e) => {
          e.preventDefault();
          setBad(!onApply({ from: from.trim(), to: to.trim(), key, tenant: platform ? tenant.trim() : '' }));
        }}
      >
        <label htmlFor="h-from">{T.from}</label> <input id="h-from" data-testid="h-from" type="date" value={from} onChange={(e) => setFrom(e.target.value)} />{' '}
        <label htmlFor="h-to">{T.to}</label> <input id="h-to" data-testid="h-to" type="date" value={to} onChange={(e) => setTo(e.target.value)} />{' '}
        <label htmlFor="h-key">{T.parameter}</label>{' '}
        <select id="h-key" data-testid="h-key" value={key} onChange={(e) => setKey(e.target.value)}>
          <option value="">{T.allParameters}</option>
          {Object.entries(PARAMETER_NAMES).map(([k, v]) => (
            <option key={k} value={k}>
              {v}
            </option>
          ))}
        </select>{' '}
        {platform ? (
          <>
            {tenantOptions ? (
              <>
                <label htmlFor="h-tenant">{T.tenant}</label>{' '}
                <select id="h-tenant" data-testid="h-tenant" value={tenant} onChange={(e) => setTenant(e.target.value)}>
                  <option value="">{T.tenantAll}</option>
                  {tenantOptions.map((o) => (
                    <option key={o.id} value={o.id}>
                      {o.label}
                    </option>
                  ))}
                </select>{' '}
              </>
            ) : (
              <>
                <label htmlFor="h-tenant">{T.tenantTyped}</label> <input id="h-tenant" data-testid="h-tenant" type="text" maxLength={36} value={tenant} onChange={(e) => setTenant(e.target.value)} />{' '}
              </>
            )}
          </>
        ) : null}
        <Button type="submit" variant="primary" small>
          {T.apply}
        </Button>{' '}
        <Button variant="outline" small busy={busy} disabled={busy} onClick={onExport}>
          {busy ? T.exporting : T.export}
        </Button>
      </form>
      {bad ? <div className="alert danger" role="alert" data-testid="history-bad-filter">{T.badFilter}</div> : null}
      {note?.kind === 'ok' ? <div className="help" role="status" data-testid="history-export-note">{T.exported}</div> : null}
      {note?.kind === 'error' ? <div className="alert danger" role="alert" data-testid="history-export-note">{T.exportErrors[note.error] ?? T.exportErrors.failed}</div> : null}
      {state.kind === 'loading' ? <p data-testid="history-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="history-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="history-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' ? (
        state.items.length === 0 ? (
          <p data-testid="history-empty">{T.empty}</p>
        ) : (
          <>
            <table className="table" data-testid="history-table">
              <thead>
                <tr>
                  {T.columns.filter((c) => platform || c !== 'Tenant').map((c) => (
                    <th key={c} scope="col">
                      {c}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {state.items.map((r) => (
                  <tr key={r.id} data-testid="history-row">
                    {platform ? <td><SafeText value={r.tenant} max={120} /></td> : null}
                    <td>{PARAMETER_NAMES[r.key] ?? r.key}</td>
                    <td>{showValue(r.key, r.old_value)}</td>
                    <td>{showValue(r.key, r.new_value)}</td>
                    <td>{T.states[r.state] ?? r.state}{r.origin === 'platform' ? ' (set by platform)' : ''}</td>
                    <td><SafeText value={r.requested_by} max={120} /></td>
                    <td>{T.clock(r.requested_at)}</td>
                    <td><SafeText value={r.decided_by} max={120} /></td>
                    <td>{T.clock(r.decided_at)}</td>
                    <td><SafeText value={r.reason} max={300} /></td>
                    <td><SafeText value={r.decision_note} max={300} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
            {state.next !== null ? (
              <Button variant="outline" small onClick={onMore}>
                {T.more}
              </Button>
            ) : null}
          </>
        )
      ) : null}
    </section>
  );
}

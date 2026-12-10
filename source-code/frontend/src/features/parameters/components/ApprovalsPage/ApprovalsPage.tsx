/**
 * @file     src/features/parameters/components/ApprovalsPage/ApprovalsPage.tsx
 * @module   Tenant parameters
 * @description
 *   The Parameter Approvals screen.
 *   In plain words: the requests of all tenants by state; a Super Administrator approves or rejects a waiting one with a note or reason; Support reads.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-006, US-PLT05-007
 * @subtask  ST-PLT05-006-FE-02
 * @contract C-PLT05-05, C-PLT05-06
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { SafeText } from '../../../../components/ui/SafeText';
import { APPROVALS_TEXT as T, PARAMETER_NAMES } from '../../constants/parameters.constants';
import type { ApprovalsState, RowNote } from '../../hooks/useApprovals';
import type { RequestView } from '../../types/parameters.types';

export interface ApprovalsPageProps {
  filter: string;
  state: ApprovalsState;
  rows: Record<number, RowNote>;
  onChoose: (state: string) => void;
  onDecide: (id: number, how: 'approve' | 'reject', text: string) => void;
  onRetry: () => void;
}

function Decision({ r, canDecide, note, onDecide }: { r: RequestView; canDecide: boolean; note: RowNote | undefined; onDecide: ApprovalsPageProps['onDecide'] }) {
  const [text, setText] = useState('');
  const working = note?.kind === 'working';
  if (r.state !== 'waiting') {
    return (
      <>
        {T.decided(T.filters[r.state] ?? r.state, r.decided_by, T.clock(r.decided_at))}
        {r.decision_note ? (
          <>
            {' '}
            <SafeText value={r.decision_note} max={300} />
          </>
        ) : null}
      </>
    );
  }
  return (
    <div>
      {canDecide ? (
        <>
          <label htmlFor={`note-${r.id}`}>{T.noteLabel}</label>{' '}
          <input id={`note-${r.id}`} data-testid={`note-input-${r.id}`} type="text" maxLength={300} value={text} onChange={(e) => setText(e.target.value)} aria-describedby={`note-help-${r.id}`} />
          <span className="help" id={`note-help-${r.id}`}> {T.noteHelp}</span>
          <br />
          <Button variant="primary" small busy={working} disabled={working} onClick={() => onDecide(r.id, 'approve', text)}>
            {working ? T.working : T.approve}
          </Button>{' '}
          <Button variant="outline" small disabled={working || text.trim().length < 3} onClick={() => onDecide(r.id, 'reject', text)}>
            {T.reject}
          </Button>
        </>
      ) : null}
      {note?.kind === 'error' ? <div className="alert danger" role="alert" data-testid={`row-error-${r.id}`}>{T.rowNotes[note.error] ?? T.rowNotes.failed}</div> : null}
    </div>
  );
}

/**
 * @class ApprovalsPage
 * @story US-PLT05-006, US-PLT05-007
 * @subtask ST-PLT05-006-FE-02
 * @contract C-PLT05-05, C-PLT05-06
 * @owasp A01 A03
 * In plain words: the server decides who may decide; this page only hides the buttons from a Support person; text from tenants is shown as text.
 */
export function ApprovalsPage({ filter, state, rows, onChoose, onDecide, onRetry }: ApprovalsPageProps) {
  const ready = state.kind === 'ready' ? state.data : null;
  return (
    <section data-testid="approvals-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      <label htmlFor="approvals-filter">{T.filterLabel}</label>{' '}
      <select id="approvals-filter" data-testid="approvals-filter" value={filter} onChange={(e) => onChoose(e.target.value)}>
        {Object.entries(T.filters).map(([k, v]) => (
          <option key={k} value={k}>
            {v}
          </option>
        ))}
      </select>
      {state.kind === 'loading' ? <p data-testid="approvals-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="approvals-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="approvals-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {ready ? (
        <>
          {ready.read_only ? <Alert kind="info" testId="approvals-readonly">{T.readOnly}</Alert> : null}
          {Object.entries(rows).map(([id, n]) => (n.kind === 'approved' || n.kind === 'rejected' ? <div key={id} className="help" role="status" data-testid={`row-note-${id}`}>{T.rowNotes[n.kind]}</div> : null))}
          {ready.items.length === 0 ? (
            <p data-testid="approvals-empty">{T.empty}</p>
          ) : (
            <table className="table" data-testid="approvals-table">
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
                {ready.items.map((r) => (
                  <tr key={r.id} data-testid="approval-row">
                    <td><SafeText value={r.tenant} max={120} /></td>
                    <td>{PARAMETER_NAMES[r.key] ?? r.key}</td>
                    <td>{T.change(r.key, r.old_value, r.new_value)}</td>
                    <td><SafeText value={r.reason} max={300} /></td>
                    <td>{T.asked(r.requested_by, T.clock(r.requested_at), r.days_waiting)}</td>
                    <td><Decision key={`${r.id}-${r.state}`} r={r} canDecide={!ready.read_only} note={rows[r.id]} onDecide={onDecide} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </>
      ) : null}
    </section>
  );
}

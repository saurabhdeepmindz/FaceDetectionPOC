/**
 * @file     components/PolicyChangesSection/PolicyChangesSection.tsx
 * @module   Audit log
 * @description
 *   The policy-change section of the Audit Log Viewer.
 *   In plain words: a table of who changed which value, from what to what, and when, for the last twelve months; read only; text from the server is shown as text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-004
 * @subtask  ST-TEN06-004-FE-04
 * @contract C-TEN06-03
 */
import { useEffect } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { POLICY_CHANGES_TEXT as T } from '../../constants/auditLog.constants';
import { usePolicyChanges } from '../../hooks/usePolicyChanges';
import type { PolicyChangesService } from '../../services/policyChanges.service';

export interface PolicyChangesSectionProps {
  onSessionEnded: () => void;
  service?: Pick<PolicyChangesService, 'list'>;
}

/**
 * @class PolicyChangesSection
 * @story US-TEN06-004
 * @subtask ST-TEN06-004-FE-04
 * @owasp A01 A03
 * In plain words: shows the changes; it has no button that changes anything.
 */
export function PolicyChangesSection({ onSessionEnded, service }: PolicyChangesSectionProps) {
  const { state, retry } = usePolicyChanges(service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return (
    <section className="card" data-testid="policy-changes">
      <div className="card-body">
        <h2>{T.title}</h2>
        <p className="help">{T.intro}</p>
        {state.kind === 'loading' ? <p data-testid="policy-changes-loading">{T.loading}</p> : null}
        {state.kind === 'forbidden' ? <Alert kind="warning" testId="policy-changes-forbidden">{T.forbidden}</Alert> : null}
        {state.kind === 'failed' ? (
          <Alert kind="danger" testId="policy-changes-failed">
            {T.failed} <Button onClick={() => void retry()}>{T.retry}</Button>
          </Alert>
        ) : null}
        {state.kind === 'ready' && state.list.items.length === 0 ? <p className="help" data-testid="policy-changes-empty">{T.empty(state.list.months)}</p> : null}
        {state.kind === 'ready' && state.list.items.length > 0 ? (
          <table className="table" data-testid="policy-changes-table">
            <thead>
              <tr>{T.columns.map((c) => <th key={c} scope="col">{c}</th>)}</tr>
            </thead>
            <tbody>
              {state.list.items.map((c, i) => (
                <tr key={`${c.at}-${c.field}-${i}`} data-testid="policy-change-row">
                  <td>{T.clock(c.at)}</td>
                  <td>{c.by ?? T.unknownPerson}</td>
                  <td>{T.fields[c.field] ?? c.field}</td>
                  <td>{c.old ?? T.none}</td>
                  <td>{c.new ?? T.none}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : null}
      </div>
    </section>
  );
}

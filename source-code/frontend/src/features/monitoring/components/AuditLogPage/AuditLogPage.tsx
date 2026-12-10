/**
 * @file     src/features/monitoring/components/AuditLogPage/AuditLogPage.tsx
 * @module   Audit log
 * @description
 *   The Audit Log Viewer page.
 *   In plain words: the filters, the checks newest first, one check opened with its steps, and the export; nothing here changes anything.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-04
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { AUDIT_TEXT as T } from '../../constants/auditLog.constants';
import type { DetailState, LogExportNote, LogState } from '../../hooks/useAuditLog';
import type { LogFilter, LogRow } from '../../types/auditLog.types';

export interface AuditLogPageProps {
  state: LogState;
  rows: LogRow[];
  hasMore: boolean;
  more: 'idle' | 'loading' | 'failed';
  detail: DetailState;
  note: LogExportNote | null;
  draft: LogFilter;
  isViewer: boolean;
  onDraft: (next: LogFilter) => void;
  onApply: () => void;
  onClear: () => void;
  onRetry: () => void;
  onMore: () => void;
  onOpen: (id: string) => void;
  onClose: () => void;
  onExport: () => void;
}

function Detail({ detail, onClose }: { detail: DetailState; onClose: () => void }) {
  if (detail.kind === 'closed') return null;
  return (
    <div className="card" data-testid="log-detail" role="region" aria-label={T.detailTitle}>
      <div className="card-body">
        <h2>{T.detailTitle}</h2>
        {detail.kind === 'loading' ? <p>{T.detailLoading}</p> : null}
        {detail.kind === 'not_found' ? <Alert kind="warning" testId="log-detail-missing">{T.detailNotFound}</Alert> : null}
        {detail.kind === 'failed' ? <Alert kind="danger" testId="log-detail-failed">{T.detailFailed}</Alert> : null}
        {detail.kind === 'ready' ? (
          <>
            <p>
              <strong data-testid="log-detail-id">{detail.detail.check_id}</strong> {T.clock(detail.detail.time)} · {detail.detail.call} · {detail.detail.outcome}
              {detail.detail.reason_code ? ` (${detail.detail.reason_code})` : ''}
            </p>
            <p>
              {T.strictness}: <span data-testid="log-detail-strictness">{detail.detail.strictness ?? T.none}</span> · {T.passMark}: <span data-testid="log-detail-passmark">{detail.detail.liveness_pass_mark === null ? T.none : detail.detail.liveness_pass_mark}</span>
            </p>
            <h3>{T.steps}</h3>
            {Object.keys(detail.detail.steps).length === 0 ? (
              <p className="help">{T.noSteps}</p>
            ) : (
              <table className="table" data-testid="log-detail-steps">
                <tbody>
                  {Object.entries(detail.detail.steps).map(([name, ms]) => (
                    <tr key={name}>
                      <th scope="row">{name}</th>
                      <td>{T.figure(ms)}</td>
                    </tr>
                  ))}
                  <tr>
                    <th scope="row">total</th>
                    <td>{T.figure(detail.detail.total_ms)}</td>
                  </tr>
                </tbody>
              </table>
            )}
          </>
        ) : null}
        <Button variant="outline" small onClick={onClose}>
          {T.detailClose}
        </Button>
      </div>
    </div>
  );
}

/**
 * @class AuditLogPage
 * @story US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask ST-TEN07-002-FE-04
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 * @owasp A01 A03
 * In plain words: a Viewer reads and exports; values from the server are shown as text, never as markup.
 */
export function AuditLogPage(p: AuditLogPageProps) {
  const set = (name: keyof LogFilter) => (value: string) => p.onDraft({ ...p.draft, [name]: value });
  const exporting = p.note?.kind === 'busy';
  const ready = p.state.kind === 'ready' ? p.state.page : null;
  return (
    <section data-testid="log-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {p.isViewer ? <Alert kind="info" testId="log-viewer">{T.viewer}</Alert> : null}
      <form
        data-testid="log-filters"
        onSubmit={(e) => {
          e.preventDefault();
          p.onApply();
        }}
      >
        <label htmlFor="log-from">{T.from}</label> <input id="log-from" type="date" value={p.draft.from} onChange={(e) => set('from')(e.target.value)} />{' '}
        <label htmlFor="log-to">{T.to}</label> <input id="log-to" type="date" value={p.draft.to} onChange={(e) => set('to')(e.target.value)} />{' '}
        <label htmlFor="log-outcome">{T.outcome}</label>{' '}
        <select id="log-outcome" value={p.draft.outcome} onChange={(e) => set('outcome')(e.target.value)}>
          <option value="">{T.any}</option>
          {T.outcomes.map(([v, label]) => (
            <option key={v} value={v}>{label}</option>
          ))}
        </select>{' '}
        <label htmlFor="log-call">{T.call}</label>{' '}
        <select id="log-call" value={p.draft.call} onChange={(e) => set('call')(e.target.value)}>
          <option value="">{T.any}</option>
          {T.calls.map(([v, label]) => (
            <option key={v} value={v}>{label}</option>
          ))}
        </select>{' '}
        <label htmlFor="log-group">{T.group}</label> <input id="log-group" type="text" maxLength={100} value={p.draft.group} onChange={(e) => set('group')(e.target.value)} />{' '}
        <label htmlFor="log-key">{T.key}</label> <input id="log-key" type="text" maxLength={100} value={p.draft.key} onChange={(e) => set('key')(e.target.value)} />{' '}
        <label htmlFor="log-check">{T.check}</label> <input id="log-check" type="text" maxLength={100} value={p.draft.check} onChange={(e) => set('check')(e.target.value)} />{' '}
        <Button type="submit" variant="primary" small>{T.apply}</Button>{' '}
        <Button variant="outline" small onClick={p.onClear}>{T.clear}</Button>{' '}
        <Button variant="outline" small busy={exporting} disabled={exporting || p.state.kind !== 'ready'} onClick={p.onExport}>
          {exporting ? T.exporting : T.export}
        </Button>
      </form>
      {p.note?.kind === 'ok' ? <div className="help" role="status" data-testid="log-note">{T.exported}</div> : null}
      {p.note?.kind === 'error' ? <div className="alert danger" role="alert" data-testid="log-note">{T.exportErrors[p.note.error] ?? T.exportErrors.failed}</div> : null}
      {p.state.kind === 'loading' ? <p data-testid="log-loading">{T.loading}</p> : null}
      {p.state.kind === 'forbidden' ? <Alert kind="danger" testId="log-forbidden">{T.forbidden}</Alert> : null}
      {p.state.kind === 'invalid' ? <Alert kind="warning" testId="log-invalid">{T.invalid}</Alert> : null}
      {p.state.kind === 'failed' ? (
        <Alert kind="danger" testId="log-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={p.onRetry}>{T.retry}</Button>
        </Alert>
      ) : null}
      {ready ? (
        <>
          <p className="help" data-testid="log-window">{T.window(ready.from, ready.to, ready.retention_days)}</p>
          {ready.empty ? (
            <div className="card" data-testid="log-empty">
              <div className="card-body">
                <h2>{T.empty}</h2>
                <p className="help">{T.emptyHelp}</p>
              </div>
            </div>
          ) : (
            <table className="table" data-testid="log-table">
              <thead>
                <tr>
                  {Object.values(T.columns).map((c) => (
                    <th key={c} scope="col">{c}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {p.rows.map((r) => (
                  <tr key={`${r.check_id}-${r.time}`} data-testid="log-row">
                    <td>{T.clock(r.time)}</td>
                    <td>
                      <Button variant="text" small aria-label={T.open(r.check_id)} onClick={() => p.onOpen(r.check_id)}>{r.check_id}</Button>
                    </td>
                    <td>{r.call}</td>
                    <td>{r.outcome}</td>
                    <td>{r.reason_code ?? T.none}</td>
                    <td>{r.group}</td>
                    <td>{r.key_prefix}{r.device ? <span data-testid="log-device"> ({r.device})</span> : null}</td>
                    <td>{T.figure(r.total_ms)}</td>
                    <td>{r.photos}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
          {p.more === 'failed' ? <Alert kind="danger" testId="log-more-failed">{T.moreFailed}</Alert> : null}
          {p.hasMore ? (
            <Button variant="outline" small busy={p.more === 'loading'} disabled={p.more === 'loading'} onClick={p.onMore}>
              {p.more === 'loading' ? T.loadingMore : T.more}
            </Button>
          ) : !ready.empty ? (
            <p className="help" data-testid="log-end">{T.noMore}</p>
          ) : null}
          <Detail detail={p.detail} onClose={p.onClose} />
        </>
      ) : null}
    </section>
  );
}

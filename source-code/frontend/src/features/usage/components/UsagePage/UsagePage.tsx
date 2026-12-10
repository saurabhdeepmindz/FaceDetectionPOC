/**
 * @file     src/features/usage/components/UsagePage/UsagePage.tsx
 * @module   Tenant usage
 * @description
 *   The Tenant Usage page.
 *   In plain words: the allowance meter, the month totals, the days newest first and the export; every figure is the server's.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-04
 * @contract C-TEN08-01, C-TEN08-02
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { USAGE_TEXT as T } from '../../constants/usage.constants';
import type { ExportNote, UsageState } from '../../hooks/useUsage';
import { monthChoices } from '../../types/usage.types';
import type { UsageReport } from '../../types/usage.types';

export interface UsagePageProps {
  state: UsageState;
  isViewer: boolean;
  selected: string | null;
  current: string | null;
  note: ExportNote | null;
  onChoose: (month: string) => void;
  onExport: () => void;
  onRetry: () => void;
}

function Meter({ report }: { report: UsageReport }) {
  return (
    <div className="card" data-testid="usage-meter">
      <div className="card-body">
        <h2>{T.meterTitle}</h2>
        {report.allowance === 0 ? (
          <p className="help" data-testid="usage-no-allowance">{T.noAllowance}</p>
        ) : (
          <>
            <p>
              <span>{T.checksUsed}: </span>
              <strong data-testid="usage-used">{T.used(report.checks_used, report.allowance, report.share_percent)}</strong>
            </p>
            <progress value={Math.min(report.checks_used, report.allowance)} max={Math.max(1, report.allowance)} aria-label={T.meterTitle} />
          </>
        )}
        <p className="help" data-testid="usage-photos">{T.photos(report.photos)}</p>
        {report.limit_reached ? <Alert kind="danger" testId="usage-reached">{T.reached}</Alert> : null}
        {report.warning_80 && !report.limit_reached ? <Alert kind="warning" testId="usage-warning">{T.warning}</Alert> : null}
      </div>
    </div>
  );
}

function Days({ report }: { report: UsageReport }) {
  return (
    <div className="card" data-testid="usage-days">
      <div className="card-body">
        <h2>{T.daysTitle}</h2>
        <table className="table">
          <thead>
            <tr>
              <th scope="col">{T.day}</th>
              <th scope="col">{T.checksColumn}</th>
              <th scope="col">{T.photosColumn}</th>
            </tr>
          </thead>
          <tbody>
            {report.days.map((d) => (
              <tr key={d.day} data-testid="usage-day">
                <td>{d.day}</td>
                <td>{T.figure(d.checks)}</td>
                <td>{T.figure(d.photos)}</td>
              </tr>
            ))}
          </tbody>
          <tfoot>
            <tr data-testid="usage-total">
              <th scope="row">{T.total}</th>
              <td>{T.figure(report.checks_used)}</td>
              <td>{T.figure(report.photos)}</td>
            </tr>
          </tfoot>
        </table>
        <p className="help">{T.oldest}</p>
      </div>
    </div>
  );
}

/**
 * @class UsagePage
 * @story US-TEN08-001, US-TEN08-002
 * @subtask ST-TEN08-001-FE-04
 * @contract C-TEN08-01, C-TEN08-02
 * @owasp A01
 * In plain words: a Viewer reads and exports; nothing on this page changes anything; errors are shown as text.
 */
export function UsagePage({ state, isViewer, selected, current, note, onChoose, onExport, onRetry }: UsagePageProps) {
  const busy = note?.kind === 'busy';
  return (
    <section data-testid="usage-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {isViewer ? <Alert kind="info" testId="usage-viewer">{T.viewer}</Alert> : null}
      {state.kind === 'loading' ? <p data-testid="usage-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="usage-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="usage-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' ? (
        <>
          <div>
            <label htmlFor="usage-month">{T.monthLabel}</label>{' '}
            <select id="usage-month" value={selected ?? state.report.month} onChange={(e) => onChoose(e.target.value)}>
              {monthChoices(current ?? state.report.month, state.report.oldest_month).map((m) => (
                <option key={m} value={m}>
                  {T.monthName(m)}
                </option>
              ))}
            </select>{' '}
            <Button variant="outline" small busy={busy} disabled={busy} onClick={onExport}>
              {busy ? T.exporting : T.export}
            </Button>
          </div>
          {note?.kind === 'ok' ? <div className="help" role="status" data-testid="usage-note">{T.exported}</div> : null}
          {note?.kind === 'error' ? <div className="alert danger" role="alert" data-testid="usage-note">{T.exportErrors[note.error] ?? T.exportErrors.failed}</div> : null}
          <Meter report={state.report} />
          {state.report.empty ? (
            <div className="card" data-testid="usage-empty">
              <div className="card-body">
                <h2>{T.empty}</h2>
                <p className="help">{T.emptyHelp}</p>
              </div>
            </div>
          ) : (
            <Days report={state.report} />
          )}
        </>
      ) : null}
    </section>
  );
}

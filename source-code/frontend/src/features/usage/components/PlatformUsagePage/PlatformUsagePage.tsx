/**
 * @file     src/features/usage/components/PlatformUsagePage/PlatformUsagePage.tsx
 * @module   Platform usage
 * @description
 *   The Platform Usage Report page.
 *   In plain words: the period and tenant lists, one row for each tenant with a total, the how-counted box, the empty state and Export CSV; every figure is the server's and tenant names are shown as plain text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-009, US-PLT03-010, US-PLT03-011
 * @subtask  ST-PLT03-009-FE-03
 * @contract C-PLT03-01, C-PLT03-02
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { PLATFORM_USAGE_TEXT as T, USAGE_TEXT } from '../../constants/usage.constants';
import type { PlatformUsageState } from '../../hooks/usePlatformUsage';
import type { ExportNote } from '../../hooks/useUsage';
import type { PlatformFilter } from '../../services/usage.service';
import { monthChoices } from '../../types/usage.types';
import type { PlatformUsageReport } from '../../types/usage.types';

export interface PlatformUsagePageProps {
  state: PlatformUsageState;
  filter: PlatformFilter;
  note: ExportNote | null;
  onChange: (filter: PlatformFilter) => void;
  onExport: () => void;
  onRetry: () => void;
}

const FIGURES = ['checks', 'matched', 'not_matched', 'refused', 'spoof', 'photos'] as const;

function Filter({ report, filter, onChange, onExport, busy }: { report: PlatformUsageReport; filter: PlatformFilter; onChange: (f: PlatformFilter) => void; onExport: () => void; busy: boolean }) {
  const months = monthChoices(report.current_month, report.oldest_month);
  const tenant = filter.tenant ?? '';
  return (
    <div data-testid="usage-filter">
      <label htmlFor="usage-from">{T.from}</label>{' '}
      <select id="usage-from" value={report.from} onChange={(e) => onChange({ from: e.target.value, to: report.to, tenant: filter.tenant })}>
        {months.map((m) => (
          <option key={m} value={m}>
            {USAGE_TEXT.monthName(m)}
          </option>
        ))}
      </select>{' '}
      <label htmlFor="usage-to">{T.to}</label>{' '}
      <select id="usage-to" value={report.to} onChange={(e) => onChange({ from: report.from, to: e.target.value, tenant: filter.tenant })}>
        {months.map((m) => (
          <option key={m} value={m}>
            {USAGE_TEXT.monthName(m)}
          </option>
        ))}
      </select>{' '}
      <label htmlFor="usage-tenant">{T.tenant}</label>{' '}
      <select id="usage-tenant" value={tenant} onChange={(e) => onChange({ from: report.from, to: report.to, tenant: e.target.value || undefined })}>
        <option value="">{T.allTenants}</option>
        {report.tenant_options.map((o) => (
          <option key={o.id} value={o.id}>
            {`${o.name} (${o.code})`}
          </option>
        ))}
      </select>{' '}
      <Button variant="outline" small busy={busy} disabled={busy} onClick={onExport}>
        {busy ? T.exporting : T.export}
      </Button>
    </div>
  );
}

function Table({ report }: { report: PlatformUsageReport }) {
  return (
    <div className="card" data-testid="usage-table">
      <div className="card-body">
        <table className="table">
          <thead>
            <tr>
              <th scope="col">{T.columns.tenant}</th>
              {FIGURES.map((k) => (
                <th key={k} scope="col">
                  {T.columns[k]}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {report.rows.map((r) => (
              <tr key={r.tenant_id} data-testid="usage-row">
                <th scope="row">{`${r.name} (${r.code})${T.status(r.status)}`}</th>
                {FIGURES.map((k) => (
                  <td key={k}>{USAGE_TEXT.figure(r[k])}</td>
                ))}
              </tr>
            ))}
          </tbody>
          <tfoot>
            <tr data-testid="usage-total">
              <th scope="row">{T.total}</th>
              {FIGURES.map((k) => (
                <td key={k}>{USAGE_TEXT.figure(report.total[k])}</td>
              ))}
            </tr>
          </tfoot>
        </table>
      </div>
    </div>
  );
}

/**
 * @class PlatformUsagePage
 * @story US-PLT03-009, US-PLT03-010, US-PLT03-011
 * @subtask ST-PLT03-009-FE-03
 * @contract C-PLT03-01, C-PLT03-02
 * @owasp A01 A03
 * In plain words: support and the super administrator read and export the same page; nothing here changes anything.
 */
export function PlatformUsagePage({ state, filter, note, onChange, onExport, onRetry }: PlatformUsagePageProps) {
  const busy = note?.kind === 'busy';
  return (
    <section data-testid="platform-usage-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {state.kind === 'loading' ? <p data-testid="usage-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="usage-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'invalid' ? <Alert kind="danger" testId="usage-invalid">{T.invalid}</Alert> : null}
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
          <Filter report={state.report} filter={filter} onChange={onChange} onExport={onExport} busy={busy} />
          {note?.kind === 'ok' ? <div className="help" role="status" data-testid="usage-note">{T.exported}</div> : null}
          {note?.kind === 'error' ? <div className="alert danger" role="alert" data-testid="usage-note">{T.exportErrors[note.error] ?? T.exportErrors.failed}</div> : null}
          {!state.report.sums_agree ? <Alert kind="warning" testId="usage-not-agree">{T.notAgree}</Alert> : null}
          {state.report.empty ? (
            <div className="card" data-testid="usage-empty">
              <div className="card-body">
                <h2>{T.empty}</h2>
                <p className="help">{T.emptyHelp}</p>
              </div>
            </div>
          ) : (
            <Table report={state.report} />
          )}
          <div className="card" data-testid="usage-how">
            <div className="card-body">
              <h2>{T.howTitle}</h2>
              <p>{T.how}</p>
            </div>
          </div>
        </>
      ) : null}
    </section>
  );
}

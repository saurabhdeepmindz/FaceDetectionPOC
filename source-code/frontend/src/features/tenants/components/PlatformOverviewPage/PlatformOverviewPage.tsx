/**
 * @file     src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.tsx
 * @module   Platform overview
 * @description
 *   The Platform Overview page.
 *   In plain words: four tiles, the busiest tenants, those close to their allowance, the usage report button and, with no tenants, a card to create the first; support sees a read-only note.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-006, US-PLT03-007, US-PLT03-008
 * @subtask  ST-PLT03-006-FE-6
 * @contract C-PLT03-03
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { OVERVIEW_TEXT as T, TENANT_LIST_PATH } from '../../constants/tenant.constants';
import type { OverviewState } from '../../hooks/usePlatformOverview';
import type { PlatformOverview } from '../../types/overview.types';

export interface PlatformOverviewPageProps {
  state: OverviewState;
  canCreate: boolean;
  onGo: (path: string) => void;
  onRetry: () => void;
}

export const CREATE_TENANT_PATH = '/tenants/createtenant';
export const USAGE_REPORT_PATH = '/platform/usage';
const n = (v: number): string => v.toLocaleString('en-US');

function Tiles({ o, onGo }: { o: PlatformOverview; onGo: (p: string) => void }) {
  const tile = (id: string, label: string, value: number, path: string) => (
    <button key={id} type="button" className="card" data-testid={`tile-${id}`} onClick={() => onGo(path)}>
      <span className="card-body">
        <span className="help">{label}</span>
        <strong style={{ display: 'block' }}>{n(value)}</strong>
      </span>
    </button>
  );
  return (
    <div data-testid="overview-tiles">
      {tile('active', T.tiles.active, o.counts.active, TENANT_LIST_PATH)}
      {tile('suspended', T.tiles.suspended, o.counts.suspended, TENANT_LIST_PATH)}
      {tile('offboarded', T.tiles.offboarded, o.counts.offboarded, TENANT_LIST_PATH)}
      {tile('checks', T.tiles.checks, o.checks_this_month, USAGE_REPORT_PATH)}
    </div>
  );
}

/**
 * @class PlatformOverviewPage
 * @story US-PLT03-006, US-PLT03-007, US-PLT03-008
 * @subtask ST-PLT03-006-FE-06
 * @contract C-PLT03-03
 * @owasp A01 A03
 * In plain words: the page decides nothing; it draws what the server sent; tenant names are plain text.
 */
export function PlatformOverviewPage({ state, canCreate, onGo, onRetry }: PlatformOverviewPageProps) {
  return (
    <section data-testid="platform-overview-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {!canCreate ? <Alert kind="info" testId="overview-view-only">{T.viewOnly}</Alert> : null}
      {state.kind === 'loading' ? <p data-testid="overview-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="overview-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="overview-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' ? (
        <>
          <Tiles o={state.overview} onGo={onGo} />
          {state.overview.empty ? (
            <div className="card" data-testid="no-tenants">
              <div className="card-body">
                <h2>{T.noTenantsTitle}</h2>
                <p className="help">{T.noTenantsHelp}</p>
                {canCreate ? <Button onClick={() => onGo(CREATE_TENANT_PATH)}>{T.createTenant}</Button> : null}
              </div>
            </div>
          ) : (
            <>
              <div className="card" data-testid="busiest-card">
                <div className="card-body">
                  <h2>{T.busiestTitle}</h2>
                  {state.overview.busiest.length === 0 ? (
                    <p className="help" data-testid="busiest-none">{T.noChecks}</p>
                  ) : (
                    <table className="table">
                      <tbody>
                        {state.overview.busiest.map((b) => (
                          <tr key={b.tenant_id} data-testid="busiest-row">
                            <th scope="row">{`${b.name} (${b.code})`}</th>
                            <td>{n(b.checks)}</td>
                            <td>
                              <progress value={b.share_percent} max={100} aria-label={T.share(b.share_percent)} /> {T.share(b.share_percent)}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  )}
                  <p className="help">{T.busiestNote}</p>
                  <Button variant="outline" small onClick={() => onGo(USAGE_REPORT_PATH)}>
                    {T.usageReport}
                  </Button>
                </div>
              </div>
              <div className="card" data-testid="near-card">
                <div className="card-body">
                  <h2>{T.nearTitle}</h2>
                  {state.overview.near_allowance.length === 0 ? (
                    <p className="help" data-testid="near-none">{T.nearNone}</p>
                  ) : (
                    <table className="table">
                      <tbody>
                        {state.overview.near_allowance.map((t) => (
                          <tr key={t.tenant_id} data-testid="near-row">
                            <th scope="row">{`${t.name} (${t.code})`}</th>
                            <td>
                              {T.used(t.used, t.allowance, t.percent)} <progress value={Math.min(t.used, t.allowance)} max={Math.max(1, t.allowance)} aria-label={`${t.name} allowance`} />
                            </td>
                            <td>
                              <Button variant="outline" small onClick={() => onGo(`${TENANT_LIST_PATH}/${t.tenant_id}`)}>
                                {T.limits}
                              </Button>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  )}
                </div>
              </div>
            </>
          )}
        </>
      ) : null}
    </section>
  );
}

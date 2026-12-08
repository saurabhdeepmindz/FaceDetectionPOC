/**
 * @file     src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.tsx
 * @module   Approvals
 * @description
 *   The open reset requests the signed-in person may approve.
 *   In plain words: `ResetRequestsPage` shows the table (person, role, what to reset, when asked, when it runs out, Approve) or the empty card; each row shows its own outcome; names and addresses are text only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-06
 * @contract C-LGN01-11
 * @owasp   A03 A01 AC-SEC-LGN-01-10
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { SafeText } from '../../../../components/ui/SafeText';
import { APPROVAL_TEXT, KIND_LABEL, ROLE_LABEL } from '../../constants/approvals.constants';
import type { ListState, RowState, UnlockState } from '../../hooks/useOpenRequests';
import type { OpenRequest } from '../../types/resetRequests.types';

export interface ResetRequestsPageProps {
  list: ListState;
  rows: Record<string, RowState>;
  unlocks?: Record<string, UnlockState>;
  onApprove: (id: string) => void;
  onUnlock?: (id: string) => void;
  onRetry: () => void;
}

const T = APPROVAL_TEXT;
const when = (iso: string) => new Date(iso).toISOString().slice(0, 16).replace('T', ' ') + ' UTC';

function Note({ row }: { row: RowState | undefined }) {
  if (!row || row.kind === 'approving') return null;
  const ok = row.kind === 'approved';
  return (
    <div className={ok ? 'help' : 'alert danger'} role={ok ? 'status' : 'alert'} data-testid={`row-${row.kind}`}>
      {T.rows[row.kind]}
    </div>
  );
}

function UnlockNote({ state }: { state: UnlockState | undefined }) {
  if (!state || state.kind === 'unlocking') return null;
  const ok = state.kind === 'unlocked';
  return (
    <div className={ok ? 'help' : 'alert danger'} role={ok ? 'status' : 'alert'} data-testid={`unlock-${state.kind}`}>
      {T.unlocks[state.kind]}
    </div>
  );
}

function Row({ item, row, unlock, onApprove, onUnlock }: { item: OpenRequest; row: RowState | undefined; unlock: UnlockState | undefined; onApprove: (id: string) => void; onUnlock?: (id: string) => void }) {
  const done = row?.kind === 'approved';
  const locked = item.locked && unlock?.kind !== 'unlocked';
  return (
    <tr data-testid="request-row">
      <td>
        <SafeText value={item.username} max={254} />
        {locked ? (
          <>
            {' '}
            <span className="badge b-warning" title={T.lockedNote}>
              {T.locked}
            </span>
          </>
        ) : null}
        <Note row={row} />
        <UnlockNote state={unlock} />
      </td>
      <td>{ROLE_LABEL[item.role] ?? ''}</td>
      <td>{KIND_LABEL[item.kind]}</td>
      <td>{when(item.requestedAt)}</td>
      <td>{when(item.expiresAt)}</td>
      <td>
        {locked && onUnlock ? (
          <>
            <Button small variant="outline" busy={unlock?.kind === 'unlocking'} onClick={() => onUnlock(item.id)}>
              {unlock?.kind === 'unlocking' ? T.unlocking : T.unlock}
            </Button>{' '}
          </>
        ) : null}
        <Button small busy={row?.kind === 'approving'} disabled={done} onClick={() => onApprove(item.id)}>
          {row?.kind === 'approving' ? T.approving : T.approve}
        </Button>
      </td>
    </tr>
  );
}

/**
 * @class ResetRequestsPage
 * @story US-LGN01-011
 * @subtask ST-LGN01-011-FE-06
 * @contract C-LGN01-11
 * @owasp A03 A01 AC-SEC-LGN-01-10
 * In plain words: `render` shows what the server listed (it lists only the requests this person may approve; the Approve button is a convenience, the server decides again).
 * Nothing but the listed fields is shown, and no address is ever typed here.
 */
export function ResetRequestsPage({ list, rows, unlocks = {}, onApprove, onUnlock, onRetry }: ResetRequestsPageProps) {
  return (
    <section data-testid="reset-requests">
      <div className="page-head">
        <h1>{T.title}</h1>
        <p className="sub">{T.intro}</p>
      </div>
      {list.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
      {list.kind === 'failed' ? (
        <Alert kind="danger" testId="load-failed">
          {T.loadFailed} <Button variant="text" small onClick={onRetry}>{T.retry}</Button>
        </Alert>
      ) : null}
      {list.kind === 'ready' && list.items.length === 0 ? (
        <div className="card" data-testid="empty">
          <div className="card-body">
            <h2>{T.empty.title}</h2>
            <p className="sub">{T.empty.body}</p>
          </div>
        </div>
      ) : null}
      {list.kind === 'ready' && list.items.length > 0 ? (
        <div className="table-wrap">
          <table className="tbl">
            <thead>
              <tr>
                {Object.values(T.columns).map((name) => (
                  <th key={name} scope="col">
                    {name}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {list.items.map((item) => (
                <Row key={item.id} item={item} row={rows[item.id]} unlock={unlocks[item.id]} onApprove={onApprove} onUnlock={onUnlock} />
              ))}
            </tbody>
          </table>
        </div>
      ) : null}
    </section>
  );
}

/**
 * @file     src/features/tenants/components/TenantListPage/TenantListPage.tsx
 * @module   Tenant administration
 * @description
 *   The tenant list.
 *   In plain words: `TenantListPage` shows the search, the status filter and the table (Tenant, Code, Delivery, Status), or the empty card with Clear filter; a super administrator also gets Create tenant, support gets a view-only note.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-16
 * @contract C-PLT01-01
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { Select } from '../../../../components/ui/Select';
import { TENANT_LIST_TEXT as T } from '../../constants/tenant.constants';
import { PAGE_SIZE } from '../../hooks/useTenantList';
import type { TenantListState } from '../../hooks/useTenantList';
import { TENANT_STATUSES } from '../../types/tenant.types';
import type { TenantStatus } from '../../types/tenant.types';

export interface TenantListPageProps {
  state: TenantListState;
  search: string;
  status: TenantStatus | '';
  offset: number;
  canCreate: boolean;
  onSearch: (v: string) => void;
  onStatus: (v: TenantStatus | '') => void;
  onPage: (offset: number) => void;
  onClear: () => void;
  onRetry: () => void;
  onCreate: () => void;
  onOpen?: (id: string) => void;
}

const code = (n: number | null): string => (n === null ? '' : `TEN-${String(n).padStart(3, '0')}`);
const BADGE: Record<string, string> = { active: 'b-success', suspended: 'b-warning', offboarded: 'b-neutral' };

/**
 * @class TenantListPage
 * @story US-PLT01-007
 * @subtask ST-PLT01-007-FE-16
 * @contract C-PLT01-01
 * In plain words: `render` shows what the server listed; names are text only; the Create tenant button is a convenience for a super administrator (the server decides again).
 */
export function TenantListPage({ state, search, status, offset, canCreate, onSearch, onStatus, onPage, onClear, onRetry, onCreate, onOpen }: TenantListPageProps) {
  const filtered = search.trim() !== '' || status !== '';
  return (
    <section data-testid="tenant-list">
      <div className="page-head">
        <h1>{T.title}</h1>
        <p className="sub">{T.intro}</p>
        {canCreate ? (
          <Button onClick={onCreate} data-testid="create-tenant">
            {T.create}
          </Button>
        ) : null}
      </div>
      {!canCreate ? (
        <Alert kind="info" testId="view-only">
          {T.supportNote}
        </Alert>
      ) : null}
      <div className="toolbar">
        <Input label={T.searchLabel} placeholder={T.searchPlaceholder} maxLength={100} value={search} onChange={(e) => onSearch(e.target.value)} />
        <Select label={T.statusLabel} value={status} options={T.statuses} onChange={(v) => onStatus((TENANT_STATUSES as readonly string[]).includes(v) ? (v as TenantStatus) : '')} />
      </div>
      {state.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? (
        <Alert kind="danger" testId="forbidden">
          {T.forbidden}
        </Alert>
      ) : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="load-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' && state.items.length === 0 ? (
        <div className="card" data-testid="empty">
          <div className="card-body">
            <h2>{T.empty.title}</h2>
            <p className="sub">{T.empty.body}</p>
            {filtered ? (
              <Button variant="outline" onClick={onClear}>
                {T.empty.clear}
              </Button>
            ) : null}
          </div>
        </div>
      ) : null}
      {state.kind === 'ready' && state.items.length > 0 ? (
        <>
          <p className="help" data-testid="total">
            {T.total(state.total)}
          </p>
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
                {state.items.map((item) => (
                  <tr key={item.id} data-testid="tenant-row">
                    <td>
                      {onOpen ? (
                        <Button variant="text" small onClick={() => onOpen(item.id)}>
                          <SafeText value={item.name} max={200} />
                        </Button>
                      ) : (
                        <SafeText value={item.name} max={200} />
                      )}
                    </td>
                    <td>{code(item.display_no)}</td>
                    <td>{T.delivery[item.delivery_type] ?? ''}</td>
                    <td>
                      <span className={`badge ${BADGE[item.status] ?? 'b-neutral'}`}>{T.statusName[item.status] ?? ''}</span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <div className="pager">
            <Button variant="outline" small disabled={offset === 0} onClick={() => onPage(Math.max(0, offset - PAGE_SIZE))}>
              {T.prev}
            </Button>{' '}
            <Button variant="outline" small disabled={offset + PAGE_SIZE >= state.total} onClick={() => onPage(offset + PAGE_SIZE)}>
              {T.next}
            </Button>
          </div>
        </>
      ) : null}
    </section>
  );
}

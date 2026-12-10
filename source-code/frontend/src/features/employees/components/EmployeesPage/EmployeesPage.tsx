/**
 * @file     src/features/employees/components/EmployeesPage/EmployeesPage.tsx
 * @module   Employees
 * @description
 *   The Employee List page: search and filters, the table, paging, edit and the state change.
 *   In plain words: names are text only; a viewer sees the table with no Action column; the list never shows a face template, image or vector, only whether face data exists.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-04
 * @contract C-TEN02-01
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { EMPLOYEES_TEXT as T, SORT_OPTIONS, STATE_OPTIONS } from '../../constants/employees.constants';
import type { ListState, RowOutcome } from '../../hooks/useEmployees';
import type { ListParams } from '../../services/employees.service';
import type { EmployeeRow, GroupChoice } from '../../types/employees.types';

export interface EmployeesPageProps {
  canChange: boolean;
  params: ListParams;
  state: ListState;
  groups: GroupChoice[];
  rows: Record<string, RowOutcome>;
  onSearch: (params: ListParams) => void;
  onMore: () => void;
  onEdit: (row: EmployeeRow, name: string, groupId: string, details: string) => void;
  onSetActive: (id: string, state: 'active' | 'deactivated') => void;
  onErase: (id: string) => void;
  onRetry: () => void;
}

function Filters({ params, groups, busy, onSearch }: { params: ListParams; groups: GroupChoice[]; busy: boolean; onSearch: (p: ListParams) => void }) {
  const [q, setQ] = useState(params.q);
  const [state, setState] = useState(params.state);
  const [group, setGroup] = useState(params.group);
  const [sort, setSort] = useState(`${params.sort}:${params.order}`);
  return (
    <form
      className="card"
      data-testid="employee-filters"
      onSubmit={(e) => {
        e.preventDefault();
        const [by, order] = sort.split(':');
        onSearch({ q, state, group, sort: by, order });
      }}
    >
      <div className="card-body">
        <Input label={T.filters.search} help={T.filters.searchHelp} autoComplete="off" maxLength={100} value={q} onChange={(e) => setQ(e.target.value)} />
        <div className="field">
          <label htmlFor="emp-state">{T.filters.state}</label>
          <select id="emp-state" className="select" value={state} onChange={(e) => setState(e.target.value)}>
            {STATE_OPTIONS.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        </div>
        <div className="field">
          <label htmlFor="emp-group">{T.filters.group}</label>
          <select id="emp-group" className="select" value={group} onChange={(e) => setGroup(e.target.value)}>
            <option value="">{T.filters.allGroups}</option>
            {groups.map((g) => (
              <option key={g.site_id} value={g.site_id}>
                {g.name}
              </option>
            ))}
          </select>
        </div>
        <div className="field">
          <label htmlFor="emp-sort">{T.filters.sort}</label>
          <select id="emp-sort" className="select" value={sort} onChange={(e) => setSort(e.target.value)}>
            {SORT_OPTIONS.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        </div>
        <Button type="submit" small busy={busy}>
          {busy ? T.filters.applying : T.filters.apply}
        </Button>
      </div>
    </form>
  );
}

function EditForm({ row, groups, onSave, onCancel }: { row: EmployeeRow; groups: GroupChoice[]; onSave: (name: string, groupId: string, details: string) => void; onCancel: () => void }) {
  const [name, setName] = useState(row.name);
  const [group, setGroup] = useState(row.group_id);
  const [details, setDetails] = useState(row.custom_details);
  const choices = groups.filter((g) => g.state === 'active' || g.site_id === row.group_id);
  const listed = choices.some((g) => g.site_id === row.group_id);
  return (
    <form
      data-testid="edit-form"
      onSubmit={(e) => {
        e.preventDefault();
        if (name.trim() !== '') onSave(name.trim(), group, details.trim());
      }}
    >
      <Input label={`${T.editFields.name} (${row.employee_id})`} autoComplete="off" maxLength={100} value={name} onChange={(e) => setName(e.target.value)} required />
      <div className="field">
        <label htmlFor={`g-${row.id}`}>{T.editFields.group}</label>
        <select id={`g-${row.id}`} className="select" value={group} onChange={(e) => setGroup(e.target.value)}>
          {listed ? null : <option value={row.group_id}>{T.noGroup}</option>}
          {choices.map((g) => (
            <option key={g.site_id} value={g.site_id}>
              {g.name}
            </option>
          ))}
        </select>
      </div>
      <Input label={T.editFields.details} autoComplete="off" maxLength={500} value={details} onChange={(e) => setDetails(e.target.value)} />
      <Button type="submit" small>
        {T.save}
      </Button>{' '}
      <Button small variant="text" onClick={onCancel}>
        {T.cancel}
      </Button>
    </form>
  );
}

function Row({ item, outcome, canChange, groups, onEdit, onSetActive, onErase }: { item: EmployeeRow; outcome: RowOutcome | undefined; canChange: boolean; groups: GroupChoice[]; onEdit: EmployeesPageProps['onEdit']; onSetActive: EmployeesPageProps['onSetActive']; onErase: EmployeesPageProps['onErase'] }) {
  const [editing, setEditing] = useState(false);
  const [asking, setAsking] = useState(false);
  const working = outcome?.kind === 'working';
  const good = outcome?.kind === 'edited' || outcome?.kind === 'activated' || outcome?.kind === 'deactivated';
  if (outcome?.kind === 'erased') {
    return (
      <tr data-testid="employee-row">
        <td colSpan={canChange ? 6 : 5} className="help" role="status" data-testid="employee-change-erased">
          <SafeText value={item.employee_id} max={64} />: {T.changes.erased}
        </td>
      </tr>
    );
  }
  return (
    <tr data-testid="employee-row">
      <td>
        <SafeText value={item.employee_id} max={64} />
      </td>
      <td>
        {editing ? (
          <EditForm
            row={item}
            groups={groups}
            onSave={(n, g, d) => {
              setEditing(false);
              onEdit(item, n, g, d);
            }}
            onCancel={() => setEditing(false)}
          />
        ) : (
          <SafeText value={item.name} max={100} />
        )}
        {item.custom_details && !editing ? (
          <div className="help">
            <SafeText value={item.custom_details} max={500} />
          </div>
        ) : null}
        {outcome && outcome.kind !== 'working' ? (
          <div className={good ? 'help' : 'alert danger'} role={good ? 'status' : 'alert'} data-testid={`employee-change-${outcome.kind}`}>
            {T.changes[outcome.kind]}
          </div>
        ) : null}
      </td>
      <td>{item.group_name === null ? T.noGroup : <SafeText value={item.group_name} max={60} />}</td>
      <td>{item.has_face_data ? T.face.yes : T.face.no}</td>
      <td>
        <span className={item.active ? 'badge b-success' : 'badge b-neutral'}>{T.state[item.active ? 'active' : 'deactivated']}</span>
      </td>
      {canChange ? (
        <td>
          <Button small variant="outline" busy={working} onClick={() => setEditing(true)}>
            {T.edit}
          </Button>{' '}
          <Button small variant="outline" busy={working} onClick={() => onSetActive(item.id, item.active ? 'deactivated' : 'active')}>
            {working ? T.working : item.active ? T.deactivate : T.activate}
          </Button>{' '}
          {asking ? (
            <span data-testid="erase-ask" role="alertdialog" aria-label={T.eraseAsk}>
              {T.eraseAsk}{' '}
              <Button
                small
                variant="outline"
                busy={working}
                onClick={() => {
                  setAsking(false);
                  onErase(item.id);
                }}
              >
                {T.eraseConfirm}
              </Button>{' '}
              <Button small variant="text" onClick={() => setAsking(false)}>
                {T.cancel}
              </Button>
            </span>
          ) : (
            <Button small variant="outline" busy={working} onClick={() => setAsking(true)}>
              {T.erase}
            </Button>
          )}
        </td>
      ) : null}
    </tr>
  );
}

/**
 * @class EmployeesPage
 * @story US-TEN02-005
 * @subtask ST-TEN02-005-FE-04
 * @contract C-TEN02-01
 * @owasp A01 A03 AC-SEC-TEN-09-04
 * In plain words: the server lists and changes only this tenant's people and decides each call again; the buttons are a convenience.
 */
export function EmployeesPage({ canChange, params, state, groups, rows, onSearch, onMore, onEdit, onSetActive, onErase, onRetry }: EmployeesPageProps) {
  const searching = params.q !== '' || params.state !== 'all' || params.group !== '';
  const empty = searching ? T.empty : T.emptyFirst;
  return (
    <section data-testid="employees">
      <div className="page-head">
        <h1>{T.title}</h1>
        <p className="sub">{canChange ? T.intro : T.introViewer}</p>
      </div>
      <Filters params={params} groups={groups} busy={state.kind === 'loading'} onSearch={onSearch} />
      {state.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' || state.kind === 'invalid' ? (
        <Alert kind="danger" testId={`employees-${state.kind}`}>
          {T.changes[state.kind]}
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
            <h2>{empty.title}</h2>
            <p className="sub">{empty.body}</p>
          </div>
        </div>
      ) : null}
      {state.kind === 'ready' && state.items.length > 0 ? (
        <>
          <div className="table-wrap">
            <table className="tbl">
              <thead>
                <tr>
                  {Object.entries(T.columns)
                    .filter(([key]) => canChange || key !== 'action')
                    .map(([, name]) => (
                      <th key={name} scope="col">
                        {name}
                      </th>
                    ))}
                </tr>
              </thead>
              <tbody>
                {state.items.map((item) => (
                  <Row key={item.id} item={item} outcome={rows[item.id]} canChange={canChange} groups={groups} onEdit={onEdit} onSetActive={onSetActive} onErase={onErase} />
                ))}
              </tbody>
            </table>
          </div>
          {state.next !== null ? (
            <Button variant="outline" busy={state.more} onClick={onMore}>
              {state.more ? T.loadingMore : T.more}
            </Button>
          ) : null}
        </>
      ) : null}
    </section>
  );
}

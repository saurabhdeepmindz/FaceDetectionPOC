/**
 * @file     src/features/employees/components/DirectoryPanel/DirectoryPanel.tsx
 * @module   Employees
 * @description
 *   The registered directory on the Tenant Dashboard.
 *   In plain words: a short list of the people with a face on file (name, ID, group, state), a search box, an Add button that goes to the Employees page, and a Delete button that asks first and then erases the person for good. A Viewer can read the list but sees no Add or Delete.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-032
 * @subtask  ST-TEN01-032-FE-01
 * @contract C-TEN02-01
 */
import { useCallback, useEffect, useState } from 'react';

import { Button } from '../../../../components/ui/Button';
import type { EmployeeRow } from '../../types/employees.types';
import { EmployeesService } from '../../services/employees.service';

export const DIRECTORY_TEXT = {
  title: 'Registered directory',
  intro: 'The people registered for face checks in your organisation.',
  search: 'Search by name or ID',
  searchGo: 'Search',
  add: 'Add person',
  remove: (name: string): string => `Delete ${name}`,
  sure: (name: string): string => `Erase ${name} and every face on file for good? This cannot be undone.`,
  confirm: 'Yes, erase',
  cancel: 'Keep',
  erased: 'The person was erased.',
  failed: 'The directory could not be loaded.',
  eraseFailed: 'The person could not be erased. Try again.',
  loading: 'Loading the directory\u2026',
  empty: 'Nobody is registered yet.',
  more: 'Showing the first people only. Open the Employees page for the full list.',
  head: ['Name', 'ID', 'Group', 'State'],
  state: (r: EmployeeRow): string => (!r.active ? 'Deactivated' : r.has_face_data ? 'Active' : 'No face yet'),
} as const;

const START = { q: '', state: 'all', group: '', sort: 'name', order: 'asc' };
const SHOWN = 8;

export interface DirectoryPanelProps {
  canChange: boolean;
  onSessionEnded: () => void;
  onAdd: () => void;
  service?: Pick<EmployeesService, 'list' | 'erase'>;
}

type View = { kind: 'loading' } | { kind: 'ready'; rows: EmployeeRow[]; more: boolean } | { kind: 'failed' };

/**
 * @class DirectoryPanel
 * @story US-TEN01-032
 * @subtask ST-TEN01-032-FE-01
 * @contract C-TEN02-01
 * @owasp A01 A03
 * In plain words: the server decides every call again; Delete asks first; names are shown as text.
 */
export function DirectoryPanel({ canChange, onSessionEnded, onAdd, service }: DirectoryPanelProps) {
  const [api] = useState(() => service ?? new EmployeesService());
  const [q, setQ] = useState('');
  const [applied, setApplied] = useState('');
  const [view, setView] = useState<View>({ kind: 'loading' });
  const [asking, setAsking] = useState<EmployeeRow | null>(null);
  const [note, setNote] = useState<string | null>(null);

  const load = useCallback(async () => {
    const answer = await api.list({ ...START, q: applied }, null);
    if (answer.kind === 'ok') setView({ kind: 'ready', rows: answer.page.items.slice(0, SHOWN), more: answer.page.items.length > SHOWN || answer.page.next_cursor !== null });
    else if (answer.kind === 'session_ended') onSessionEnded();
    else setView({ kind: 'failed' });
  }, [api, applied, onSessionEnded]);

  useEffect(() => {
    void load();
  }, [load]);

  const erase = async () => {
    if (!asking) return;
    const answer = await api.erase(asking.id);
    setAsking(null);
    setNote(answer.kind === 'erased' ? DIRECTORY_TEXT.erased : DIRECTORY_TEXT.eraseFailed);
    if (answer.kind === 'erased') await load();
  };

  return (
    <div className="card" data-testid="directory-panel">
      <div className="card-body">
        <h2>{DIRECTORY_TEXT.title}</h2>
        <p className="help">{DIRECTORY_TEXT.intro}</p>
        <form
          data-testid="directory-search"
          onSubmit={(e) => {
            e.preventDefault();
            setApplied(q.trim());
          }}
        >
          <label htmlFor="directory-q">{DIRECTORY_TEXT.search}</label>{' '}
          <input id="directory-q" value={q} maxLength={100} onChange={(e) => setQ(e.target.value)} />{' '}
          <Button type="submit" small variant="outline">{DIRECTORY_TEXT.searchGo}</Button>
          {canChange ? <> <Button small variant="primary" onClick={onAdd}>{DIRECTORY_TEXT.add}</Button></> : null}
        </form>
        {note ? <p className="help" role="status" data-testid="directory-note">{note}</p> : null}
        {view.kind === 'loading' ? <p data-testid="directory-loading">{DIRECTORY_TEXT.loading}</p> : null}
        {view.kind === 'failed' ? <p className="alert danger" data-testid="directory-failed">{DIRECTORY_TEXT.failed}</p> : null}
        {view.kind === 'ready' && view.rows.length === 0 ? <p className="help" data-testid="directory-empty">{DIRECTORY_TEXT.empty}</p> : null}
        {view.kind === 'ready' && view.rows.length > 0 ? (
          <table className="table">
            <thead>
              <tr>{DIRECTORY_TEXT.head.map((h) => <th key={h} scope="col">{h}</th>)}{canChange ? <th scope="col"><span className="visually-hidden">Actions</span></th> : null}</tr>
            </thead>
            <tbody>
              {view.rows.map((r) => (
                <tr key={r.id} data-testid="directory-row">
                  <td>{r.name}</td>
                  <td>{r.employee_id}</td>
                  <td>{r.group_name ?? r.group_id}</td>
                  <td>{DIRECTORY_TEXT.state(r)}</td>
                  {canChange ? <td><Button small variant="outline" onClick={() => setAsking(r)}>{DIRECTORY_TEXT.remove(r.name)}</Button></td> : null}
                </tr>
              ))}
            </tbody>
          </table>
        ) : null}
        {view.kind === 'ready' && view.more ? <p className="help">{DIRECTORY_TEXT.more}</p> : null}
        {asking ? (
          <div role="alertdialog" aria-label={DIRECTORY_TEXT.remove(asking.name)} data-testid="directory-confirm" className="alert warning">
            <p>{DIRECTORY_TEXT.sure(asking.name)}</p>
            <Button small variant="danger" onClick={() => void erase()}>{DIRECTORY_TEXT.confirm}</Button>{' '}
            <Button small variant="outline" onClick={() => setAsking(null)}>{DIRECTORY_TEXT.cancel}</Button>
          </div>
        ) : null}
      </div>
    </div>
  );
}

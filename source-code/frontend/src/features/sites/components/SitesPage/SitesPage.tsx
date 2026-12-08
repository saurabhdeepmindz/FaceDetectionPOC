/**
 * @file     src/features/sites/components/SitesPage/SitesPage.tsx
 * @module   Sites
 * @description
 *   The Sites and Groups page: the table, the add form, rename and deactivate or activate.
 *   In plain words: names are text only; a viewer sees the table with no form and no Action column; the server decides each call again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-04
 * @contract C-TEN04-01
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { SITES_TEXT as T, STATE_LABEL } from '../../constants/sites.constants';
import type { AddOutcome, RowOutcome, SitesState } from '../../hooks/useSites';
import type { SiteRow } from '../../types/sites.types';

export interface SitesPageProps {
  canChange: boolean;
  state: SitesState;
  addOutcome: AddOutcome;
  rows: Record<string, RowOutcome>;
  onAdd: (name: string) => void;
  onRename: (siteId: string, name: string) => void;
  onSetState: (siteId: string, state: 'active' | 'deactivated') => void;
  onRetry: () => void;
}

function AddForm({ outcome, onAdd }: { outcome: AddOutcome; onAdd: (name: string) => void }) {
  const [name, setName] = useState('');
  const busy = outcome.kind === 'adding';
  const refused = outcome.kind === 'invalid' || outcome.kind === 'duplicate' || outcome.kind === 'too_many' || outcome.kind === 'forbidden' || outcome.kind === 'failed';
  return (
    <form
      className="card"
      data-testid="site-form"
      onSubmit={(e) => {
        e.preventDefault();
        if (!busy && name.trim() !== '') {
          onAdd(name.trim());
          setName('');
        }
      }}
    >
      <div className="card-body">
        <h2>{T.add.title}</h2>
        <Input label={T.add.name} help={T.add.help} autoComplete="off" maxLength={60} value={name} onChange={(e) => setName(e.target.value)} required />
        <Button type="submit" small busy={busy}>
          {busy ? T.add.adding : T.add.submit}
        </Button>
        {outcome.kind === 'added' ? (
          <div className="help" role="status" data-testid="site-added">
            {T.add.added}
          </div>
        ) : null}
        {refused ? (
          <div className="alert danger" role="alert" data-testid={`site-${outcome.kind}`}>
            {T.add.outcomes[outcome.kind]}
          </div>
        ) : null}
      </div>
    </form>
  );
}

function Row({ item, outcome, canChange, lastActive, onRename, onSetState }: { item: SiteRow; outcome: RowOutcome | undefined; canChange: boolean; lastActive: boolean; onRename: (id: string, name: string) => void; onSetState: (id: string, state: 'active' | 'deactivated') => void }) {
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState(item.name);
  const off = item.state === 'deactivated';
  const working = outcome?.kind === 'working';
  const good = outcome?.kind === 'renamed' || outcome?.kind === 'activated' || outcome?.kind === 'deactivated';
  return (
    <tr data-testid="site-row">
      <td>
        {editing ? (
          <form
            data-testid="rename-form"
            onSubmit={(e) => {
              e.preventDefault();
              if (draft.trim() !== '') {
                setEditing(false);
                onRename(item.site_id, draft.trim());
              }
            }}
          >
            <Input label={`${T.renameLabel} ${item.name}`} autoComplete="off" maxLength={60} value={draft} onChange={(e) => setDraft(e.target.value)} required />
            <Button type="submit" small>
              {T.save}
            </Button>{' '}
            <Button
              small
              variant="text"
              onClick={() => {
                setEditing(false);
                setDraft(item.name);
              }}
            >
              {T.cancel}
            </Button>
          </form>
        ) : (
          <SafeText value={item.name} max={60} />
        )}
        {outcome && outcome.kind !== 'working' ? (
          <div className={good ? 'help' : 'alert danger'} role={good ? 'status' : 'alert'} data-testid={`site-change-${outcome.kind}`}>
            {T.changes[outcome.kind]}
          </div>
        ) : null}
        {canChange && !off && lastActive ? <div className="help">{T.lastActive}</div> : null}
      </td>
      <td>
        <code>{item.site_id}</code>
      </td>
      <td>{item.employee_count}</td>
      <td>
        <span className={off ? 'badge b-neutral' : 'badge b-success'}>{STATE_LABEL[item.state] ?? ''}</span>
      </td>
      {canChange ? (
        <td>
          <Button small variant="outline" busy={working} onClick={() => setEditing(true)}>
            {T.rename}
          </Button>{' '}
          <Button small variant="outline" busy={working} onClick={() => onSetState(item.site_id, off ? 'active' : 'deactivated')}>
            {working ? T.working : off ? T.activate : T.deactivate}
          </Button>
        </td>
      ) : null}
    </tr>
  );
}

/**
 * @class SitesPage
 * @story US-TEN04-006
 * @subtask ST-TEN04-006-FE-04
 * @contract C-TEN04-01
 * @owasp A01 A03 AC-SEC-TEN-11-01
 * In plain words: the server lists and changes only this tenant's entries and decides each call again; the buttons are a convenience.
 */
export function SitesPage({ canChange, state, addOutcome, rows, onAdd, onRename, onSetState, onRetry }: SitesPageProps) {
  const empty = canChange ? T.empty : T.emptyViewer;
  const active = state.kind === 'ready' ? state.items.filter((i) => i.state === 'active').length : 0;
  return (
    <section data-testid="sites">
      <div className="page-head">
        <h1>{T.title}</h1>
        <p className="sub">{canChange ? T.intro : T.introViewer}</p>
      </div>
      {canChange && state.kind === 'ready' ? <AddForm outcome={addOutcome} onAdd={onAdd} /> : null}
      {state.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? (
        <Alert kind="danger" testId="sites-forbidden">
          {T.changes.forbidden}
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
                <Row key={item.site_id} item={item} outcome={rows[item.site_id]} canChange={canChange} lastActive={active === 1} onRename={onRename} onSetState={onSetState} />
              ))}
            </tbody>
          </table>
        </div>
      ) : null}
    </section>
  );
}

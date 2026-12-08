/**
 * @file     src/features/api-keys/components/KeysPage/KeysPage.tsx
 * @module   ApiKeys
 * @description
 *   The API keys page: the list, the make form, the once-only secret and the revoke confirmation.
 *   In plain words: labels are text only; the whole key is shown in one panel until the person says it is saved; revoke asks first.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-04
 * @contract C-TEN05-01
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { KEYS_TEXT as T, SCOPE_LABEL, SCOPE_OPTIONS, STATUS_LABEL } from '../../constants/keys.constants';
import type { CreateOutcome, KeysState, RevokeOutcome } from '../../hooks/useKeys';
import type { CreatedKey, KeyRow } from '../../types/keys.types';

export interface KeysPageProps {
  state: KeysState;
  createOutcome: CreateOutcome;
  created: CreatedKey | null;
  revokes: Record<string, RevokeOutcome>;
  onCreate: (label: string, scopes: string[]) => void;
  onRevoke: (keyId: string) => void;
  onCloseSecret: () => void;
  onRetry: () => void;
}

const when = (iso: string | null): string => {
  if (iso === null) return T.never;
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? '' : `${d.toISOString().slice(0, 16).replace('T', ' ')} UTC`;
};

function CreateForm({ outcome, onCreate }: { outcome: CreateOutcome; onCreate: (label: string, scopes: string[]) => void }) {
  const [label, setLabel] = useState('');
  const [scopes, setScopes] = useState<string[]>(['enroll', 'recognize']);
  const busy = outcome.kind === 'making';
  const toggle = (value: string) => setScopes((now) => (now.includes(value) ? now.filter((s) => s !== value) : [...now, value]));
  return (
    <form
      className="card"
      data-testid="key-form"
      onSubmit={(e) => {
        e.preventDefault();
        if (!busy && label.trim() !== '' && scopes.length > 0) onCreate(label.trim(), SCOPE_OPTIONS.map((o) => o.value).filter((v) => scopes.includes(v)));
      }}
    >
      <div className="card-body">
        <h2>{T.create.title}</h2>
        <Input label={T.create.label} help={T.create.labelHelp} autoComplete="off" maxLength={100} value={label} onChange={(e) => setLabel(e.target.value)} required />
        <fieldset className="field">
          <legend>{T.create.scopes}</legend>
          {SCOPE_OPTIONS.map((o) => (
            <label key={o.value} className="check">
              <input type="checkbox" checked={scopes.includes(o.value)} onChange={() => toggle(o.value)} /> {o.label}
            </label>
          ))}
        </fieldset>
        <Button type="submit" small busy={busy}>
          {busy ? T.create.making : T.create.submit}
        </Button>
        {outcome.kind === 'invalid' || outcome.kind === 'forbidden' || outcome.kind === 'failed' ? (
          <div className="alert danger" role="alert" data-testid={`key-${outcome.kind}`}>
            {T.create.outcomes[outcome.kind]}
          </div>
        ) : null}
      </div>
    </form>
  );
}

function Secret({ created, onDone }: { created: CreatedKey; onDone: () => void }) {
  const [copy, setCopy] = useState<'idle' | 'copied' | 'failed'>('idle');
  const doCopy = async () => {
    try {
      await navigator.clipboard.writeText(created.key);
      setCopy('copied');
    } catch {
      setCopy('failed');
    }
  };
  return (
    <div className="card" data-testid="key-secret" role="region" aria-label={T.secret.title}>
      <div className="card-body">
        <h2>{T.secret.title}</h2>
        <p>
          <SafeText value={created.label} max={100} />
        </p>
        <Alert kind="warning" testId="key-secret-warning">
          {T.secret.warning}
        </Alert>
        <p>
          <code data-testid="new-key" style={{ wordBreak: 'break-all' }}>
            {created.key}
          </code>
        </p>
        <Button small variant="outline" onClick={() => void doCopy()}>
          {copy === 'copied' ? T.secret.copied : T.secret.copy}
        </Button>{' '}
        <Button small onClick={onDone}>
          {T.secret.done}
        </Button>
        {copy === 'failed' ? (
          <div className="alert danger" role="alert" data-testid="key-copy-failed">
            {T.secret.copyFailed}
          </div>
        ) : null}
      </div>
    </div>
  );
}

function Row({ item, outcome, onRevoke }: { item: KeyRow; outcome: RevokeOutcome | undefined; onRevoke: (keyId: string) => void }) {
  const [asking, setAsking] = useState(false);
  const revoked = item.status === 'revoked';
  const working = outcome?.kind === 'working';
  const note = outcome && outcome.kind !== 'working' ? T.changes[outcome.kind] : null;
  return (
    <tr data-testid="key-row">
      <td>
        <SafeText value={item.label} max={100} />
        {note ? (
          <div className={outcome?.kind === 'revoked' ? 'help' : 'alert danger'} role={outcome?.kind === 'revoked' ? 'status' : 'alert'} data-testid={`revoke-${outcome?.kind}`}>
            {note}
          </div>
        ) : null}
      </td>
      <td>
        <code>{item.key_id}</code>
      </td>
      <td>{item.scopes.map((s) => SCOPE_LABEL[s] ?? '').filter(Boolean).join(', ')}</td>
      <td>
        <span className={revoked ? 'badge b-neutral' : 'badge b-success'}>{STATUS_LABEL[item.status] ?? ''}</span>
      </td>
      <td>{when(item.created_at)}</td>
      <td>{when(item.last_used_at)}</td>
      <td>
        {revoked ? null : asking ? (
          <>
            <span className="help">{T.confirm.ask}</span>{' '}
            <Button
              small
              variant="outline"
              busy={working}
              onClick={() => {
                setAsking(false);
                onRevoke(item.key_id);
              }}
            >
              {T.confirm.yes}
            </Button>{' '}
            <Button small variant="text" onClick={() => setAsking(false)}>
              {T.confirm.no}
            </Button>
          </>
        ) : (
          <Button small variant="outline" busy={working} onClick={() => setAsking(true)}>
            {working ? T.revoking : T.revoke}
          </Button>
        )}
      </td>
    </tr>
  );
}

/**
 * @class KeysPage
 * @story US-TEN05-001
 * @subtask ST-TEN05-001-FE-04
 * @contract C-TEN05-01
 * @owasp A01 A02 A03 AC-SEC-TEN-05-01
 * In plain words: the server lists and changes only this tenant's keys and decides each call again; the buttons are a convenience.
 */
export function KeysPage({ state, createOutcome, created, revokes, onCreate, onRevoke, onCloseSecret, onRetry }: KeysPageProps) {
  return (
    <section data-testid="api-keys">
      <div className="page-head">
        <h1>{T.title}</h1>
        <p className="sub">{T.intro}</p>
      </div>
      {created ? <Secret created={created} onDone={onCloseSecret} /> : null}
      {state.kind === 'ready' ? <CreateForm outcome={createOutcome} onCreate={onCreate} /> : null}
      {state.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? (
        <Alert kind="danger" testId="keys-forbidden">
          {T.create.outcomes.forbidden}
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
          </div>
        </div>
      ) : null}
      {state.kind === 'ready' && state.items.length > 0 ? (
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
                <Row key={item.key_id} item={item} outcome={revokes[item.key_id]} onRevoke={onRevoke} />
              ))}
            </tbody>
          </table>
        </div>
      ) : null}
    </section>
  );
}

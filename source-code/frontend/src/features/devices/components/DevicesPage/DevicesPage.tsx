/**
 * @file     src/features/devices/components/DevicesPage/DevicesPage.tsx
 * @module   Device registry
 * @description
 *   The Devices screen.
 *   In plain words: a table of the devices with add, rename, revoke and new code; a Viewer sees the table only; the pairing code is shown once in its own box; every text from the server is shown as text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-05
 * @contract C-API10-03
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { Select } from '../../../../components/ui/Select';
import { DEVICES_TEXT as T, clock, limitOk, nameOk } from '../../constants/devices.constants';
import type { DevicesState } from '../../hooks/useDevices';
import type { IssuedCode } from '../../types/devices.types';

export interface DevicesPageProps {
  state: DevicesState;
  issued: IssuedCode | null;
  problem: string | null;
  busy: boolean;
  onAdd: (name: string, type: string) => Promise<boolean>;
  onRename: (id: string, name: string) => Promise<boolean>;
  onRevoke: (id: string) => Promise<boolean>;
  onNewCode: (id: string) => Promise<boolean>;
  onSetLimit: (id: string, limit: number | null) => Promise<boolean>;
  onDismiss: () => void;
  onRetry: () => void;
}

/**
 * @class DevicesPage
 * @story US-API10-003, US-API10-005
 * @subtask ST-API10-003-FE-05
 * @contract C-API10-03
 * @owasp A01 A03
 * In plain words: the server decides who may change; the page hides the buttons for a Viewer and the server refuses anyway.
 */
export function DevicesPage({ state, issued, problem, busy, onAdd, onRename, onRevoke, onNewCode, onSetLimit, onDismiss, onRetry }: DevicesPageProps) {
  const [name, setName] = useState('');
  const [type, setType] = useState('');
  const [bad, setBad] = useState(false);
  const [renaming, setRenaming] = useState<string | null>(null);
  const [draft, setDraft] = useState('');
  const [revoking, setRevoking] = useState<string | null>(null);
  const [limiting, setLimiting] = useState<string | null>(null);
  const [limitDraft, setLimitDraft] = useState('');
  const [limitBad, setLimitBad] = useState(false);
  const ready = state.kind === 'ready' ? state.data : null;
  const chosen = type || ready?.types[0]?.key || '';

  return (
    <section data-testid="devices-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {ready?.read_only ? <Alert kind="info" testId="devices-readonly">{T.readOnly}</Alert> : null}
      {state.kind === 'loading' ? <p data-testid="devices-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="devices-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="devices-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {problem ? <Alert kind="danger" testId="devices-problem">{T.refused[problem] ?? T.refused.failed}</Alert> : null}
      {issued ? (
        <div className="card" data-testid="devices-code-box">
          <h2>{T.codeTitle}</h2>
          <p data-testid="devices-code" style={{ fontSize: '1.6rem', letterSpacing: '0.15em', fontFamily: 'monospace' }}>{issued.code}</p>
          <p className="help">{T.codeNote(issued.device.name, clock(issued.expires))}</p>
          <Button variant="primary" small onClick={onDismiss}>
            {T.codeDone}
          </Button>
        </div>
      ) : null}
      {ready && !ready.read_only ? (
        <form
          data-testid="devices-add"
          onSubmit={(e) => {
            e.preventDefault();
            if (!nameOk(name)) {
              setBad(true);
              return;
            }
            setBad(false);
            void onAdd(name, chosen).then((ok) => {
              if (ok) setName('');
            });
          }}
        >
          <h2>{T.addTitle}</h2>
          <Input label={T.nameLabel} help={T.nameHelp} value={name} maxLength={80} error={bad ? T.badName : undefined} onChange={(e) => setName(e.target.value)} data-testid="devices-name" />
          <Select label={T.typeLabel} value={chosen} options={ready.types.map((t) => ({ value: t.key, label: t.name }))} onChange={setType} data-testid="devices-type" />
          <Button type="submit" variant="primary" disabled={busy}>
            {T.add}
          </Button>
        </form>
      ) : null}
      {ready ? (
        ready.items.length === 0 ? (
          <p data-testid="devices-empty">{T.empty}</p>
        ) : (
          <div className="table-wrap">
          <table className="table" data-testid="devices-table">
            <thead>
              <tr>
                {T.columns.map((c) => (
                  <th key={c} scope="col">
                    {c}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {ready.items.map((d) => (
                <tr key={d.id} data-testid="devices-row">
                  <td>
                    {renaming === d.id ? (
                      <form
                        onSubmit={(e) => {
                          e.preventDefault();
                          if (!nameOk(draft)) return;
                          void onRename(d.id, draft).then((ok) => {
                            if (ok) setRenaming(null);
                          });
                        }}
                      >
                        <Input label="New name" value={draft} maxLength={80} onChange={(e) => setDraft(e.target.value)} data-testid="devices-rename-input" />
                        <Button type="submit" variant="primary" small disabled={busy}>
                          {T.save}
                        </Button>{' '}
                        <Button variant="text" small onClick={() => setRenaming(null)}>
                          {T.cancel}
                        </Button>
                      </form>
                    ) : (
                      <SafeText value={d.name} max={80} />
                    )}
                  </td>
                  <td><SafeText value={d.type_name} max={60} /></td>
                  <td>{T.status[d.status] ?? d.status}</td>
                  <td><SafeText value={d.created_by} max={120} /></td>
                  <td>{clock(d.created_at)}</td>
                  <td>{clock(d.paired_at)}</td>
                  <td data-testid="devices-last-seen">{clock(d.last_seen_at)}</td>
                  <td data-testid="devices-limit">
                    {limiting === d.id ? (
                      <form
                        onSubmit={(e) => {
                          e.preventDefault();
                          if (!limitOk(limitDraft)) {
                            setLimitBad(true);
                            return;
                          }
                          setLimitBad(false);
                          void onSetLimit(d.id, Number(limitDraft)).then((ok) => {
                            if (ok) setLimiting(null);
                          });
                        }}
                      >
                        <Input label={T.limitLabel} help={T.limitHelp} value={limitDraft} maxLength={6} inputMode="numeric" error={limitBad ? T.limitBad : undefined} onChange={(e) => setLimitDraft(e.target.value)} data-testid="devices-limit-input" />
                        <Button type="submit" variant="primary" small disabled={busy}>
                          {T.save}
                        </Button>{' '}
                        <Button
                          variant="outline"
                          small
                          disabled={busy}
                          onClick={() => {
                            setLimitBad(false);
                            void onSetLimit(d.id, null).then((ok) => {
                              if (ok) setLimiting(null);
                            });
                          }}
                        >
                          {T.limitClear}
                        </Button>{' '}
                        <Button variant="text" small onClick={() => setLimiting(null)}>
                          {T.cancel}
                        </Button>
                      </form>
                    ) : d.rate_limit_per_minute === null ? (
                      T.limitNone
                    ) : (
                      T.limitValue(d.rate_limit_per_minute)
                    )}
                  </td>
                  <td>
                    {ready.read_only || d.status === 'revoked' ? null : revoking === d.id ? (
                      <>
                        <span>{T.revokeAsk}</span>{' '}
                        <Button variant="danger" small disabled={busy} onClick={() => void onRevoke(d.id).then(() => setRevoking(null))}>
                          {T.revokeYes}
                        </Button>{' '}
                        <Button variant="text" small onClick={() => setRevoking(null)}>
                          {T.cancel}
                        </Button>
                      </>
                    ) : (
                      <>
                        <Button
                          variant="outline"
                          small
                          onClick={() => {
                            setDraft(d.name);
                            setRenaming(d.id);
                          }}
                        >
                          {T.rename}
                        </Button>{' '}
                        {d.status === 'pending' ? (
                          <>
                            <Button variant="outline" small disabled={busy} onClick={() => void onNewCode(d.id)}>
                              {T.newCode}
                            </Button>{' '}
                          </>
                        ) : null}
                        <Button
                          variant="outline"
                          small
                          onClick={() => {
                            setLimitDraft(d.rate_limit_per_minute === null ? '' : String(d.rate_limit_per_minute));
                            setLimitBad(false);
                            setLimiting(d.id);
                          }}
                        >
                          {T.limitButton}
                        </Button>{' '}
                        <Button variant="outline" small onClick={() => setRevoking(d.id)}>
                          {T.revoke}
                        </Button>
                      </>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          </div>
        )
      ) : null}
    </section>
  );
}

/**
 * @file     src/features/parameters/components/ParametersPage/ParametersPage.tsx
 * @module   Tenant parameters
 * @description
 *   The Parameters screen.
 *   In plain words: one row for each setting with the value in force, its limits and any waiting request; an Administrator asks for a change with a reason or withdraws a waiting request; a Viewer reads.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003, US-PLT05-004, US-PLT05-005
 * @subtask  ST-PLT05-003-FE-04
 * @contract C-PLT05-03, C-PLT05-04
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { SafeText } from '../../../../components/ui/SafeText';
import { NOTICE_TEXT as N, PARAMETERS_TEXT as T, PARAMETER_NAMES, STRICTNESS_KEYS, showValue } from '../../constants/parameters.constants';
import { REASON, valueProblem } from '../../hooks/useParameters';
import type { ParametersNote, ParametersState } from '../../hooks/useParameters';
import type { ParameterItem } from '../../types/parameters.types';

export interface ParametersPageProps {
  state: ParametersState;
  note: ParametersNote | null;
  onAsk: (key: string, value: number, reason: string) => Promise<boolean>;
  onWithdraw: (key: string, id: number) => void;
  onDismiss: (id: number) => void;
  onRetry: () => void;
}

const PROBLEM: Record<string, string> = { notWhole: T.notWhole, unsafe: T.unsafe, same: T.same };

function AskForm({ item, onAsk, onClose, busy }: { item: ParameterItem; onAsk: ParametersPageProps['onAsk']; onClose: () => void; busy: boolean }) {
  const [value, setValue] = useState('');
  const [reason, setReason] = useState('');
  const problem = value.trim() === '' ? 'notWhole' : valueProblem(item, value);
  const reasonOk = reason.trim().length >= REASON.min && reason.trim().length <= REASON.max;
  const message = value.trim() === '' || problem === null ? null : problem === 'outside' ? T.outside(item.min, item.max) : PROBLEM[problem];
  return (
    <form
      data-testid={`ask-form-${item.key}`}
      onSubmit={(e) => {
        e.preventDefault();
        if (problem === null && reasonOk) void onAsk(item.key, Number(value), reason).then((ok) => ok && onClose());
      }}
    >
      <h3>{T.formTitle(item.name)}</h3>
      <label htmlFor={`value-${item.key}`}>{T.valueLabel}</label>{' '}
      <input id={`value-${item.key}`} data-testid={`value-${item.key}`} type="number" inputMode="numeric" step={1} min={item.min} max={item.max} value={value} aria-invalid={message ? true : undefined} onChange={(e) => setValue(e.target.value)} />
      {message ? <div className="alert danger" role="alert" data-testid={`value-error-${item.key}`}>{message}</div> : null}
      <br />
      <label htmlFor={`reason-${item.key}`}>{T.reasonLabel}</label>
      <textarea id={`reason-${item.key}`} data-testid={`reason-${item.key}`} rows={2} maxLength={REASON.max} value={reason} onChange={(e) => setReason(e.target.value)} />
      {reason !== '' && !reasonOk ? <p className="help">{T.reasonShort}</p> : null}
      <Button type="submit" variant="primary" small busy={busy} disabled={busy || problem !== null || !reasonOk}>
        {busy ? T.sending : T.send}
      </Button>{' '}
      <Button variant="outline" small disabled={busy} onClick={onClose}>
        {T.cancel}
      </Button>
    </form>
  );
}

function Row({ item, readOnly, note, open, onOpen, onClose, onAsk, onWithdraw }: { item: ParameterItem; readOnly: boolean; note: ParametersNote | null; open: boolean; onOpen: () => void; onClose: () => void; onAsk: ParametersPageProps['onAsk']; onWithdraw: ParametersPageProps['onWithdraw'] }) {
  const mine = note && note.key === item.key ? note : null;
  const busy = mine?.kind === 'busy';
  const decided = item.last_decision;
  return (
    <>
      <tr data-testid={`parameter-${item.key}`}>
        <td>{item.name}</td>
        <td data-testid={`value-in-force-${item.key}`}>
          {item.value} {item.unit}
        </td>
        <td>{item.default}</td>
        <td>
          {T.range(item.min, item.max, item.unit)}
          {item.safe ? <span className="help"> {item.safe === 'down' ? T.safeDown : T.safeUp}</span> : null}
        </td>
        <td>{item.source === 'approved' ? T.approved : T.usingDefault}</td>
      </tr>
      <tr>
        <td colSpan={5}>
          {item.waiting ? (
            <div data-testid={`waiting-${item.key}`}>
              <span className="badge b-warning">{T.states.waiting}</span> {T.waiting(item.waiting.new_value, T.clock(item.waiting.requested_at), item.waiting.requested_by)} <SafeText value={item.waiting.reason} max={300} />{' '}
              {!readOnly ? (
                <Button variant="outline" small busy={busy} disabled={busy} onClick={() => onWithdraw(item.key, item.waiting?.id ?? 0)}>
                  {busy ? T.withdrawing : T.withdraw}
                </Button>
              ) : null}
            </div>
          ) : null}
          {decided && !item.waiting ? (
            <div className="help" data-testid={`decision-${item.key}`}>
              {T.decision(T.states[decided.state] ?? decided.state, decided.new_value, T.clock(decided.decided_at ?? decided.requested_at), decided.decided_by)}
              {decided.decision_note ? (
                <>
                  {' '}
                  {T.noteLabel}
                  <SafeText value={decided.decision_note} max={300} />
                </>
              ) : null}
            </div>
          ) : null}
          {mine?.kind === 'ok' ? <div className="help" role="status" data-testid={`note-${item.key}`}>{mine.what === 'sent' ? T.sent : T.withdrawn}</div> : null}
          {mine?.kind === 'error' ? <div className="alert danger" role="alert" data-testid={`note-${item.key}`}>{T.errors[mine.error] ?? T.errors.failed}</div> : null}
          {!readOnly && !item.waiting && !open ? (
            <Button variant="outline" small onClick={onOpen}>
              {T.ask}
            </Button>
          ) : null}
          {open && !readOnly && !item.waiting ? <AskForm item={item} onAsk={onAsk} onClose={onClose} busy={busy} /> : null}
        </td>
      </tr>
    </>
  );
}

/**
 * @class ParametersPage
 * @story US-PLT05-003, US-PLT05-004, US-PLT05-005
 * @subtask ST-PLT05-003-FE-04
 * @contract C-PLT05-03, C-PLT05-04
 * @owasp A01 A03
 * In plain words: nothing changes until the platform administrator approves; text from the server is shown as text; the browser checks the range only as a convenience.
 */
export function ParametersPage({ state, note, onAsk, onWithdraw, onDismiss, onRetry }: ParametersPageProps) {
  const [open, setOpen] = useState<string | null>(null);
  const ready = state.kind === 'ready' ? state.data : null;
  return (
    <section data-testid="parameters-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {state.kind === 'loading' ? <p data-testid="parameters-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="parameters-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="parameters-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {ready ? (
        <>
          {ready.read_only ? <Alert kind="info" testId="parameters-viewer">{T.viewer}</Alert> : null}
          {ready.notices.length > 0 ? (
            <div data-testid="parameters-notices">
              <h2>{N.title}</h2>
              {ready.notices.map((n) => (
                <div key={n.id} className={`alert ${n.state === 'approved' ? 'success' : 'warning'}`} role="status" data-testid="parameters-notice">
                  {N.line(PARAMETER_NAMES[n.key] ?? n.key, n.state === 'expired' ? N.expired : (T.states[n.state] ?? n.state), showValue(n.key, n.new_value), n.state === 'expired' ? '' : T.clock(n.decided_at ?? n.requested_at), n.state === 'expired' ? null : n.decided_by)}
                  {n.decision_note ? (
                    <>
                      {' '}
                      {N.noteLabel}
                      <SafeText value={n.decision_note} max={300} />
                    </>
                  ) : null}{' '}
                  <Button variant="outline" small onClick={() => onDismiss(n.id)}>
                    {N.dismiss}
                  </Button>
                </div>
              ))}
            </div>
          ) : null}
          <table className="table" data-testid="parameters-table">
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
              {ready.items
                .filter((i) => !STRICTNESS_KEYS.includes(i.key))
                .map((i) => (
                  <Row key={i.key} item={i} readOnly={ready.read_only} note={note} open={open === i.key} onOpen={() => setOpen(i.key)} onClose={() => setOpen(null)} onAsk={onAsk} onWithdraw={onWithdraw} />
                ))}
            </tbody>
          </table>
          <p className="help">{T.strictnessNote}</p>
        </>
      ) : null}
    </section>
  );
}

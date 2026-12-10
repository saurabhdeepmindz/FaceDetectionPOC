/**
 * @file     src/features/actionlog/components/ActionLogPage/ActionLogPage.tsx
 * @module   Platform action log
 * @description
 *   The Action Log screen.
 *   In plain words: a date filter and the rows of what platform administrators did; every cell is shown as text; nothing on the page changes anything.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-04
 * @contract C-PLT04-07
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { SafeText } from '../../../../components/ui/SafeText';
import { ACTION_LOG_TEXT as T } from '../../constants/actionlog.constants';
import type { LogState } from '../../hooks/useActionLog';
import type { LogFilter } from '../../types/actionlog.types';

export interface ActionLogPageProps {
  state: LogState;
  isSupport: boolean;
  onApply: (filter: LogFilter) => boolean;
  onMore: () => void;
  onRetry: () => void;
}

/**
 * @class ActionLogPage
 * @story US-PLT04-007
 * @subtask ST-PLT04-007-FE-04
 * @contract C-PLT04-07
 * @owasp A01 A03 A09
 * In plain words: the server decides who may read; text from the log is shown as text.
 */
export function ActionLogPage({ state, isSupport, onApply, onMore, onRetry }: ActionLogPageProps) {
  const [from, setFrom] = useState('');
  const [to, setTo] = useState('');
  const [bad, setBad] = useState(false);
  return (
    <section data-testid="action-log-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {isSupport ? <Alert kind="info" testId="action-log-readonly">{T.readOnly}</Alert> : null}
      <form
        data-testid="action-log-filter"
        onSubmit={(e) => {
          e.preventDefault();
          setBad(!onApply({ from: from.trim(), to: to.trim() }));
        }}
      >
        <label htmlFor="al-from">{T.from}</label> <input id="al-from" data-testid="al-from" type="date" value={from} onChange={(e) => setFrom(e.target.value)} />{' '}
        <label htmlFor="al-to">{T.to}</label> <input id="al-to" data-testid="al-to" type="date" value={to} onChange={(e) => setTo(e.target.value)} />{' '}
        <Button type="submit" variant="primary" small>
          {T.apply}
        </Button>
      </form>
      {bad ? <div className="alert danger" role="alert" data-testid="action-log-bad-filter">{T.badFilter}</div> : null}
      {state.kind === 'loading' ? <p data-testid="action-log-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="action-log-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'invalid' ? <div className="alert danger" role="alert" data-testid="action-log-refused">{T.refused}</div> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="action-log-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' ? (
        state.items.length === 0 ? (
          <p data-testid="action-log-empty">{T.empty}</p>
        ) : (
          <>
            <table className="table" data-testid="action-log-table">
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
                {state.items.map((e) => (
                  <tr key={e.id} data-testid="action-log-row">
                    <td>{T.clock(e.at)}</td>
                    <td><SafeText value={e.by} max={120} /></td>
                    <td><SafeText value={e.action} max={120} /></td>
                    <td><SafeText value={e.target} max={120} /></td>
                    <td><SafeText value={e.result} max={60} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
            {state.next !== null ? (
              <Button variant="outline" small onClick={onMore}>
                {T.more}
              </Button>
            ) : null}
          </>
        )
      ) : null}
    </section>
  );
}

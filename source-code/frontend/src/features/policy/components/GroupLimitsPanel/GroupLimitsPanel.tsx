/**
 * @file     src/features/policy/components/GroupLimitsPanel/GroupLimitsPanel.tsx
 * @module   Match policy
 * @description
 *   The "Gate limits for each group" section of the Match Strictness and Policy page.
 *   In plain words: lists the groups that have limits of their own, lets the Administrator add or edit one group inside the allowed ranges (an empty box means the standard value) and put a group back to the standard values; every refusal is plain text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-04
 * @pseudo-source none (R125)
 * @lld-synced v0.1
 * @status   built
 * @story    US-API04-003, US-API04-004
 * @subtask  ST-API04-004-FE-03
 * @contract C-API04-03, C-API04-04
 */
import { useCallback, useEffect, useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { GROUP_LIMITS_TEXT as T } from '../../constants/groupLimits.constants';
import { groupLimitsService, LIMIT_NAMES } from '../../services/groupLimits.service';
import type { GroupLimitsService, GroupLimitsView, LimitName, Limits } from '../../services/groupLimits.service';

export interface GroupLimitsPanelProps {
  onSessionEnded: () => void;
  service?: Pick<GroupLimitsService, 'read' | 'save' | 'reset'>;
}

const GROUP_FORM = /^[A-Za-z0-9_-]{1,64}$/;

export function GroupLimitsPanel({ onSessionEnded, service = groupLimitsService }: GroupLimitsPanelProps) {
  const [view, setView] = useState<GroupLimitsView | null>(null);
  const [group, setGroup] = useState('');
  const [draft, setDraft] = useState<Partial<Record<LimitName, string>>>({});
  const [note, setNote] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const refuse = useCallback(
    (kind: string) => {
      if (kind === 'session_ended') onSessionEnded();
      else setError(T.errors[kind] ?? T.errors.failed);
    },
    [onSessionEnded],
  );
  const load = useCallback(async () => {
    const result = await service.read();
    if (result.kind === 'ok') setView(result.view);
    else refuse(result.kind);
  }, [service, refuse]);
  useEffect(() => {
    void load();
  }, [load]);

  function edit(id: string, limits: Limits) {
    setGroup(id);
    setDraft(Object.fromEntries(Object.entries(limits).map(([k, v]) => [k, String(v)])));
    setNote(null);
    setError(null);
  }
  async function save() {
    const limits: Limits = {};
    for (const name of LIMIT_NAMES) {
      const text = (draft[name] ?? '').trim();
      if (text !== '') limits[name] = Number(text);
    }
    setNote(null);
    setError(null);
    if (Object.keys(limits).length === 0) {
      setError(T.nothing);
      return;
    }
    setBusy(true);
    const result = await service.save(group.trim(), limits);
    setBusy(false);
    if (result.kind === 'ok') {
      setNote(T.saved(group.trim()));
      await load();
    } else refuse(result.kind);
  }
  async function reset(id: string) {
    setBusy(true);
    setNote(null);
    setError(null);
    const result = await service.reset(id);
    setBusy(false);
    if (result.kind === 'ok') {
      setNote(T.resetDone(id));
      await load();
    } else refuse(result.kind);
  }

  return (
    <div className="card" data-testid="group-limits">
      <div className="card-body">
        <h2>{T.title}</h2>
        <p className="help">{T.intro}</p>
        {view === null ? (
          error ? null : <p className="help">{T.loading}</p>
        ) : (
          <>
            {view.groups.length === 0 ? (
              <p className="help">{T.none}</p>
            ) : (
              <table>
                <thead>
                  <tr>
                    <th>{T.colGroup}</th>
                    <th>{T.colLimits}</th>
                    <th>{T.colChanged}</th>
                    <th />
                  </tr>
                </thead>
                <tbody>
                  {view.groups.map((g) => (
                    <tr key={g.group_id} data-testid="group-limits-row">
                      <td>{g.group_id}</td>
                      <td>{LIMIT_NAMES.filter((n) => g.limits[n] !== undefined).map((n) => `${T.limits[n].label}: ${g.limits[n]}`).join('; ')}</td>
                      <td>{g.updated_at.slice(0, 10)} {g.updated_by ? `(${g.updated_by.slice(0, 8)})` : ''}</td>
                      <td>
                        <Button variant="outline" disabled={busy} onClick={() => edit(g.group_id, g.limits)}>
                          {T.edit}
                        </Button>{' '}
                        <Button variant="outline" disabled={busy} onClick={() => void reset(g.group_id)}>
                          {T.reset}
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
            <p>
              <label htmlFor="group-limits-group">{T.groupLabel}</label>{' '}
              <input id="group-limits-group" type="text" maxLength={64} value={group} onChange={(e) => setGroup(e.target.value)} aria-invalid={group !== '' && !GROUP_FORM.test(group.trim())} />
              <span className="help"> {T.groupHelp}</span>
            </p>
            {LIMIT_NAMES.map((name) => (
              <p key={name}>
                <label htmlFor={`group-limit-${name}`}>{T.limits[name].label}</label>{' '}
                <input id={`group-limit-${name}`} type="number" step="any" value={draft[name] ?? ''} onChange={(e) => setDraft({ ...draft, [name]: e.target.value })} />
                <span className="help"> {T.standard(view.standard[name])}. {T.range(view.ranges[name].min, view.ranges[name].max)}.</span>
              </p>
            ))}
            <Button variant="primary" busy={busy} disabled={busy || !GROUP_FORM.test(group.trim())} onClick={() => void save()}>
              {T.save}
            </Button>
          </>
        )}
        {note ? <div className="help" role="status" data-testid="group-limits-note">{note}</div> : null}
        {error ? <Alert kind="danger" testId="group-limits-error">{error}</Alert> : null}
      </div>
    </div>
  );
}

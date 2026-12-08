/**
 * @file     src/features/users/components/UsersPage/UsersPage.tsx
 * @module   Users
 * @description
 *   The account list with Unlock.
 *   In plain words: `UsersPage` shows person, role, state and, for a locked person, an Unlock button; each row shows its own outcome; names are text only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-04
 * @contract C-LGN01-03
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { ROLE_LABEL, STATUS_LABEL, USERS_TEXT as T } from '../../constants/users.constants';
import type { ChangeOutcome, InviteOutcome, UnlockOutcome, UsersState } from '../../hooks/useUsers';
import type { UserRow } from '../../types/users.types';

export interface UsersPageProps {
  variant: 'tenant' | 'platform';
  state: UsersState;
  unlocks: Record<string, UnlockOutcome>;
  changes: Record<string, ChangeOutcome>;
  onUnlock: (id: string) => void;
  onDisable: (id: string) => void;
  onEnable: (id: string) => void;
  invite: InviteOutcome;
  onInvite: (username: string, role: string) => void;
  onChangeRole: (id: string, role: string) => void;
  onResend: (id: string) => void;
  onCancelInvitation: (id: string) => void;
  onRetry: () => void;
}

interface RowProps {
  item: UserRow;
  outcome: UnlockOutcome | undefined;
  change: ChangeOutcome | undefined;
  onUnlock: (id: string) => void;
  onDisable: (id: string) => void;
  onEnable: (id: string) => void;
  onChangeRole: (id: string, role: string) => void;
  onResend: (id: string) => void;
  onCancelInvitation: (id: string) => void;
  roleOptions: readonly { value: string; label: string }[];
}

function Row({ item, outcome, change, onUnlock, onDisable, onEnable, onChangeRole, onResend, onCancelInvitation, roleOptions }: RowProps) {
  const disabled = item.status === 'disabled';
  const locked = item.locked && outcome?.kind !== 'unlocked' && !disabled;
  const working = change?.kind === 'working';
  const good = change?.kind === 'disabled' || change?.kind === 'enabled' || change?.kind === 'role_changed' || change?.kind === 'sent' || change?.kind === 'cancelled';
  const invited = item.status === 'invited';
  const gone = change?.kind === 'cancelled';
  const sameSide = roleOptions.some((o) => o.value === item.role);
  return (
    <tr data-testid="user-row">
      <td>
        <SafeText value={item.username} max={254} />
        {outcome && outcome.kind !== 'unlocking' ? (
          <div className={outcome.kind === 'unlocked' ? 'help' : 'alert danger'} role={outcome.kind === 'unlocked' ? 'status' : 'alert'} data-testid={`unlock-${outcome.kind}`}>
            {T.unlocks[outcome.kind]}
          </div>
        ) : null}
        {change && change.kind !== 'working' ? (
          <div className={good ? 'help' : 'alert danger'} role={good ? 'status' : 'alert'} data-testid={`change-${change.kind}`}>
            {T.changes[change.kind]}
          </div>
        ) : null}
      </td>
      <td>
        {sameSide ? (
          <select className="select" aria-label={`${T.roleLabel} ${item.username}`} value={item.role} disabled={working} onChange={(e) => onChangeRole(item.id, e.target.value)}>
            {roleOptions.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        ) : (
          (ROLE_LABEL[item.role] ?? '')
        )}
      </td>
      <td>{locked ? <span className="badge b-warning">{T.locked}</span> : <span className={disabled || gone ? 'badge b-neutral' : invited ? 'badge b-warning' : 'badge b-success'}>{gone ? T.cancelled : (STATUS_LABEL[item.status] ?? '')}</span>}</td>
      <td>
        {locked ? (
          <Button small variant="outline" busy={outcome?.kind === 'unlocking'} onClick={() => onUnlock(item.id)}>
            {outcome?.kind === 'unlocking' ? T.unlocking : T.unlock}
          </Button>
        ) : null}
        {invited ? (
          gone ? null : (
            <>
              <Button small variant="outline" busy={working} onClick={() => onResend(item.id)}>
                {working ? T.working : T.resend}
              </Button>{' '}
              {item.role !== 'tenant_admin' ? (
                <Button small variant="outline" busy={working} onClick={() => onCancelInvitation(item.id)}>
                  {T.cancelInvitation}
                </Button>
              ) : null}
            </>
          )
        ) : disabled ? (
          <Button small variant="outline" busy={working} onClick={() => onEnable(item.id)}>
            {working ? T.working : T.enable}
          </Button>
        ) : (
          <Button small variant="outline" busy={working} onClick={() => onDisable(item.id)}>
            {working ? T.working : T.disable}
          </Button>
        )}
      </td>
    </tr>
  );
}

/**
 * @class UsersPage
 * @story US-LGN01-003
 * @subtask ST-LGN01-003-FE-04
 * @contract C-LGN01-03
 * @owasp A01 A03 AC-SEC-LGN-01-03
 * In plain words: the server lists only the accounts this person may manage and decides each unlock again; the button is a convenience.
 */
function InviteForm({ variant, outcome, onInvite }: { variant: 'tenant' | 'platform'; outcome: InviteOutcome; onInvite: (username: string, role: string) => void }) {
  const options = T.invite.options[variant];
  const [address, setAddress] = useState('');
  const [role, setRole] = useState<string>(options[0].value);
  const busy = outcome.kind === 'inviting';
  const note = outcome.kind === 'idle' || outcome.kind === 'inviting' ? null : outcome.kind === 'invited' ? `${T.invite.outcomes.invited} ${outcome.username}.` : T.invite.outcomes[outcome.kind];
  return (
    <form
      className="card"
      data-testid="invite-form"
      onSubmit={(e) => {
        e.preventDefault();
        if (!busy && address.trim() !== '') onInvite(address.trim(), role);
      }}
    >
      <div className="card-body">
        <h2>{T.invite.title}</h2>
        <Input label={T.invite.address} type="email" autoComplete="off" maxLength={254} value={address} onChange={(e) => setAddress(e.target.value)} required />
        <div className="field">
          <label htmlFor="invite-role">{T.invite.role}</label>
          <select id="invite-role" className="select" value={role} onChange={(e) => setRole(e.target.value)}>
            {options.map((o) => (
              <option key={o.value} value={o.value}>
                {o.label}
              </option>
            ))}
          </select>
        </div>
        <Button type="submit" small busy={busy}>
          {busy ? T.invite.sending : T.invite.send}
        </Button>
        {note ? (
          <div className={outcome.kind === 'invited' ? 'help' : 'alert danger'} role={outcome.kind === 'invited' ? 'status' : 'alert'} data-testid={`invite-${outcome.kind}`}>
            {note}
          </div>
        ) : null}
      </div>
    </form>
  );
}

export function UsersPage({ variant, state, unlocks, changes, invite, onUnlock, onDisable, onEnable, onInvite, onChangeRole, onResend, onCancelInvitation, onRetry }: UsersPageProps) {
  const text = T[variant];
  return (
    <section data-testid="users">
      <div className="page-head">
        <h1>{text.title}</h1>
        <p className="sub">{text.intro}</p>
      </div>
      {state.kind === 'ready' ? <InviteForm variant={variant} outcome={invite} onInvite={onInvite} /> : null}
      {state.kind === 'loading' ? <p data-testid="loading">{T.loading}</p> : null}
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
                <Row key={item.id} item={item} outcome={unlocks[item.id]} change={changes[item.id]} onUnlock={onUnlock} onDisable={onDisable} onEnable={onEnable} onChangeRole={onChangeRole} onResend={onResend} onCancelInvitation={onCancelInvitation} roleOptions={item.role.startsWith('tenant') ? T.roleOptions.tenant : T.roleOptions.platform} />
              ))}
            </tbody>
          </table>
        </div>
      ) : null}
    </section>
  );
}

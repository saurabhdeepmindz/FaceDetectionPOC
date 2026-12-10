/**
 * @file     src/features/tenants/components/TenantInvitationPanel/TenantInvitationPanel.tsx
 * @module   Tenant administration
 * @description
 *   The card on the tenant page that sends the invitation of the first administrator again.
 *   In plain words: a Super Administrator can press Send again at any time while the tenant is not offboarded; the server sends to the address it holds and says if the administrator already accepted.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-03
 * @contract C-PLT01-06
 * @owasp    A01
 */
import { useState } from 'react';

import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { TENANT_INVITATION_TEXT as I } from '../../constants/tenant.constants';
import type { LinkState } from '../../hooks/useInvitationLink';
import type { ResendState } from '../../hooks/useResendInvitation';

export interface TenantInvitationPanelProps {
  state: ResendState;
  busy: boolean;
  onResend: () => void;
  /** The one-time link route; optional so a page without it shows only Send again. */
  link?: { state: LinkState; busy: boolean; onMake: () => void; onHide: () => void };
}

const NOTE: Record<ResendState['kind'], { text: string; ok: boolean } | null> = {
  idle: null,
  sent: { text: I.sent, ok: true },
  already_accepted: { text: I.alreadyAccepted, ok: true },
  not_sent: { text: I.notSent, ok: false },
  failed: { text: I.notSent, ok: false },
  forbidden: { text: I.notSent, ok: false },
  session_ended: { text: I.notSent, ok: false },
};

export function TenantInvitationPanel({ state, busy, onResend, link }: TenantInvitationPanelProps) {
  const note = NOTE[state.kind];
  const [copy, setCopy] = useState<'idle' | 'ok' | 'failed'>('idle');
  const copyLink = async (text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopy('ok');
    } catch {
      setCopy('failed');
    }
  };
  return (
    <div className="card" data-testid="invitation-card">
      <div className="card-body">
        <h2>{I.title}</h2>
        <p className="help">{I.help}</p>
        <Button variant="outline" busy={busy} onClick={onResend}>
          {I.button}
        </Button>
        {note ? (
          <div className={note.ok ? 'help' : 'alert danger'} role={note.ok ? 'status' : 'alert'} data-testid="invitation-note">
            {note.text}
          </div>
        ) : null}
        {link ? (
          <div style={{ marginTop: 16 }} data-testid="invitation-link-block">
            <p className="help">{I.linkHelp}</p>
            <Button variant="outline" busy={link.busy} onClick={() => { setCopy('idle'); link.onMake(); }}>
              {I.linkButton}
            </Button>
            {link.state.kind === 'made' ? (
              <div style={{ marginTop: 8 }}>
                <Input label={I.linkLabel} readOnly value={link.state.link} data-testid="invitation-link" onFocus={(e) => e.currentTarget.select()} />
                <Button variant="text" onClick={() => void copyLink((link.state as { link: string }).link)}>
                  {I.copy}
                </Button>{' '}
                <Button variant="text" onClick={() => { setCopy('idle'); link.onHide(); }}>
                  {I.hide}
                </Button>
                {copy !== 'idle' ? <span className="help" role="status" data-testid="invitation-copy-note">{copy === 'ok' ? I.copied : I.copyFailed}</span> : null}
              </div>
            ) : null}
            {link.state.kind === 'already_accepted' ? <div className="help" role="status" data-testid="invitation-link-note">{I.alreadyAccepted}</div> : null}
            {link.state.kind === 'failed' ? <div className="alert danger" role="alert" data-testid="invitation-link-note">{I.linkFailed}</div> : null}
          </div>
        ) : null}
      </div>
    </div>
  );
}

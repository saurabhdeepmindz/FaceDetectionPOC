/**
 * @file     src/features/tenants/components/TenantKeepPanel/TenantKeepPanel.tsx
 * @module   Tenant administration
 * @description
 *   The card that shows and sets the keep period of one tenant.
 *   In plain words: everyone on the platform sees the months and the keep date; only a Super Administrator can change them; the server checks again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-014
 * @subtask  ST-PLT01-014-FE-01
 * @contract C-PLT01-14
 * @owasp    A01
 */
import { useState } from 'react';

import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { KEEP_RANGE, TENANT_KEEP_TEXT as K } from '../../constants/tenant.constants';
import type { KeepNote } from '../../hooks/useTenantKeep';

export interface TenantKeepPanelProps {
  months: number;
  canChange: boolean;
  note: KeepNote | null;
  onSave: (months: number) => void;
}

export function TenantKeepPanel({ months, canChange, note, onSave }: TenantKeepPanelProps) {
  const [text, setText] = useState(String(months));
  const [shown, setShown] = useState(false);
  const value = text.trim() === '' ? NaN : Number(text);
  const valid = Number.isInteger(value) && value >= KEEP_RANGE[0] && value <= KEEP_RANGE[1];
  const submit = () => {
    setShown(true);
    if (valid) onSave(value);
  };
  return (
    <div className="card" data-testid="keep-card">
      <div className="card-body">
        <h2>{K.title}</h2>
        <p className="help">{K.help}</p>
        <Input label={K.months} inputMode="numeric" value={text} disabled={!canChange} error={shown && !valid ? K.range : undefined} onChange={(e) => setText(e.target.value)} />
        {canChange ? (
          <Button busy={note?.kind === 'busy'} onClick={submit}>
            {note?.kind === 'busy' ? K.saving : K.save}
          </Button>
        ) : null}
        {note?.kind === 'ok' ? (
          <div className="help" role="status" data-testid="keep-note">
            {K.saved}
          </div>
        ) : null}
        {note?.kind === 'error' ? (
          <div className="alert danger" role="alert" data-testid="keep-note">
            {K.errors[note.error] ?? K.errors.failed}
          </div>
        ) : null}
      </div>
    </div>
  );
}

/**
 * @file     src/features/authsettings/components/AuthSettingsPage/AuthSettingsPage.tsx
 * @module   Sign-in settings
 * @description
 *   The Sign-in Settings screen.
 *   In plain words: the lock limit and the idle minutes with their ranges; a Super Administrator changes and saves them, Support reads.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-04
 * @contract C-LGN01-05
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { AUTH_SETTINGS_TEXT as T } from '../../constants/authsettings.constants';
import type { SaveNote, SettingsState } from '../../hooks/useAuthSettings';
import type { AuthSetting } from '../../types/authsettings.types';

export interface AuthSettingsPageProps {
  state: SettingsState;
  note: SaveNote;
  busy: boolean;
  onSave: (values: Record<string, number>) => Promise<boolean>;
  onRetry: () => void;
}

const inRange = (s: AuthSetting, text: string): boolean => /^\d{1,3}$/.test(text.trim()) && Number(text) >= s.min && Number(text) <= s.max;

/**
 * @class AuthSettingsPage
 * @story US-LGN01-005
 * @subtask ST-LGN01-005-FE-04
 * @contract C-LGN01-05
 * @owasp A01 A03
 * In plain words: the server decides who may change; the page hides the button from a Support person and checks the ranges before it asks.
 */
export function AuthSettingsPage({ state, note, busy, onSave, onRetry }: AuthSettingsPageProps) {
  const ready = state.kind === 'ready' ? state.data : null;
  const [draft, setDraft] = useState<Record<string, string>>({});
  const [bad, setBad] = useState<Record<string, boolean>>({});
  const text = (s: AuthSetting) => draft[s.name] ?? String(s.value);

  const submit = () => {
    if (!ready) return;
    const wrong: Record<string, boolean> = {};
    const changed: Record<string, number> = {};
    for (const s of ready.items) {
      if (!inRange(s, text(s))) wrong[s.name] = true;
      else if (Number(text(s)) !== s.value) changed[s.name] = Number(text(s));
    }
    setBad(wrong);
    if (Object.keys(wrong).length > 0 || Object.keys(changed).length === 0) return;
    void onSave(changed).then((ok) => {
      if (ok) setDraft({});
    });
  };

  return (
    <section data-testid="auth-settings-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {state.kind === 'loading' ? <p data-testid="auth-settings-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="auth-settings-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="auth-settings-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {ready?.read_only ? <Alert kind="info" testId="auth-settings-readonly">{T.readOnly}</Alert> : null}
      {note.kind === 'saved' ? <Alert kind="success" testId="auth-settings-saved">{note.changed > 0 ? T.saved : T.unchanged}</Alert> : null}
      {note.kind === 'error' ? <Alert kind="danger" testId="auth-settings-error">{T.refused[note.error] ?? T.refused.failed}</Alert> : null}
      {ready ? (
        <form
          data-testid="auth-settings-form"
          onSubmit={(e) => {
            e.preventDefault();
            submit();
          }}
        >
          {ready.items.map((s) => (
            <Input
              key={s.name}
              label={s.label}
              help={T.rangeHelp(s.min, s.max, s.default)}
              value={text(s)}
              maxLength={3}
              inputMode="numeric"
              disabled={ready.read_only}
              error={bad[s.name] ? T.bad(s.min, s.max) : undefined}
              onChange={(e) => setDraft({ ...draft, [s.name]: e.target.value })}
              data-testid={`auth-setting-${s.name}`}
            />
          ))}
          {ready.read_only ? null : (
            <>
              <Button type="submit" variant="primary" disabled={busy} busy={busy}>
                {busy ? T.saving : T.save}
              </Button>{' '}
              <Button
                variant="outline"
                disabled={busy}
                onClick={() => {
                  setBad({});
                  setDraft(Object.fromEntries(ready.items.map((s) => [s.name, String(s.default)])));
                }}
              >
                {T.reset}
              </Button>
            </>
          )}
        </form>
      ) : null}
    </section>
  );
}

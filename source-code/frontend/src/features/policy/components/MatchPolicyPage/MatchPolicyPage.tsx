/**
 * @file     src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx
 * @module   Match policy
 * @description
 *   The Match Strictness and Policy page.
 *   In plain words: four values with their allowed ranges, Save changes and Cancel; the figures and ranges are the server's.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005, US-TEN06-006, US-TEN06-007, US-TEN06-008, US-TEN06-009, US-TEN06-010
 * @subtask  ST-TEN06-005-FE-04
 * @contract C-TEN06-01, C-TEN06-02
 */
import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { POLICY_TEXT as T } from '../../constants/policy.constants';
import type { Draft, PolicyState, SaveNote } from '../../hooks/usePolicy';
import { FIELDS, PHOTO_FIELDS } from '../../types/policy.types';
import type { PolicyField, PolicyView } from '../../types/policy.types';

export interface MatchPolicyPageProps {
  state: PolicyState;
  draft: Draft | null;
  errors: Record<PolicyField, string | null> | null;
  changed: boolean;
  valid: boolean;
  note: SaveNote | null;
  reason: string;
  onReason: (text: string) => void;
  onEdit: (field: PolicyField, text: string) => void;
  onPreset: () => void;
  onSave: () => void;
  onCancel: () => void;
  onRetry: () => void;
}

const MATCH_FIELDS = FIELDS.filter((f) => !(PHOTO_FIELDS as readonly string[]).includes(f));
const SLIDERS: ReadonlySet<PolicyField> = new Set<PolicyField>(['match_threshold', 'liveness_threshold']);

function Field({ field, view, text, error, onEdit }: { field: PolicyField; view: PolicyView; text: string; error: string | null; onEdit: (f: PolicyField, t: string) => void }) {
  const waiting = view.waiting?.[field];
  const meta = T.fields[field];
  const { min, max } = view.ranges[field];
  const id = `policy-${field}`;
  return (
    <div className="card" data-testid={`policy-field-${field}`}>
      <div className="card-body">
        <label htmlFor={id}>{meta.label}</label>{' '}
        {SLIDERS.has(field) ? <input type="range" aria-label={T.slider(meta.label)} min={min} max={max} step={meta.step} value={Number.isFinite(Number(text)) && text.trim() !== '' ? Number(text) : min} onChange={(e) => onEdit(field, e.target.value)} /> : null}{' '}
        <input id={id} type="number" inputMode="decimal" min={min} max={max} step={meta.step} value={text} aria-invalid={error ? true : undefined} aria-describedby={`${id}-help`} onChange={(e) => onEdit(field, e.target.value)} />
        <p className="help" id={`${id}-help`}>
          {meta.help} {T.range(min, max)}
        </p>
        {waiting ? <div className="help" role="status" data-testid={`policy-waiting-${field}`}>{T.waitingNote(waiting.value)}</div> : null}
        {error ? <div className="alert danger" role="alert" data-testid={`policy-error-${field}`}>{error}</div> : null}
      </div>
    </div>
  );
}

/**
 * @class MatchPolicyPage
 * @story US-TEN06-005, US-TEN06-006, US-TEN06-007, US-TEN06-008, US-TEN06-009, US-TEN06-010
 * @subtask ST-TEN06-005-FE-04
 * @contract C-TEN06-01, C-TEN06-02
 * @owasp A01 A03
 * In plain words: the browser checks the same ranges as a convenience; the server decides; text from the server is shown as text.
 */
export function MatchPolicyPage({ state, draft, errors, changed, valid, note, reason, onReason, onEdit, onPreset, onSave, onCancel, onRetry }: MatchPolicyPageProps) {
  const saving = note?.kind === 'saving';
  return (
    <section data-testid="policy-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {state.kind === 'loading' ? <p data-testid="policy-loading">{T.loading}</p> : null}
      {state.kind === 'forbidden' ? <Alert kind="danger" testId="policy-forbidden">{T.forbidden}</Alert> : null}
      {state.kind === 'failed' ? (
        <Alert kind="danger" testId="policy-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={onRetry}>
            {T.retry}
          </Button>
        </Alert>
      ) : null}
      {state.kind === 'ready' && draft && errors ? (
        <form
          data-testid="policy-form"
          onSubmit={(e) => {
            e.preventDefault();
            onSave();
          }}
        >
          <p className="help" data-testid="policy-status">
            {state.view.is_default || !state.view.last_change ? T.defaultsInUse : T.lastChange(T.clock(state.view.last_change.at))}
          </p>
          <h2>{T.groupMatch}</h2>
          {MATCH_FIELDS.map((f) => (
            <Field key={f} field={f} view={state.view} text={draft[f]} error={errors[f]} onEdit={onEdit} />
          ))}
          <section data-testid="policy-group-photo" aria-labelledby="policy-photo-heading">
            <h2 id="policy-photo-heading">{T.groupPhoto}</h2>
            <p className="help">{T.groupPhotoHelp}</p>
            <p>
              <Button variant="outline" disabled={saving} onClick={onPreset}>
                {T.presetButton}
              </Button>
            </p>
            <p className="help" data-testid="policy-preset-note">{T.presetNote}</p>
            {PHOTO_FIELDS.map((f) => (
              <Field key={f} field={f} view={state.view} text={draft[f]} error={errors[f]} onEdit={onEdit} />
            ))}
          </section>
          <div className="card">
            <div className="card-body">
              <label htmlFor="policy-reason">{T.reasonLabel}</label>
              <textarea id="policy-reason" data-testid="policy-reason" rows={3} maxLength={300} value={reason} aria-describedby="policy-reason-help" onChange={(e) => onReason(e.target.value)} />
              <p className="help" id="policy-reason-help">{T.reasonHelp}</p>
            </div>
          </div>
          <p className="help">{T.record}</p>
          {note?.kind === 'saved' ? <Alert kind="success" testId="policy-note">{T.saved(note.changed.map((c) => T.fields[c as PolicyField]?.label ?? c))}</Alert> : null}
          {note?.kind === 'error' ? <div className="alert danger" role="alert" data-testid="policy-note">{T.saveErrors[note.error] ?? T.saveErrors.failed}</div> : null}
          {!changed && note?.kind !== 'saved' ? <p className="help" data-testid="policy-unchanged">{T.noChange}</p> : null}
          <Button type="submit" variant="primary" busy={saving} disabled={saving || !changed || !valid}>
            {saving ? T.saving : T.save}
          </Button>{' '}
          <Button variant="outline" disabled={saving || !changed} onClick={onCancel}>
            {T.cancel}
          </Button>
        </form>
      ) : null}
    </section>
  );
}

/**
 * @file     src/features/policy/hooks/usePolicy.ts
 * @module   Match policy
 * @description
 *   usePolicy: the saved values, the values being typed and the save.
 *   In plain words: reads the policy once, keeps what is typed as text, checks it against the server's ranges, and saves one change at a time.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005, US-TEN06-006, US-TEN06-007, US-TEN06-008, US-TEN06-009, US-TEN06-010
 * @subtask  ST-TEN06-005-FE-03
 * @contract C-TEN06-01, C-TEN06-02
 */
import { useCallback, useEffect, useMemo, useRef, useState } from 'react';

import { POLICY_TEXT as T } from '../constants/policy.constants';
import { policyService } from '../services/policy.service';
import type { PolicyService } from '../services/policy.service';
import { PHONE_PHOTO_PRESET } from '../constants/policy.constants';
import { FIELDS, WHOLE_FIELDS } from '../types/policy.types';
import type { PolicyField, PolicyValues, PolicyView } from '../types/policy.types';

export type PolicyState = { kind: 'loading' } | { kind: 'ready'; view: PolicyView } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type SaveNote = { kind: 'saving' } | { kind: 'saved'; changed: string[] } | { kind: 'error'; error: string };
export const REASON_LENGTH = { min: 3, max: 300 } as const;
export type Draft = Record<PolicyField, string>;

type Service = Pick<PolicyService, 'read' | 'request'>;

const asDraft = (v: PolicyValues): Draft => Object.fromEntries(FIELDS.map((f) => [f, String(v[f])])) as Draft;

/** The message under a field, or null when the typed text is a good value inside the range. */
export function fieldError(field: PolicyField, text: string, view: PolicyView): string | null {
  if (text.trim() === '' || !Number.isFinite(Number(text))) return T.notNumber;
  const n = Number(text);
  if (WHOLE_FIELDS.has(field) && !Number.isInteger(n)) return T.whole;
  const { min, max } = view.ranges[field];
  return n < min || n > max ? T.outside(min, max) : null;
}

/**
 * @class usePolicy
 * @story US-TEN06-005, US-TEN06-007, US-TEN06-008, US-TEN06-010
 * @subtask ST-TEN06-005-FE-03
 * @contract C-TEN06-01, C-TEN06-02
 * @owasp A01
 * In plain words: `edit` types a value, `preset` fills the form with the phone-photo values, `cancel` goes back to the values in force, `save` asks the platform administrator for each changed value (with the reason) when the values are good; nothing changes until it is approved.
 */
export function usePolicy(service: Service = policyService) {
  const [state, setState] = useState<PolicyState>({ kind: 'loading' });
  const [draft, setDraft] = useState<Draft | null>(null);
  const [note, setNote] = useState<SaveNote | null>(null);
  const [reason, setReasonText] = useState('');
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    service
      .read()
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') {
          setState({ kind: 'ready', view: r.view });
          setDraft(asDraft(r.view.policy));
        } else setState({ kind: r.kind === 'forbidden' || r.kind === 'session_ended' ? r.kind : 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, attempt]);

  const view = state.kind === 'ready' ? state.view : null;
  const errors = useMemo(() => (view && draft ? (Object.fromEntries(FIELDS.map((f) => [f, fieldError(f, draft[f], view)])) as Record<PolicyField, string | null>) : null), [view, draft]);
  const changed = useMemo(() => (view && draft ? FIELDS.some((f) => Number(draft[f]) !== view.policy[f] || draft[f].trim() === '') : false), [view, draft]);
  const reasonOk = reason.trim().length >= REASON_LENGTH.min && reason.trim().length <= REASON_LENGTH.max;
  const valid = errors !== null && FIELDS.every((f) => errors[f] === null) && reasonOk;
  const setReason = useCallback((text: string) => {
    setNote(null);
    setReasonText(text);
  }, []);

  const edit = useCallback((field: PolicyField, text: string) => {
    setNote(null);
    setDraft((d) => (d ? { ...d, [field]: text } : d));
  }, []);
  const cancel = useCallback(() => {
    setNote(null);
    setReasonText('');
    if (view) setDraft(asDraft(view.policy));
  }, [view]);
  const retry = useCallback(() => setAttempt((n) => n + 1), []);
  /** R133: fills the whole form with the preset values; nothing is sent until the Administrator asks. */
  const preset = useCallback(() => {
    setNote(null);
    setDraft(asDraft(PHONE_PHOTO_PRESET));
  }, []);

  const save = useCallback(async (): Promise<void> => {
    if (busy.current || !view || !draft || !valid || !changed) return;
    busy.current = true;
    setNote({ kind: 'saving' });
    try {
      const changes: Partial<PolicyValues> = {};
      for (const f of FIELDS) if (Number(draft[f]) !== view.policy[f]) changes[f] = Number(draft[f]);
      const r = await service.request(changes, reason);
      if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
      else {
        // What was asked is read back: the waiting changes show on the page and the typed values return to the values in force.
        if (r.kind === 'ok') {
          setReasonText('');
          setNote({ kind: 'saved', changed: r.asked });
        } else setNote({ kind: 'error', error: r.kind });
        if (r.kind === 'ok' || r.asked.length > 0 || r.kind === 'invalid' || r.kind === 'conflict') setAttempt((n) => n + 1);
      }
    } catch {
      setNote({ kind: 'error', error: 'failed' });
    } finally {
      busy.current = false;
    }
  }, [service, view, draft, valid, changed, reason]);

  return { state, draft, errors, changed, valid, note, reason, setReason, edit, preset, cancel, save, retry };
}

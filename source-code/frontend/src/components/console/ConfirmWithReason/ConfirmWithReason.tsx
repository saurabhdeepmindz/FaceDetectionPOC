/**
 * @file     src/components/console/ConfirmWithReason/ConfirmWithReason.tsx
 * @module   Front-end shared pieces
 * @description
 *   A dialog that asks for a reason before a restricted action: the reason is required, the button is off while the call runs (no double submit) and one Idempotency-Key is made for each open dialog.
 *   In plain words: no reason, no action; one click, one call; a second try after a failure reuses the same key.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/console/ConfirmWithReason/ConfirmWithReason.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-010
 * @subtask  ST-SEC01-010-FE-01
 */
'use client';

import { useId, useRef, useState } from 'react';

import { ApiError } from '../../../lib/api-error';
import { SafeText } from '../../ui/SafeText';

export const REASON_MAX = 500;

export interface ConfirmWithReasonProps {
  /** What is being confirmed, for example "Remove this user". */
  title: string;
  confirmLabel?: string;
  /** Called with the trimmed reason and this dialog's Idempotency-Key. A rejected promise keeps the dialog open. */
  onConfirm: (reason: string, idempotencyKey: string) => Promise<void>;
  onCancel: () => void;
}

type Failure = { message: string; hint: string } | null;

function failureOf(error: unknown): Failure {
  if (error instanceof ApiError) return { message: error.message, hint: error.hint };
  return { message: 'The action did not complete.', hint: 'Try again.' };
}

/**
 * @class ConfirmWithReason
 * @story US-SEC01-010
 * @subtask ST-SEC01-010-FE-01
 * In plain words: asks for a reason (1 to 500 characters), sends it once with this dialog's key, shows the message and hint
 * of a failure and lets the person try again with the same key.
 */
export function ConfirmWithReason({ title, confirmLabel = 'Confirm', onConfirm, onCancel }: ConfirmWithReasonProps) {
  const [reason, setReason] = useState('');
  const [sending, setSending] = useState(false);
  const [failure, setFailure] = useState<Failure>(null);
  const key = useRef<string>(crypto.randomUUID());
  const busy = useRef(false);
  const titleId = useId();
  const clean = reason.trim();

  const submit = async () => {
    if (clean === '' || busy.current) return;
    busy.current = true;
    setSending(true);
    setFailure(null);
    try {
      await onConfirm(clean, key.current);
    } catch (error) {
      setFailure(failureOf(error));
    } finally {
      busy.current = false;
      setSending(false);
    }
  };

  return (
    <div role="dialog" aria-modal="true" aria-labelledby={titleId} data-testid="confirm-with-reason">
      <h2 id={titleId}>
        <SafeText value={title} max={120} />
      </h2>
      <label>
        Reason (required)
        <textarea
          data-testid="confirm-reason"
          value={reason}
          maxLength={REASON_MAX}
          required
          disabled={sending}
          onChange={(event) => setReason(event.target.value)}
        />
      </label>
      {failure !== null && (
        <p role="alert" data-testid="confirm-error">
          <SafeText value={failure.message} max={300} /> <SafeText value={failure.hint} max={300} />
        </p>
      )}
      <button type="button" data-testid="confirm-submit" disabled={clean === '' || sending} onClick={submit}>
        {sending ? 'Working…' : confirmLabel}
      </button>
      <button type="button" data-testid="confirm-cancel" disabled={sending} onClick={onCancel}>
        Cancel
      </button>
    </div>
  );
}

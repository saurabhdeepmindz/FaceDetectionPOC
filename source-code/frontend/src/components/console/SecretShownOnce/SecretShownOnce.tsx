/**
 * @file     src/components/console/SecretShownOnce/SecretShownOnce.tsx
 * @module   Front-end shared pieces
 * @description
 *   Shows a new secret (an API key) once, in a dialog with a copy button. When the dialog is closed, or the
 *   component goes away, the value is dropped from state. It is never written to storage, a cookie or a URL.
 *   In plain words: the secret is shown one time; after closing it is gone from the page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/components/console/SecretShownOnce/SecretShownOnce.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-013
 * @subtask  ST-SEC01-013-FE-01
 */
'use client';

import { useEffect, useId, useState } from 'react';

import { SafeText } from '../../ui/SafeText';

export interface SecretShownOnceProps {
  /** The secret to show. The parent should unmount this component when it has no secret to show. */
  secret: string;
  /** What the secret is called in the text, for example "API key". */
  label?: string;
  /** Called once, when the person closes the dialog (after the value was dropped). */
  onClose: () => void;
}

type CopyState = 'idle' | 'copied' | 'failed';

const COPY_TEXT: Record<CopyState, string> = {
  idle: '',
  copied: 'Copied to the clipboard.',
  failed: 'Copy did not work. Select the text and copy it by hand.',
};

/**
 * @class SecretShownOnce
 * @story US-SEC01-013
 * @subtask ST-SEC01-013-FE-01
 * In plain words: shows the value once with a copy button; `onClose` drops it from state, never to storage.
 */
export function SecretShownOnce({ secret, label = 'API key', onClose }: SecretShownOnceProps) {
  const [value, setValue] = useState<string | null>(secret);
  const [copy, setCopy] = useState<CopyState>('idle');
  const titleId = useId();

  // Whatever way the component goes away, the value does not stay in state.
  useEffect(() => () => setValue(null), []);

  if (value === null) return null;

  const copyNow = async () => {
    try {
      await navigator.clipboard.writeText(value);
      setCopy('copied');
    } catch {
      setCopy('failed');
    }
  };

  const close = () => {
    setValue(null);
    setCopy('idle');
    onClose();
  };

  return (
    <div role="dialog" aria-modal="true" aria-labelledby={titleId} data-testid="secret-shown-once">
      <h2 id={titleId}>
        Copy the <SafeText value={label} max={40} /> now
      </h2>
      <p>This is the only time it is shown. It cannot be shown again; if it is lost, make a new one.</p>
      <output data-testid="secret-value" style={{ display: 'block', overflowWrap: 'anywhere', userSelect: 'all' }}>
        <SafeText value={value} />
      </output>
      <button type="button" data-testid="secret-copy" onClick={copyNow}>
        Copy
      </button>
      <span role="status" aria-live="polite" data-testid="secret-copy-status">
        {COPY_TEXT[copy]}
      </span>
      <button type="button" data-testid="secret-close" onClick={close}>
        I have copied it
      </button>
    </div>
  );
}

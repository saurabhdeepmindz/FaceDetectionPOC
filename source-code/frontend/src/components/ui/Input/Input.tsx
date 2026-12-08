/**
 * @file     src/components/ui/Input/Input.tsx
 * @module   Shared ui
 * @description
 *   Input: a labelled field with its error and help text.
 *   In plain words: the label belongs to the field, an error is announced, and the value is shown as typed (never run as markup).
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/components/ui/Input/Input.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-07
 */
import { useId } from 'react';
import type { InputHTMLAttributes } from 'react';

export interface InputProps extends Omit<InputHTMLAttributes<HTMLInputElement>, 'className' | 'id'> {
  label: string;
  /** The text of the error; an empty or missing value means the field is fine. */
  error?: string;
  help?: string;
}

/**
 * @class Input
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-07
 * In plain words: `field` block with a label, the `input`, an `err` line (role alert) and a `help` line; the error and help are tied to the input for assistive tools.
 */
export function Input({ label, error, help, required, ...rest }: InputProps) {
  const id = useId();
  const errorId = `${id}-err`;
  const helpId = `${id}-help`;
  const described = [error ? errorId : '', help ? helpId : ''].filter(Boolean).join(' ') || undefined;
  return (
    <div className={error ? 'field invalid' : 'field'}>
      <label htmlFor={id}>
        {label}
        {required ? <span className="req">*</span> : null}
      </label>
      <input {...rest} id={id} className="input" required={required} aria-invalid={error ? true : undefined} aria-describedby={described} />
      {error ? (
        <span id={errorId} className="err" role="alert">
          {error}
        </span>
      ) : null}
      {help ? (
        <span id={helpId} className="help">
          {help}
        </span>
      ) : null}
    </div>
  );
}

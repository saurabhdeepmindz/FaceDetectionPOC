/**
 * @file     src/components/ui/Select/Select.tsx
 * @module   Tenant administration
 * @description
 *   Select: render.
 *   In plain words: the `field` block of the high-fidelity pages with a label, a `select`, an `err` line and a `help` line.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/components/ui/Select/Select.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-06
 */
import { useId } from 'react';
import type { SelectHTMLAttributes } from 'react';

export interface SelectOption {
  value: string;
  label: string;
}

export interface SelectProps extends Omit<SelectHTMLAttributes<HTMLSelectElement>, 'className' | 'id' | 'onChange' | 'value'> {
  label: string;
  value: string;
  options: readonly SelectOption[];
  onChange: (value: string) => void;
  /** The text of the error; an empty or missing value means the field is fine. */
  error?: string;
  help?: string;
}

/**
 * @class Select
 * @story US-PLT01-010
 * @subtask ST-PLT01-010-FE-06
 * In plain words: gives the chosen value (a text) to `onChange`; the error and help are tied to the select for assistive tools; options are plain text.
 */
export function Select({ label, value, options, onChange, error, help, required, ...rest }: SelectProps) {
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
      <select {...rest} id={id} className="select" value={value} required={required} aria-invalid={error ? true : undefined} aria-describedby={described} onChange={(e) => onChange(e.target.value)}>
        {options.map((o) => (
          <option key={o.value} value={o.value}>
            {o.label}
          </option>
        ))}
      </select>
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

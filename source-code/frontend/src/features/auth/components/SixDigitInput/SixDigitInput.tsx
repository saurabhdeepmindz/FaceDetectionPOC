/**
 * @file     src/features/auth/components/SixDigitInput/SixDigitInput.tsx
 * @module   Sign-in
 * @description
 *   Administrator enters the six-digit code and signs in.
 *   In plain words: the one field for a six-digit code, used by the code step and the second-factor set-up: it keeps digits only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/components/SixDigitInput/SixDigitInput.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-016
 * @subtask  ST-LGN01-016-FE-02
 */
import { Input } from '../../../../components/ui/Input';

export interface SixDigitInputProps {
  label: string;
  value: string;
  onChange: (digits: string) => void;
  error?: string;
  help?: string;
}

/** The digits of a typed or pasted value, six at most. */
export function digitsOnly(raw: string): string {
  return raw.replace(/\D/g, '').slice(0, 6);
}

/**
 * @class SixDigitInput
 * @story US-LGN01-016
 * @subtask ST-LGN01-016-FE-02
 * In plain words: `render` shows a numeric field that a phone fills from the authenticator app; `onChange` gives the caller digits only, six at most.
 */
export function SixDigitInput({ label, value, onChange, error, help }: SixDigitInputProps) {
  return (
    <Input
      label={label}
      required
      inputMode="numeric"
      autoComplete="one-time-code"
      maxLength={6}
      value={value}
      onChange={(e) => onChange(digitsOnly(e.target.value))}
      error={error}
      help={help}
    />
  );
}

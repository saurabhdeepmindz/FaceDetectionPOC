/**
 * @file     src/components/ui/Button/Button.tsx
 * @module   Shared ui
 * @description
 *   Button: the button of the high-fidelity pages (classes of hf-ui.css).
 *   In plain words: one look for every button; a button never submits a form unless it is told to; while busy it cannot be pressed twice.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/components/ui/Button/Button.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-06
 */
import type { ButtonHTMLAttributes, ReactNode } from 'react';

export type ButtonVariant = 'primary' | 'outline' | 'neutral' | 'text' | 'danger' | 'danger-outline';

export interface ButtonProps extends Omit<ButtonHTMLAttributes<HTMLButtonElement>, 'className'> {
  variant?: ButtonVariant;
  small?: boolean;
  full?: boolean;
  /** True while a call is running: the button is off and says so to assistive tools. */
  busy?: boolean;
  children: ReactNode;
}

/**
 * @class Button
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-06
 * In plain words: `btn btn-<variant>` with the optional `sm` and `full` classes; type is `button` unless set.
 */
export function Button({ variant = 'primary', small = false, full = false, busy = false, type = 'button', disabled, children, ...rest }: ButtonProps) {
  const classes = ['btn', `btn-${variant}`, small ? 'sm' : '', full ? 'full' : ''].filter(Boolean).join(' ');
  return (
    <button {...rest} type={type} className={classes} disabled={disabled || busy} aria-busy={busy || undefined}>
      {children}
    </button>
  );
}

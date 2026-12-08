/**
 * @file     src/components/ui/Alert/Alert.tsx
 * @module   Shared ui
 * @description
 *   Alert: a message box (info, warning, danger, success).
 *   In plain words: a danger or warning message is announced at once; the others are announced politely.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/components/ui/Alert/Alert.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-09
 */
import type { ReactNode } from 'react';

export type AlertKind = 'info' | 'warning' | 'danger' | 'success';

export interface AlertProps {
  kind?: AlertKind;
  title?: string;
  children?: ReactNode;
  testId?: string;
}

/**
 * @class Alert
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-09
 * In plain words: `alert <kind>`; role `alert` for danger and warning, role `status` for info and success.
 */
export function Alert({ kind = 'info', title, children, testId }: AlertProps) {
  const urgent = kind === 'danger' || kind === 'warning';
  return (
    <div className={`alert ${kind}`} role={urgent ? 'alert' : 'status'} data-testid={testId}>
      <div>
        {title ? <b>{title}</b> : null}
        {children}
      </div>
    </div>
  );
}

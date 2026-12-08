/**
 * @file     src/components/ui/Card/Card.tsx
 * @module   Shared ui
 * @description
 *   Card: the box of the high-fidelity pages.
 *   In plain words: a section with a body, and an optional footer.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/components/ui/Card/Card.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-015
 * @subtask  ST-LGN01-015-FE-08
 */
import type { ReactNode } from 'react';

export interface CardProps {
  children: ReactNode;
  footer?: ReactNode;
  testId?: string;
}

/**
 * @class Card
 * @story US-LGN01-015
 * @subtask ST-LGN01-015-FE-08
 * In plain words: `card` with a `card-body` and, when given, a `card-foot`.
 */
export function Card({ children, footer, testId }: CardProps) {
  return (
    <section className="card" data-testid={testId}>
      <div className="card-body">{children}</div>
      {footer ? <div className="card-foot">{footer}</div> : null}
    </section>
  );
}

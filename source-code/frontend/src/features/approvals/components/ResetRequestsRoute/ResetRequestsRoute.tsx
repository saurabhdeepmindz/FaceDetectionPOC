/**
 * @file     src/features/approvals/components/ResetRequestsRoute/ResetRequestsRoute.tsx
 * @module   Approvals
 * @description
 *   Joins the reset requests page to its calls.
 *   In plain words: `ResetRequestsRoute` loads the list, approves on a click and sends an ended session to the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-07
 * @contract C-LGN01-11
 */
import { useEffect } from 'react';

import { useOpenRequests } from '../../hooks/useOpenRequests';
import type { ResetRequestsService } from '../../services/resetRequests.service';
import { ResetRequestsPage } from '../ResetRequestsPage';

export interface ResetRequestsRouteProps {
  onSessionEnded: () => void;
  service?: Pick<ResetRequestsService, 'list' | 'approve' | 'unlock'>;
}

/**
 * @class ResetRequestsRoute
 * @story US-LGN01-011
 * @subtask ST-LGN01-011-FE-07
 * @contract C-LGN01-11
 * In plain words: the page and the hook together; a session that ended (at the load or at a click) opens the Session ended page.
 */
export function ResetRequestsRoute({ onSessionEnded, service }: ResetRequestsRouteProps) {
  const { list, rows, unlocks, approve, unlock, reload } = useOpenRequests(service);
  useEffect(() => {
    if (list.kind === 'session_ended') onSessionEnded();
  }, [list.kind, onSessionEnded]);
  return <ResetRequestsPage list={list} rows={rows} unlocks={unlocks} onApprove={(id) => void approve(id)} onUnlock={(id) => void unlock(id)} onRetry={() => void reload()} />;
}

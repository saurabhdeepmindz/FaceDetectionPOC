/**
 * @file     src/features/parameters/components/ApprovalsRoute/ApprovalsRoute.tsx
 * @module   Tenant parameters
 * @description
 *   Connects the Parameter Approvals screen to its data.
 *   In plain words: reads and decides through the hook and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-006
 * @subtask  ST-PLT05-006-FE-03
 * @contract C-PLT05-05
 */
import { useEffect } from 'react';

import { useApprovals } from '../../hooks/useApprovals';
import type { ParametersService } from '../../services/parameters.service';
import { ApprovalsPage } from '../ApprovalsPage';

export interface ApprovalsRouteProps {
  onSessionEnded: () => void;
  service?: Pick<ParametersService, 'queue' | 'approve' | 'reject'>;
}

/**
 * @class ApprovalsRoute
 * @story US-PLT05-006
 * @subtask ST-PLT05-006-FE-03
 * @contract C-PLT05-05
 */
export function ApprovalsRoute({ onSessionEnded, service }: ApprovalsRouteProps) {
  const a = useApprovals(service);
  useEffect(() => {
    if (a.state.kind === 'session_ended') onSessionEnded();
  }, [a.state.kind, onSessionEnded]);
  return <ApprovalsPage filter={a.filter} state={a.state} rows={a.rows} onChoose={a.choose} onDecide={(id, how, text) => void a.decide(id, how, text)} onRetry={a.retry} />;
}

/**
 * @file     src/features/actionlog/components/ActionLogRoute/ActionLogRoute.tsx
 * @module   Platform action log
 * @description
 *   Connects the Action Log screen to its data.
 *   In plain words: reads through the hook and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT04-007
 * @subtask  ST-PLT04-007-FE-05
 * @contract C-PLT04-07
 */
import { useEffect } from 'react';

import { useActionLog } from '../../hooks/useActionLog';
import type { ActionLogService } from '../../services/actionlog.service';
import { ActionLogPage } from '../ActionLogPage';

export interface ActionLogRouteProps {
  isSupport: boolean;
  onSessionEnded: () => void;
  service?: Pick<ActionLogService, 'read'>;
}

/**
 * @class ActionLogRoute
 * @story US-PLT04-007
 * @subtask ST-PLT04-007-FE-05
 * @contract C-PLT04-07
 */
export function ActionLogRoute({ isSupport, onSessionEnded, service }: ActionLogRouteProps) {
  const a = useActionLog(service);
  useEffect(() => {
    if (a.state.kind === 'session_ended') onSessionEnded();
  }, [a.state.kind, onSessionEnded]);
  return <ActionLogPage state={a.state} isSupport={isSupport} onApply={a.apply} onMore={() => void a.more()} onRetry={a.retry} />;
}

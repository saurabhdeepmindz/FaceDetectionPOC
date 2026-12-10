/**
 * @file     src/features/parameters/components/ParametersRoute/ParametersRoute.tsx
 * @module   Tenant parameters
 * @description
 *   Connects the Parameters screen to its data.
 *   In plain words: reads and sends through the hook and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-003
 * @subtask  ST-PLT05-003-FE-05
 * @contract C-PLT05-03
 */
import { useEffect } from 'react';

import { useParameters } from '../../hooks/useParameters';
import type { ParametersService } from '../../services/parameters.service';
import { ParametersPage } from '../ParametersPage';

export interface ParametersRouteProps {
  onSessionEnded: () => void;
  service?: Pick<ParametersService, 'list' | 'ask' | 'withdraw' | 'dismiss'>;
}

/**
 * @class ParametersRoute
 * @story US-PLT05-003
 * @subtask ST-PLT05-003-FE-05
 * @contract C-PLT05-03
 */
export function ParametersRoute({ onSessionEnded, service }: ParametersRouteProps) {
  const p = useParameters(service);
  useEffect(() => {
    if (p.state.kind === 'session_ended') onSessionEnded();
  }, [p.state.kind, onSessionEnded]);
  return <ParametersPage state={p.state} note={p.note} onAsk={p.ask} onWithdraw={(k, id) => void p.withdraw(k, id)} onDismiss={(id) => void p.dismiss(id)} onRetry={p.retry} />;
}

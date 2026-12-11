/**
 * @file     src/features/monitoring/components/PlatformDashboardRoute/PlatformDashboardRoute.tsx
 * @module   Platform dashboard
 * @description
 *   The route of the platform dashboard.
 *   In plain words: loads the dashboard, shows it, and hands an ended session to the page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-02
 * @contract C-PLT03-20
 */
import { useEffect } from 'react';

import { usePlatformDashboard } from '../../hooks/usePlatformDashboard';
import type { PlatformDashboardService } from '../../services/platformDashboard.service';
import { PlatformDashboardPanel } from '../PlatformDashboardPanel';

export interface PlatformDashboardRouteProps {
  onSessionEnded: () => void;
  service?: Pick<PlatformDashboardService, 'summary' | 'series'>;
}

/**
 * @class PlatformDashboardRoute
 * @story US-PLT03-020, US-PLT03-021
 * @subtask ST-PLT03-020-FE-05
 * @contract C-PLT03-20
 */
export function PlatformDashboardRoute({ onSessionEnded, service }: PlatformDashboardRouteProps) {
  const api = usePlatformDashboard(service);
  useEffect(() => {
    if (api.state.kind === 'session_ended') onSessionEnded();
  }, [api.state.kind, onSessionEnded]);
  return <PlatformDashboardPanel api={api} />;
}

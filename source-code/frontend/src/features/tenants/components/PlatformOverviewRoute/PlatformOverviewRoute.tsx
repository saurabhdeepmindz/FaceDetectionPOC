/**
 * @file     src/features/tenants/components/PlatformOverviewRoute/PlatformOverviewRoute.tsx
 * @module   Platform overview
 * @description
 *   The route of the Platform Overview page.
 *   In plain words: joins the reading with the page and opens the Session ended page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-006, US-PLT03-007, US-PLT03-008
 * @subtask  ST-PLT03-006-FE-5
 * @contract C-PLT03-03
 */
import { useEffect } from 'react';

import { usePlatformOverview } from '../../hooks/usePlatformOverview';
import type { OverviewService } from '../../services/overview.service';
import { PlatformOverviewPage } from '../PlatformOverviewPage';

export interface PlatformOverviewRouteProps {
  canCreate: boolean;
  onGo: (path: string) => void;
  onSessionEnded: () => void;
  service?: Pick<OverviewService, 'read'>;
}

/**
 * @class PlatformOverviewRoute
 * @story US-PLT03-006
 * @subtask ST-PLT03-006-FE-05
 * @contract C-PLT03-03
 */
export function PlatformOverviewRoute({ canCreate, onGo, onSessionEnded, service }: PlatformOverviewRouteProps) {
  const { state, retry } = usePlatformOverview(service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return <PlatformOverviewPage state={state} canCreate={canCreate} onGo={onGo} onRetry={retry} />;
}

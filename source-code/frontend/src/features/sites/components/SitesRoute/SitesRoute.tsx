/**
 * @file     src/features/sites/components/SitesRoute/SitesRoute.tsx
 * @module   Sites
 * @description
 *   The Sites and Groups route.
 *   In plain words: the page and the hook together; an ended session opens the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-05
 * @contract C-TEN04-01
 */
import { useEffect } from 'react';

import { useSites } from '../../hooks/useSites';
import type { SitesService } from '../../services/sites.service';
import { SitesPage } from '../SitesPage';

export interface SitesRouteProps {
  canChange: boolean;
  onSessionEnded: () => void;
  service?: Pick<SitesService, 'list' | 'add' | 'rename' | 'setState'>;
}

/**
 * @class SitesRoute
 * @story US-TEN04-006
 * @subtask ST-TEN04-006-FE-05
 * @contract C-TEN04-01
 */
export function SitesRoute({ canChange, onSessionEnded, service }: SitesRouteProps) {
  const { state, addOutcome, rows, add, rename, setSiteState, reload } = useSites(service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return <SitesPage canChange={canChange} state={state} addOutcome={addOutcome} rows={rows} onAdd={(n) => void add(n)} onRename={(id, n) => void rename(id, n)} onSetState={(id, s) => void setSiteState(id, s)} onRetry={() => void reload()} />;
}

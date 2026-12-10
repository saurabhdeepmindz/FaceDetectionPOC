/**
 * @file     src/features/monitoring/components/DashboardRoute/DashboardRoute.tsx
 * @module   Tenant dashboard
 * @description
 *   DashboardRoute: joins the hook to the page.
 *   In plain words: an ended session is handed to the console; the CSV is offered as a download; Go to API Keys is handed to the console.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-008, US-TEN01-013, US-TEN01-014
 * @subtask  ST-TEN01-008-FE-05
 * @contract C-TEN01-03, C-TEN01-05
 */
import { useCallback, useEffect } from 'react';

import { downloadAsFile } from '../../../usage/components/UsageRoute';
import { useDashboard } from '../../hooks/useDashboard';
import type { KpisService } from '../../services/kpis.service';
import { DashboardPage } from '../DashboardPage';

export interface DashboardRouteProps {
  isViewer: boolean;
  onSessionEnded: () => void;
  onOpenKeys: () => void;
  service?: Pick<KpisService, 'summary' | 'series' | 'exportCsv'>;
  /** Hands the CSV to the browser; replaced in tests. */
  save?: (text: string, filename: string) => void;
}

/**
 * @class DashboardRoute
 * @story US-TEN01-008, US-TEN01-013, US-TEN01-014
 * @subtask ST-TEN01-008-FE-05
 * @contract C-TEN01-03, C-TEN01-05
 */
export function DashboardRoute({ isViewer, onSessionEnded, onOpenKeys, service, save = downloadAsFile }: DashboardRouteProps) {
  const keep = useCallback((text: string, filename: string) => save(text, filename), [save]);
  const d = useDashboard(keep, service);
  useEffect(() => {
    if (d.state.kind === 'session_ended') onSessionEnded();
  }, [d.state.kind, onSessionEnded]);
  return (
    <DashboardPage
      state={d.state}
      draft={d.draft}
      isViewer={isViewer}
      note={d.note}
      onDraft={d.setDraft}
      onApply={d.apply}
      onClear={d.clear}
      onRefresh={d.refresh}
      autoEvery={d.autoEvery}
      onAutoEvery={d.setAutoEvery}
      onExport={(m) => void d.exportPanel(m)}
      onOpenKeys={onOpenKeys}
    />
  );
}

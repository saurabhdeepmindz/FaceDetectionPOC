/**
 * @file     src/features/usage/components/PlatformUsageRoute/PlatformUsageRoute.tsx
 * @module   Platform usage
 * @description
 *   The route of the Platform Usage Report page.
 *   In plain words: joins the reading with the page, saves the CSV as a file and opens the Session ended page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-009, US-PLT03-010, US-PLT03-011
 * @subtask  ST-PLT03-009-FE-02
 * @contract C-PLT03-01, C-PLT03-02
 */
import { useCallback, useEffect } from 'react';

import { usePlatformUsage } from '../../hooks/usePlatformUsage';
import type { PlatformFilter, UsageService } from '../../services/usage.service';
import { PlatformUsagePage } from '../PlatformUsagePage';
import { downloadAsFile } from '../UsageRoute';

export interface PlatformUsageRouteProps {
  onSessionEnded: () => void;
  /** The filter read from the address (`?from=&to=&tenant=`). */
  initial?: PlatformFilter;
  /** Told when the filter changes, to put it in the address. */
  onFilter?: (filter: PlatformFilter) => void;
  service?: Pick<UsageService, 'platformReport' | 'exportPlatformCsv'>;
  save?: (text: string, filename: string) => void;
}

/**
 * @class PlatformUsageRoute
 * @story US-PLT03-009, US-PLT03-011
 * @subtask ST-PLT03-009-FE-02
 * @contract C-PLT03-01, C-PLT03-02
 */
export function PlatformUsageRoute({ onSessionEnded, initial, onFilter, service, save = downloadAsFile }: PlatformUsageRouteProps) {
  const keep = useCallback((text: string, filename: string) => save(text, filename), [save]);
  const { filter, state, note, change, retry, exportNow } = usePlatformUsage(keep, initial, onFilter, service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return <PlatformUsagePage state={state} filter={filter} note={note} onChange={change} onExport={() => void exportNow()} onRetry={retry} />;
}

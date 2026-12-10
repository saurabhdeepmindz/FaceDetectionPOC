/**
 * @file     src/features/usage/components/UsageRoute/UsageRoute.tsx
 * @module   Tenant usage
 * @description
 *   The route of the Tenant Usage page.
 *   In plain words: joins the reading with the page, saves the CSV as a file on this computer and opens the Session ended page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-08
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN08-001, US-TEN08-002
 * @subtask  ST-TEN08-001-FE-05
 * @contract C-TEN08-01, C-TEN08-02
 */
import { useCallback, useEffect } from 'react';

import { useUsage } from '../../hooks/useUsage';
import type { UsageService } from '../../services/usage.service';
import { UsagePage } from '../UsagePage';

export interface UsageRouteProps {
  isViewer: boolean;
  onSessionEnded: () => void;
  service?: Pick<UsageService, 'report' | 'exportCsv'>;
  /** Hands the CSV to the browser; replaced in tests. */
  save?: (text: string, filename: string) => void;
}

/** Offers the text as a file to download; nothing is kept. */
export function downloadAsFile(text: string, filename: string): void {
  const url = URL.createObjectURL(new Blob([text], { type: 'text/csv;charset=utf-8' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

/**
 * @class UsageRoute
 * @story US-TEN08-001, US-TEN08-002
 * @subtask ST-TEN08-001-FE-05
 * @contract C-TEN08-01, C-TEN08-02
 */
export function UsageRoute({ isViewer, onSessionEnded, service, save = downloadAsFile }: UsageRouteProps) {
  const keep = useCallback((text: string, filename: string) => save(text, filename), [save]);
  const { state, current, selected, note, choose, retry, exportMonth } = useUsage(keep, service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return <UsagePage state={state} isViewer={isViewer} selected={selected} current={current} note={note} onChoose={choose} onExport={() => void exportMonth()} onRetry={retry} />;
}

/**
 * @file     src/features/monitoring/components/AccuracyRoute/AccuracyRoute.tsx
 * @module   Accuracy and speed dashboard
 * @description
 *   Connects the Accuracy and Speed Dashboard to its data.
 *   In plain words: reads the three answers, hands a CSV to the browser, and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-009, US-TEN10-012
 * @subtask  ST-TEN10-009-FE-06
 * @contract C-TEN10-01, C-TEN10-04
 */
import { useCallback, useEffect } from 'react';

import { downloadAsFile } from '../../../usage/components/UsageRoute';
import { useAccuracy } from '../../hooks/useAccuracy';
import type { AccuracyService } from '../../services/accuracy.service';
import { AccuracyPage } from '../AccuracyPage';

export interface AccuracyRouteProps {
  isViewer: boolean;
  onSessionEnded: () => void;
  service?: Pick<AccuracyService, 'parameters' | 'evaluations' | 'steps' | 'exportCsv'>;
  /** Hands the CSV to the browser; replaced in tests. */
  save?: (text: string, filename: string) => void;
}

/**
 * @class AccuracyRoute
 * @story US-TEN10-009, US-TEN10-012
 * @subtask ST-TEN10-009-FE-06
 * @contract C-TEN10-01, C-TEN10-04
 */
export function AccuracyRoute({ isViewer, onSessionEnded, service, save = downloadAsFile }: AccuracyRouteProps) {
  const keep = useCallback((text: string, filename: string) => save(text, filename), [save]);
  const a = useAccuracy(keep, service);
  useEffect(() => {
    if (a.state.kind === 'session_ended') onSessionEnded();
  }, [a.state.kind, onSessionEnded]);
  return <AccuracyPage state={a.state} isViewer={isViewer} note={a.note} onRefresh={a.refresh} onExport={(p) => void a.exportPanel(p)} />;
}

/**
 * @file     src/features/monitoring/components/AuditLogRoute/AuditLogRoute.tsx
 * @module   Audit log
 * @description
 *   AuditLogRoute: joins the hook to the page.
 *   In plain words: an ended session is handed to the console; the CSV is offered as a download.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-05
 * @contract C-TEN07-01, C-TEN07-03
 */
import { useCallback, useEffect } from 'react';

import { downloadAsFile } from '../../../usage/components/UsageRoute';
import { useAuditLog } from '../../hooks/useAuditLog';
import type { AuditLogService } from '../../services/auditLog.service';
import { AuditLogPage } from '../AuditLogPage';
import { PolicyChangesSection } from '../PolicyChangesSection';
import type { PolicyChangesService } from '../../services/policyChanges.service';

export interface AuditLogRouteProps {
  isViewer: boolean;
  onSessionEnded: () => void;
  service?: Pick<AuditLogService, 'page' | 'detail' | 'exportCsv'>;
  policyService?: Pick<PolicyChangesService, 'list'>;
  /** Hands the CSV to the browser; replaced in tests. */
  save?: (text: string, filename: string) => void;
}

/**
 * @class AuditLogRoute
 * @story US-TEN07-002, US-TEN07-004
 * @subtask ST-TEN07-002-FE-05
 * @contract C-TEN07-01, C-TEN07-03
 */
export function AuditLogRoute({ isViewer, onSessionEnded, service, policyService, save = downloadAsFile }: AuditLogRouteProps) {
  const keep = useCallback((text: string, filename: string) => save(text, filename), [save]);
  const log = useAuditLog(keep, service);
  useEffect(() => {
    if (log.state.kind === 'session_ended') onSessionEnded();
  }, [log.state.kind, onSessionEnded]);
  return (
    <>
      <AuditLogPage
      state={log.state}
      rows={log.rows}
      hasMore={log.hasMore}
      more={log.more}
      detail={log.detail}
      note={log.note}
      draft={log.draft}
      isViewer={isViewer}
      onDraft={log.setDraft}
      onApply={log.apply}
      onClear={log.clear}
      onRetry={log.retry}
      onMore={() => void log.loadMore()}
      onOpen={(id) => void log.open(id)}
      onClose={log.closeDetail}
      onExport={() => void log.exportLog()}
    />
      <PolicyChangesSection onSessionEnded={onSessionEnded} service={policyService} />
    </>
  );
}

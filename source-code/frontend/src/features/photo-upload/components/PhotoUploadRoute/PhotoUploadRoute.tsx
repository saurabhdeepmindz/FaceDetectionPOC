/**
 * @file     src/features/photo-upload/components/PhotoUploadRoute/PhotoUploadRoute.tsx
 * @module   Photo upload
 * @description
 *   Connects the Employee Photo Upload hook to the page.
 *   In plain words: the page file mounts this and says whether the person may change; an ended session goes to the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-03
 * @contract C-TEN03-01
 */
import { useEffect } from 'react';

import { useBulkUpload } from '../../hooks/useBulkUpload';
import { usePhotoUpload } from '../../hooks/usePhotoUpload';
import type { PhotoUploadService } from '../../services/photo-upload.service';
import { PhotoUploadPage } from '../PhotoUploadPage';

export interface PhotoUploadRouteProps {
  canChange: boolean;
  onSessionEnded: () => void;
  service?: Pick<PhotoUploadService, 'groups' | 'enrol' | 'startBulk' | 'job'>;
  /** The upload opened again from its address (`?job=`), or null. */
  jobId?: string | null;
  onJobStarted?: (jobId: string) => void;
}

/**
 * @class PhotoUploadRoute
 * @story US-TEN03-005
 * @subtask ST-TEN03-005-FE-05
 * @contract C-TEN03-01
 */
export function PhotoUploadRoute({ canChange, onSessionEnded, service, jobId = null, onJobStarted }: PhotoUploadRouteProps) {
  const { groups, outcome, enrol, reload } = usePhotoUpload(service);
  const bulk = useBulkUpload(service, undefined, undefined, jobId, onJobStarted);
  useEffect(() => {
    if (groups.kind === 'session_ended' || bulk.follow.kind === 'session_ended') onSessionEnded();
  }, [groups.kind, bulk.follow.kind, onSessionEnded]);
  return (
    <PhotoUploadPage
      canChange={canChange}
      groups={groups}
      outcome={outcome}
      onEnrol={(i) => void enrol(i)}
      onRetry={() => void reload()}
      startOnMany={jobId !== null}
      bulk={{ outcome: bulk.outcome, job: bulk.job, follow: bulk.follow, onStart: (i) => void bulk.start(i), onRetry: bulk.retry, onNew: bulk.reset }}
    />
  );
}

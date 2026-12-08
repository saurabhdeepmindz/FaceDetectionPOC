/**
 * @file     src/features/photo-upload/hooks/useBulkUpload.ts
 * @module   Photo upload
 * @description
 *   The state of the Many employees tab: start one upload, then follow it until it has finished.
 *   In plain words: the photos and the list are checked for comfort and read into text only for the one call; one Idempotency-Key per attempt is kept for a retry of the same files;
 *   the job is read every few seconds while it runs and the counts are those the server sent, never worked out here.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-006, US-TEN03-007
 * @subtask  ST-TEN03-006-FE-03
 * @contract C-TEN03-03
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { readPhoto, readText } from '../../../lib/photo-file';
import type { PhotoRead } from '../../../lib/photo-file';
import { MAX_BULK_BYTES, MAX_BULK_PHOTOS, POLL_MS } from '../constants/photo-upload.constants';
import { newKey, photoUploadService } from '../services/photo-upload.service';
import type { PhotoUploadService } from '../services/photo-upload.service';
import type { UploadJob } from '../types/photo-upload.types';

export type StartOutcome =
  | { kind: 'idle' }
  | { kind: 'starting' }
  | { kind: 'no_photos' }
  | { kind: 'no_list' }
  | { kind: 'too_many'; count: number }
  | { kind: 'too_big' }
  | { kind: 'not_photos' }
  | { kind: 'list_unreadable' }
  | { kind: 'invalid' }
  | { kind: 'too_large' }
  | { kind: 'forbidden' }
  | { kind: 'failed' };
export type FollowState = { kind: 'none' } | { kind: 'loading' } | { kind: 'ok' } | { kind: 'not_found' } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'read_failed' };

export interface BulkInput {
  photos: File[];
  list: File | null;
}

const isRunning = (job: UploadJob) => job.state === 'queued' || job.state === 'running';
const signature = (input: BulkInput) => [input.list?.name, input.list?.size, ...input.photos.map((p) => `${p.name}:${p.size}`)].join('|');

/**
 * @class useBulkUpload
 * @story US-TEN03-006, US-TEN03-007
 * @subtask ST-TEN03-006-FE-03
 * @contract C-TEN03-03
 */
export function useBulkUpload(
  service: Pick<PhotoUploadService, 'startBulk' | 'job'> = photoUploadService,
  read: (file: Blob) => Promise<PhotoRead> = readPhoto,
  readList: (file: Blob) => Promise<string> = readText,
  initialJobId: string | null = null,
  onStarted: (jobId: string) => void = () => undefined,
  intervalMs: number = POLL_MS,
) {
  const [jobId, setJobId] = useState<string | null>(initialJobId);
  const [job, setJob] = useState<UploadJob | null>(null);
  const [follow, setFollow] = useState<FollowState>(initialJobId ? { kind: 'loading' } : { kind: 'none' });
  const [outcome, setOutcome] = useState<StartOutcome>({ kind: 'idle' });
  const [again, setAgain] = useState(0);
  const busy = useRef(false);
  const attempt = useRef<{ signature: string; key: string } | null>(null);

  useEffect(() => {
    if (jobId === null) return undefined;
    let cancelled = false;
    let timer: ReturnType<typeof setTimeout> | undefined;
    const tick = async (): Promise<void> => {
      try {
        const r = await service.job(jobId);
        if (cancelled) return;
        if (r.kind === 'ok') {
          setJob(r.job);
          setFollow({ kind: 'ok' });
          if (isRunning(r.job)) timer = setTimeout(() => void tick(), intervalMs);
        } else if (r.kind === 'failed') setFollow({ kind: 'read_failed' });
        else setFollow({ kind: r.kind });
      } catch {
        if (!cancelled) setFollow({ kind: 'read_failed' });
      }
    };
    void tick();
    return () => {
      cancelled = true;
      if (timer !== undefined) clearTimeout(timer);
    };
  }, [jobId, service, intervalMs, again]);

  const start = useCallback(
    async (input: BulkInput): Promise<void> => {
      if (busy.current) return;
      busy.current = true;
      try {
        if (input.photos.length === 0) return setOutcome({ kind: 'no_photos' });
        if (input.list === null) return setOutcome({ kind: 'no_list' });
        if (input.photos.length > MAX_BULK_PHOTOS) return setOutcome({ kind: 'too_many', count: input.photos.length });
        if (input.photos.reduce((sum, p) => sum + p.size, 0) > MAX_BULK_BYTES) return setOutcome({ kind: 'too_big' });
        setOutcome({ kind: 'starting' });
        let listCsv: string;
        try {
          listCsv = await readList(input.list);
        } catch {
          return setOutcome({ kind: 'list_unreadable' });
        }
        const photos: { name: string; image: string }[] = [];
        for (const file of input.photos) {
          const r = await read(file);
          if (r.kind !== 'ok') return setOutcome({ kind: 'not_photos' });
          photos.push({ name: file.name, image: r.base64 });
        }
        const sig = signature(input);
        if (attempt.current?.signature !== sig) attempt.current = { signature: sig, key: newKey() };
        const r = await service.startBulk({ listCsv, photos }, attempt.current.key);
        if (r.kind === 'done') {
          attempt.current = null;
          setOutcome({ kind: 'idle' });
          setJob(r.job);
          setFollow({ kind: 'ok' });
          setJobId(r.job.job_id);
          onStarted(r.job.job_id);
        } else if (r.kind === 'session_ended') setFollow({ kind: 'session_ended' });
        else if (r.kind === 'too_many') setOutcome({ kind: 'too_many', count: input.photos.length });
        else setOutcome({ kind: r.kind });
      } catch {
        setOutcome({ kind: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, read, readList, onStarted],
  );

  const retry = useCallback(() => setAgain((n) => n + 1), []);
  const reset = useCallback(() => {
    setJobId(null);
    setJob(null);
    setFollow({ kind: 'none' });
    setOutcome({ kind: 'idle' });
  }, []);

  return { jobId, job, follow, outcome, start, retry, reset };
}

/**
 * @file     src/features/photo-upload/hooks/usePhotoUpload.ts
 * @module   Photo upload
 * @description
 *   The state of the Employee Photo Upload page.
 *   In plain words: loads the active groups once; one enrol at a time; the chosen photo is read into text only for the call and dropped after it.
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
import { useCallback, useEffect, useRef, useState } from 'react';

import { readPhoto } from '../../../lib/photo-file';
import type { PhotoRead } from '../../../lib/photo-file';
import { photoUploadService } from '../services/photo-upload.service';
import type { PhotoUploadService } from '../services/photo-upload.service';
import type { EnrolledEmployee, GroupChoice } from '../types/photo-upload.types';

export type GroupsState = { kind: 'loading' } | { kind: 'ready'; groups: GroupChoice[] } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type EnrolOutcome =
  | { kind: 'idle' }
  | { kind: 'working' }
  | { kind: 'done'; employee: EnrolledEmployee }
  | { kind: 'photo_problem'; problem: 'none' | 'not_a_photo' | 'too_big' | 'unreadable' }
  | { kind: 'photo_refused'; code: string; hint: string }
  | { kind: 'invalid' }
  | { kind: 'duplicate' }
  | { kind: 'unavailable' }
  | { kind: 'forbidden' }
  | { kind: 'failed' };

export interface EnrolInput {
  employeeId: string;
  name: string;
  groupId: string;
  details: string;
  file: Blob | null;
}

/**
 * @class usePhotoUpload
 * @story US-TEN03-005
 * @subtask ST-TEN03-005-FE-03
 * @contract C-TEN03-01
 */
export function usePhotoUpload(service: Pick<PhotoUploadService, 'groups' | 'enrol'> = photoUploadService, read: (file: Blob) => Promise<PhotoRead> = readPhoto) {
  const [groups, setGroups] = useState<GroupsState>({ kind: 'loading' });
  const [outcome, setOutcome] = useState<EnrolOutcome>({ kind: 'idle' });
  const busy = useRef(false);

  const load = useCallback(async (): Promise<void> => {
    setGroups({ kind: 'loading' });
    try {
      const r = await service.groups();
      setGroups(r.kind === 'ok' ? { kind: 'ready', groups: r.groups } : r);
    } catch {
      setGroups({ kind: 'failed' });
    }
  }, [service]);

  useEffect(() => {
    void load();
  }, [load]);

  const enrol = useCallback(
    async (input: EnrolInput): Promise<void> => {
      if (busy.current) return;
      busy.current = true;
      setOutcome({ kind: 'working' });
      try {
        if (input.file === null) {
          setOutcome({ kind: 'photo_problem', problem: 'none' });
          return;
        }
        const photo = await read(input.file);
        if (photo.kind !== 'ok') {
          setOutcome({ kind: 'photo_problem', problem: photo.kind });
          return;
        }
        const r = await service.enrol({ employeeId: input.employeeId, name: input.name, groupId: input.groupId, details: input.details, image: photo.base64 });
        if (r.kind === 'session_ended') setGroups({ kind: 'session_ended' });
        else setOutcome(r);
      } catch {
        setOutcome({ kind: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, read],
  );

  return { groups, outcome, enrol, reload: load };
}

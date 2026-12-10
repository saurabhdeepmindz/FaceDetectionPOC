/**
 * @file     src/features/tenants/hooks/useTenantKeep.ts
 * @module   Tenant administration
 * @description
 *   The keep period of one tenant.
 *   In plain words: `save` sends the months and keeps the outcome as a note; a second save while one runs does nothing; a 401 ends the screen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-014
 * @subtask  ST-PLT01-014-FE-01
 * @contract C-PLT01-14
 * @owasp    A01
 */
import { useCallback, useRef, useState } from 'react';

import { tenantKeepService } from '../services/tenant-keep.service';
import type { TenantKeepService } from '../services/tenant-keep.service';

export type KeepNote = { kind: 'busy' } | { kind: 'ok' } | { kind: 'error'; error: string };

export function useTenantKeep(tenantId: string, onSaved: () => void, onSessionEnded: () => void, service: Pick<TenantKeepService, 'setKeepMonths'> = tenantKeepService) {
  const [note, setNote] = useState<KeepNote | null>(null);
  const busy = useRef(false);
  const save = useCallback(
    async (months: number): Promise<void> => {
      if (busy.current) return;
      busy.current = true;
      setNote({ kind: 'busy' });
      try {
        const r = await service.setKeepMonths(tenantId, months);
        if (r.kind === 'session_ended') onSessionEnded();
        else if (r.kind === 'ok') {
          setNote({ kind: 'ok' });
          onSaved();
        } else setNote({ kind: 'error', error: r.kind });
      } catch {
        setNote({ kind: 'error', error: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, tenantId, onSaved, onSessionEnded],
  );
  return { note, save };
}

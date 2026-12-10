/**
 * @file     src/features/tenants/hooks/useInvitationLink.ts
 * @module   Tenant administration
 * @description
 *   useInvitationLink: mutate.
 *   In plain words: asks for a one-time invitation link of the tenant's first administrator; the link is held in memory only, for this page, and cleared with `clear`.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-015
 * @subtask  ST-PLT01-015-FE-01
 * @contract C-PLT01-06
 */
import { useCallback, useRef, useState } from 'react';

import { tenantsService } from '../services/tenants.service';
import type { TenantsService } from '../services/tenants.service';

export type LinkState =
  | { kind: 'idle' }
  | { kind: 'made'; link: string }
  | { kind: 'already_accepted' }
  | { kind: 'failed' };

/**
 * @class useInvitationLink
 * @story US-PLT01-015
 * @subtask ST-PLT01-015-FE-01
 * @contract C-PLT01-06
 * In plain words: `make()` asks for a new link (a second click while one is running does nothing); the link is never written to storage.
 */
export function useInvitationLink(tenantId: string, service: Pick<TenantsService, 'newInvitationLink'> = tenantsService) {
  const [state, setState] = useState<LinkState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const running = useRef(false);

  const make = useCallback(async (): Promise<void> => {
    if (running.current) return;
    running.current = true;
    setBusy(true);
    try {
      const r = await service.newInvitationLink(tenantId);
      setState(r.kind === 'made' ? { kind: 'made', link: r.link } : r.kind === 'already_accepted' ? { kind: 'already_accepted' } : { kind: 'failed' });
    } catch {
      setState({ kind: 'failed' });
    } finally {
      running.current = false;
      setBusy(false);
    }
  }, [service, tenantId]);

  const clear = useCallback(() => setState({ kind: 'idle' }), []);
  return { state, busy, make, clear };
}

/**
 * @file     src/features/tenants/hooks/useResendInvitation.ts
 * @module   Tenant administration
 * @description
 *   useResendInvitation: mutate.
 *   In plain words: Send again: one request at a time; the answer is a small state the result page shows.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/hooks/useResendInvitation.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-011
 * @subtask  ST-PLT01-011-FE-02
 * @contract C-PLT01-06
 */
import { useCallback, useRef, useState } from 'react';

import { tenantsService } from '../services/tenants.service';
import type { TenantsService } from '../services/tenants.service';

export type ResendState =
  | { kind: 'idle' }
  | { kind: 'sent' }
  | { kind: 'not_sent' }
  | { kind: 'already_accepted' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

/**
 * @class useResendInvitation
 * @story US-PLT01-011
 * @subtask ST-PLT01-011-FE-02
 * @contract C-PLT01-06
 * In plain words: `resend()` asks the server to send the invitation of this tenant again; a second click while one is running does nothing.
 * The address the mail goes to is the server's; this hook sends only the tenant identifier.
 */
export function useResendInvitation(tenantId: string, service: Pick<TenantsService, 'resendInvitation'> = tenantsService) {
  const [state, setState] = useState<ResendState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const running = useRef(false);

  const resend = useCallback(async (): Promise<void> => {
    if (running.current) return;
    running.current = true;
    setBusy(true);
    try {
      setState(await service.resendInvitation(tenantId));
    } catch {
      setState({ kind: 'failed' });
    } finally {
      running.current = false;
      setBusy(false);
    }
  }, [service, tenantId]);

  return { state, busy, resend };
}

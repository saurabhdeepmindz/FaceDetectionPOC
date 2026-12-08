/**
 * @file     src/features/tenants/hooks/useCreateTenant.ts
 * @module   Tenant administration
 * @description
 *   useCreateTenant: mutate.
 *   In plain words: one request for each submit, with a fresh key each time; the result is a small state the page shows.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/features/tenants/hooks/useCreateTenant.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-05
 * @contract C-PLT01-02
 */
import { useCallback, useRef, useState } from 'react';

import { parseTenantForm } from '../schemas/tenantSchema';
import type { FieldErrors, TenantFormValues } from '../schemas/tenantSchema';
import { tenantsService } from '../services/tenants.service';
import type { TenantsService } from '../services/tenants.service';
import type { CreatedTenant } from '../types/tenant.types';

export type CreateTenantState =
  | { kind: 'idle' }
  | { kind: 'invalid'; fields: FieldErrors }
  | { kind: 'duplicate'; otherName: string | null }
  | { kind: 'created'; tenant: CreatedTenant }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

/** A new key for each submit; the browser's random source, never a counter or the time. */
export function newIdempotencyKey(): string {
  return globalThis.crypto.randomUUID();
}

/**
 * @class useCreateTenant
 * @story US-PLT01-010
 * @subtask ST-PLT01-010-FE-05
 * @contract C-PLT01-02
 * In plain words: `submit(values)` checks the form with `tenantSchema`, and only a good form is sent: one request, a fresh `Idempotency-Key`, nothing while one is running.
 * The server may still name wrong fields; those are shown like the local ones.
 */
export function useCreateTenant(service: Pick<TenantsService, 'createTenant'> = tenantsService, makeKey: () => string = newIdempotencyKey) {
  const [state, setState] = useState<CreateTenantState>({ kind: 'idle' });
  const [busy, setBusy] = useState(false);
  const running = useRef(false);

  const submit = useCallback(
    async (values: TenantFormValues): Promise<void> => {
      if (running.current) return;
      const parsed = parseTenantForm(values);
      if (!parsed.ok) {
        setState({ kind: 'invalid', fields: parsed.errors });
        return;
      }
      running.current = true;
      setBusy(true);
      try {
        setState(await service.createTenant(parsed.body, makeKey()));
      } catch {
        setState({ kind: 'failed' });
      } finally {
        running.current = false;
        setBusy(false);
      }
    },
    [service, makeKey],
  );

  const reset = useCallback(() => setState({ kind: 'idle' }), []);
  return { state, busy, submit, reset };
}

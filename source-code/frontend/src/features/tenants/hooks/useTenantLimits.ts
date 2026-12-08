/**
 * @file     src/features/tenants/hooks/useTenantLimits.ts
 * @module   Tenant limits
 * @description
 *   The capabilities and the allowance of one tenant.
 *   In plain words: `state` is what the panel shows; the allowance may be missing while the capabilities show; `save` sends the switches and shows the answer of the server; a second save while one runs does nothing.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT02-009, US-PLT02-010
 * @subtask  ST-PLT02-009-FE-03
 * @contract C-PLT02-03
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { tenantLimitsService } from '../services/tenant-limits.service';
import type { TenantLimitsService } from '../services/tenant-limits.service';
import type { Allowance, Features } from '../types/tenant-limits.types';

export type LimitsState =
  | { kind: 'loading' }
  | { kind: 'ready'; features: Features; allowance: Allowance | null }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };
export type SaveNote = { kind: 'busy' } | { kind: 'ok' } | { kind: 'error'; error: string };

type Service = Pick<TenantLimitsService, 'getFeatures' | 'setFeatures' | 'getAllowance'>;

/**
 * @class useTenantLimits
 * @story US-PLT02-009, US-PLT02-010
 * @subtask ST-PLT02-009-FE-03
 * @contract C-PLT02-03
 * @owasp A01
 * In plain words: reads both parts together; a failed allowance read does not hide the capabilities.
 */
export function useTenantLimits(tenantId: string, service: Service = tenantLimitsService) {
  const [state, setState] = useState<LimitsState>({ kind: 'loading' });
  const [note, setNote] = useState<SaveNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let current = true;
    setState({ kind: 'loading' });
    Promise.all([service.getFeatures(tenantId), service.getAllowance(tenantId).catch(() => ({ kind: 'failed' as const }))])
      .then(([f, a]) => {
        if (!current) return;
        if (f.kind === 'ok') setState({ kind: 'ready', features: f.features, allowance: a.kind === 'ok' ? a.allowance : null });
        else if (f.kind === 'forbidden' || f.kind === 'session_ended') setState({ kind: f.kind });
        else setState({ kind: 'failed' });
      })
      .catch(() => {
        if (current) setState({ kind: 'failed' });
      });
    return () => {
      current = false;
    };
  }, [service, tenantId, attempt]);

  const save = useCallback(
    async (features: Partial<Features>): Promise<void> => {
      if (busy.current) return;
      busy.current = true;
      setNote({ kind: 'busy' });
      try {
        const r = await service.setFeatures(tenantId, features);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'ok') {
          setState((now) => (now.kind === 'ready' ? { ...now, features: r.features } : now));
          setNote({ kind: 'ok' });
        } else setNote({ kind: 'error', error: r.kind });
      } catch {
        setNote({ kind: 'error', error: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, tenantId],
  );

  const retry = useCallback(() => setAttempt((n) => n + 1), []);
  return { state, note, save, retry };
}

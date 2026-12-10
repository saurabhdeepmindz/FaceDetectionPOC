/**
 * @file     hooks/usePolicyChanges.ts
 * @module   Audit log
 * @description
 *   State of the policy-change section.
 *   In plain words: loads once, says loading, ready, failed or forbidden; `retry` loads again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-004
 * @subtask  ST-TEN06-004-FE-03
 * @contract C-TEN06-03
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { PolicyChangesService } from '../services/policyChanges.service';
import type { PolicyChangeList } from '../types/policyChanges.types';

export type PolicyChangesState = { kind: 'loading' } | { kind: 'ready'; list: PolicyChangeList } | { kind: 'failed' } | { kind: 'forbidden' } | { kind: 'session_ended' };

export function usePolicyChanges(service: Pick<PolicyChangesService, 'list'> = new PolicyChangesService()) {
  const [state, setState] = useState<PolicyChangesState>({ kind: 'loading' });
  const svc = useRef(service);
  const load = useCallback(async () => {
    setState({ kind: 'loading' });
    const r = await svc.current.list();
    setState(r.kind === 'ok' ? { kind: 'ready', list: r.list } : { kind: r.kind });
  }, []);
  useEffect(() => {
    void load();
  }, [load]);
  return { state, retry: load };
}

/**
 * @file     src/features/tenants/hooks/useTenantDetail.ts
 * @module   Tenant administration
 * @description
 *   useTenantDetail: one tenant with its state and limits.
 *   In plain words: loads the tenant; `changeStatus` and `saveLimits` run one call at a time and keep the outcome as a note; a 401 ends the screen; after a change the tenant shown is the one the server sent.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-03
 * @contract C-PLT01-04
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { tenantsService } from '../services/tenants.service';
import type { TenantsService } from '../services/tenants.service';
import type { TenantDetail, TenantStatus } from '../types/tenant.types';

export type DetailState =
  | { kind: 'loading' }
  | { kind: 'ready'; tenant: TenantDetail }
  | { kind: 'not_found' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };
export type Note = { kind: 'busy' } | { kind: 'ok'; text: string } | { kind: 'error'; error: string };

type Service = Pick<TenantsService, 'getTenant' | 'changeStatus' | 'setLimits'> & Partial<Pick<TenantsService, 'deleteTenant'>>;

/**
 * @class useTenantDetail
 * @story US-PLT01-004
 * @subtask ST-PLT01-004-FE-03
 * @contract C-PLT01-04
 * @owasp A01 AC-SEC-PLT-05-03
 * In plain words: `state` is the page now shown; `statusNote` and `limitsNote` are the outcome of the last change of each part; a second change while one runs does nothing.
 */
export function useTenantDetail(tenantId: string, service: Service = tenantsService) {
  const [state, setState] = useState<DetailState>({ kind: 'loading' });
  const [statusNote, setStatusNote] = useState<Note | null>(null);
  const [limitsNote, setLimitsNote] = useState<Note | null>(null);
  const [deleteNote, setDeleteNote] = useState<Note | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);

  useEffect(() => {
    let current = true;
    setState({ kind: 'loading' });
    service
      .getTenant(tenantId)
      .then((r) => {
        if (current) setState(r.kind === 'ok' ? { kind: 'ready', tenant: r.tenant } : { kind: r.kind });
      })
      .catch(() => {
        if (current) setState({ kind: 'failed' });
      });
    return () => {
      current = false;
    };
  }, [service, tenantId, attempt]);

  const changeStatus = useCallback(
    async (target: TenantStatus, reason: string, confirm?: string, done = ''): Promise<void> => {
      if (busy.current) return;
      busy.current = true;
      setStatusNote({ kind: 'busy' });
      try {
        const r = await service.changeStatus(tenantId, target, reason, confirm);
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'ok') {
          setState({ kind: 'ready', tenant: r.tenant });
          setStatusNote({ kind: 'ok', text: done });
        } else {
          setStatusNote({ kind: 'error', error: r.kind });
          if (r.kind === 'not_allowed') setAttempt((n) => n + 1);
        }
      } catch {
        setStatusNote({ kind: 'error', error: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, tenantId],
  );

  const saveLimits = useCallback(
    async (requestsPerMinute: number, monthlyAllowance: number): Promise<void> => {
      if (busy.current) return;
      busy.current = true;
      setLimitsNote({ kind: 'busy' });
      try {
        const r = await service.setLimits(tenantId, { requests_per_minute: requestsPerMinute, monthly_allowance: monthlyAllowance });
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else if (r.kind === 'ok') {
          setState((now) => (now.kind === 'ready' ? { kind: 'ready', tenant: { ...now.tenant, limits: r.limits } } : now));
          setLimitsNote({ kind: 'ok', text: '' });
        } else {
          setLimitsNote({ kind: 'error', error: r.kind });
          if (r.kind === 'not_allowed') setAttempt((n) => n + 1);
        }
      } catch {
        setLimitsNote({ kind: 'error', error: 'failed' });
      } finally {
        busy.current = false;
      }
    },
    [service, tenantId],
  );

  const deleteTenant = useCallback(
    async (confirm: string, reason?: string): Promise<boolean> => {
      if (busy.current || !service.deleteTenant) return false;
      busy.current = true;
      setDeleteNote({ kind: 'busy' });
      try {
        const r = await service.deleteTenant(tenantId, confirm, reason);
        if (r.kind === 'session_ended') {
          setState({ kind: 'session_ended' });
          return false;
        }
        if (r.kind === 'ok') return true;
        setDeleteNote({ kind: 'error', error: r.kind });
        return false;
      } catch {
        setDeleteNote({ kind: 'error', error: 'failed' });
        return false;
      } finally {
        busy.current = false;
      }
    },
    [service, tenantId],
  );

  const retry = useCallback(() => setAttempt((n) => n + 1), []);
  return { state, statusNote, limitsNote, deleteNote, changeStatus, saveLimits, deleteTenant, retry };
}

/**
 * @file     services/policyChanges.service.ts
 * @module   Audit log
 * @description
 *   Reads the policy changes of the tenant.
 *   In plain words: one GET to the logs route; 401 means the session ended, 403 a platform person.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-004
 * @subtask  ST-TEN06-004-FE-02
 * @contract C-TEN06-03
 */
import { readPolicyChanges } from '../types/policyChanges.types';
import type { PolicyChangeList } from '../types/policyChanges.types';
import { fetchTransport } from './auditLog.service';
import type { AuditLogTransport } from './auditLog.service';

export const POLICY_CHANGES_API = '/admin/v1/logs/policy-changes';
export type PolicyChangesResult = { kind: 'ok'; list: PolicyChangeList } | { kind: 'session_ended' } | { kind: 'forbidden' } | { kind: 'failed' };

export class PolicyChangesService {
  constructor(private readonly transport: AuditLogTransport = fetchTransport) {}

  async list(): Promise<PolicyChangesResult> {
    const { status, body } = await this.transport(POLICY_CHANGES_API, 'json');
    if (status === 401) return { kind: 'session_ended' };
    if (status === 403) return { kind: 'forbidden' };
    if (status !== 200) return { kind: 'failed' };
    const list = readPolicyChanges(body);
    return list === null ? { kind: 'failed' } : { kind: 'ok', list };
  }
}

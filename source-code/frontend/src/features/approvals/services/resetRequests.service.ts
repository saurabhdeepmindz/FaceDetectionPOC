/**
 * @file     src/features/approvals/services/resetRequests.service.ts
 * @module   Approvals
 * @description
 *   The calls of the reset request list and the approval.
 *   In plain words: `list()` and `approve(id, key)` over an injected transport; every answer becomes a small named result, never raw server text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-04
 * @contract C-LGN01-11
 * @owasp   A01 AC-SEC-LGN-01-10
 */
import { CONSOLE_HEADER, IDEMPOTENCY_HEADER } from '../../../lib/api-client';
import { readOpenRequests } from '../types/resetRequests.types';
import type { OpenRequest } from '../types/resetRequests.types';

export interface TransportInit {
  method: 'GET' | 'POST';
  idempotencyKey?: string;
}
export type ApprovalTransport = (path: string, init: TransportInit) => Promise<{ status: number; body: unknown }>;

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: ApprovalTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.idempotencyKey) headers[IDEMPOTENCY_HEADER] = init.idempotencyKey;
  try {
    const response = await fetch(path, { method: init.method, credentials: 'include', headers });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const RESET_REQUESTS_PATH = '/admin/v1/auth/reset-requests';
const ID = /^[0-9a-fA-F-]{36}$/;

export type ListResult = { kind: 'ok'; items: OpenRequest[] } | { kind: 'session_ended' } | { kind: 'failed' };
export type UnlockResult = { kind: 'unlocked' } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'session_ended' } | { kind: 'failed' };
export type ApproveResult =
  | { kind: 'approved' }
  | { kind: 'forbidden' }
  | { kind: 'already_decided' }
  | { kind: 'not_found' }
  | { kind: 'mail_down' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

/**
 * @class ResetRequestsService
 * @story US-LGN01-011
 * @subtask ST-LGN01-011-FE-04
 * @contract C-LGN01-11
 * @owasp A01 AC-SEC-LGN-01-10
 * In plain words: a 401 is a session that ended; a 403 a person who may not approve this one (the server decides, the button being shown is not the control); a 409 a request
 * already decided; a 404 one that is gone; a 503 mail that did not go (the request stays open). Anything else is one failed result. An id that is not an identifier is never sent.
 */
export class ResetRequestsService {
  constructor(private readonly transport: ApprovalTransport = fetchTransport) {}

  async list(): Promise<ListResult> {
    const answer = await this.transport(RESET_REQUESTS_PATH, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    const items = answer.status === 200 ? readOpenRequests(answer.body) : null;
    return items ? { kind: 'ok', items } : { kind: 'failed' };
  }

  /** Unlocks the person behind a request; repeating it changes nothing, so it needs no key. */
  async unlock(id: string): Promise<UnlockResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${RESET_REQUESTS_PATH}/${id}/unlock`, { method: 'POST' });
    switch (answer.status) {
      case 200:
        return { kind: 'unlocked' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 404:
        return { kind: 'not_found' };
      default:
        return { kind: 'failed' };
    }
  }

  async approve(id: string, idempotencyKey: string): Promise<ApproveResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${RESET_REQUESTS_PATH}/${id}/approve`, { method: 'POST', idempotencyKey });
    switch (answer.status) {
      case 200:
        return { kind: 'approved' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 404:
        return { kind: 'not_found' };
      case 409:
        return { kind: 'already_decided' };
      case 503:
        return { kind: 'mail_down' };
      default:
        return { kind: 'failed' };
    }
  }
}

export const resetRequestsService = new ResetRequestsService();

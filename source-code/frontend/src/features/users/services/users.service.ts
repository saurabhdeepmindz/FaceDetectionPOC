/**
 * @file     src/features/users/services/users.service.ts
 * @module   Users
 * @description
 *   usersService: list the accounts, unlock one, disable one, enable one, invite a new one, send an invitation again, cancel one and change a role.
 *   In plain words: a 401 is a session that ended; a 403 a person who may not unlock this one (the server decides); a 404 an account that is gone; anything else is one failed result.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-003
 * @subtask  ST-LGN01-003-FE-02
 * @contract C-LGN01-03
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { readInvited, readReadOnly, readUsers } from '../types/users.types';
import type { UserRow } from '../types/users.types';

export interface TransportInit {
  method: 'GET' | 'POST' | 'DELETE';
  body?: unknown;
}
export type UsersTransport = (path: string, init: TransportInit) => Promise<{ status: number; body: unknown }>;

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: UsersTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.body !== undefined) headers['Content-Type'] = 'application/json';
  try {
    const response = await fetch(path, {
      method: init.method,
      credentials: 'include',
      headers,
      body: init.body === undefined ? undefined : JSON.stringify(init.body),
    });
    return {
      status: response.status,
      body: await response.json().catch(() => undefined),
    };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const USERS_PATH = '/admin/v1/users';
const ID = /^[0-9a-fA-F-]{36}$/;

export type UsersListResult = { kind: 'ok'; items: UserRow[]; readOnly?: boolean } | { kind: 'session_ended' } | { kind: 'failed' };
export type UserChangeResult = { kind: 'changed'; status: string } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'session_ended' } | { kind: 'failed' };
export type UserInviteResult = { kind: 'invited'; person: UserRow } | { kind: 'forbidden' } | { kind: 'conflict' } | { kind: 'mail_failed' } | { kind: 'invalid' } | { kind: 'session_ended' } | { kind: 'failed' };
export type UserRoleResult = { kind: 'changed'; role: string } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'session_ended' } | { kind: 'failed' };
export type UserInvitationResult = { kind: 'done' } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'conflict' } | { kind: 'mail_failed' } | { kind: 'session_ended' } | { kind: 'failed' };
export type UserRemoveResult = { kind: 'removed' } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'last_super_admin' } | { kind: 'last_tenant_admin' } | { kind: 'session_ended' } | { kind: 'failed' };
export type UserFactorResult = { kind: 'sent' } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'conflict' } | { kind: 'mail_failed' } | { kind: 'session_ended' } | { kind: 'failed' };
export type UserUnlockResult = { kind: 'unlocked' } | { kind: 'forbidden' } | { kind: 'not_found' } | { kind: 'session_ended' } | { kind: 'failed' };

/** The `error.code` of a standard failure body, or null. */
function errorCode(body: unknown): string | null {
  const error = typeof body === 'object' && body !== null ? (body as { error?: unknown }).error : null;
  const code = typeof error === 'object' && error !== null ? (error as { code?: unknown }).code : null;
  return typeof code === 'string' ? code : null;
}

/**
 * @class UsersService
 * @story US-LGN01-003
 * @subtask ST-LGN01-003-FE-02
 * @contract C-LGN01-03
 * @owasp A01 AC-SEC-LGN-01-03
 * In plain words: an id that is not an identifier is never sent; repeating an unlock changes nothing, so it needs no key.
 */
export class UsersService {
  constructor(private readonly transport: UsersTransport = fetchTransport) {}

  async list(): Promise<UsersListResult> {
    const answer = await this.transport(USERS_PATH, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    const items = answer.status === 200 ? readUsers(answer.body) : null;
    return items ? { kind: 'ok', items, readOnly: readReadOnly(answer.body) } : { kind: 'failed' };
  }

  /** Invites a new account; the address is sent as typed and the server decides the rest. */
  async invite(username: string, role: string): Promise<UserInviteResult> {
    const answer = await this.transport(USERS_PATH, {
      method: 'POST',
      body: { username, role },
    });
    switch (answer.status) {
      case 201: {
        const person = readInvited(answer.body);
        return person ? { kind: 'invited', person } : { kind: 'failed' };
      }
      case 400:
      case 422:
        return { kind: 'invalid' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 409:
        return { kind: 'conflict' };
      case 503:
        return { kind: 'mail_failed' };
      default:
        return { kind: 'failed' };
    }
  }

  /** Sends an invitation again (`resend`) or cancels it (`cancel`); the old link stops working in both cases. */
  async invitation(id: string, action: 'resend' | 'cancel'): Promise<UserInvitationResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${USERS_PATH}/${id}/invitation/${action}`, { method: 'POST' });
    switch (answer.status) {
      case 200:
        return { kind: 'done' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 404:
        return { kind: 'not_found' };
      case 409:
        return { kind: 'conflict' };
      case 503:
        return { kind: 'mail_failed' };
      default:
        return { kind: 'failed' };
    }
  }

  /** Changes the role of one account; the server answers the role the person now has. */
  async setRole(id: string, role: string): Promise<UserRoleResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${USERS_PATH}/${id}/role`, {
      method: 'POST',
      body: { role },
    });
    switch (answer.status) {
      case 200: {
        const got = typeof answer.body === 'object' && answer.body !== null ? (answer.body as { role?: unknown }).role : undefined;
        return typeof got === 'string' ? { kind: 'changed', role: got } : { kind: 'failed' };
      }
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

  /** Disables or enables one account; the server answers the state the person now has. */
  async change(id: string, action: 'disable' | 'enable'): Promise<UserChangeResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${USERS_PATH}/${id}/${action}`, {
      method: 'POST',
    });
    switch (answer.status) {
      case 200: {
        const status = typeof answer.body === 'object' && answer.body !== null ? (answer.body as { status?: unknown }).status : undefined;
        return typeof status === 'string' ? { kind: 'changed', status } : { kind: 'failed' };
      }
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

  /** Removes a platform account or a tenant Administrator (kept for the audit trail); the last active Super Administrator, or the last Administrator of a tenant, is refused with 409. */
  async remove(id: string): Promise<UserRemoveResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${USERS_PATH}/${id}`, {
      method: 'DELETE',
    });
    switch (answer.status) {
      case 204:
        return { kind: 'removed' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 404:
        return { kind: 'not_found' };
      case 409:
        return { kind: errorCode(answer.body) === 'LAST_TENANT_ADMIN' ? 'last_tenant_admin' : 'last_super_admin' };
      default:
        return { kind: 'failed' };
    }
  }

  /** Resets the second factor: the person is signed out and mailed a link to register a new one. */
  async resetFactor(id: string): Promise<UserFactorResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${USERS_PATH}/${id}/reset-mfa`, {
      method: 'POST',
    });
    switch (answer.status) {
      case 200:
        return { kind: 'sent' };
      case 401:
        return { kind: 'session_ended' };
      case 403:
        return { kind: 'forbidden' };
      case 404:
        return { kind: 'not_found' };
      case 409:
        return { kind: 'conflict' };
      case 503:
        return { kind: 'mail_failed' };
      default:
        return { kind: 'failed' };
    }
  }

  async unlock(id: string): Promise<UserUnlockResult> {
    if (!ID.test(id)) return { kind: 'failed' };
    const answer = await this.transport(`${USERS_PATH}/${id}/unlock`, {
      method: 'POST',
    });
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
}

export const usersService = new UsersService();

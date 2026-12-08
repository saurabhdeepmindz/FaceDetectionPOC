/**
 * @file     src/features/sites/services/sites.service.ts
 * @module   Sites
 * @description
 *   sitesService: list, add, rename, and change the state of an entry.
 *   In plain words: a 401 is a session that ended; a 403 a person who may not do this; a 409 carries its reason in the hint; a bad id is never sent; an add carries an Idempotency-Key.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-02
 * @contract C-TEN04-01
 */
import { CONSOLE_HEADER } from '../../../lib/api-client';
import { readSite, readSites } from '../types/sites.types';
import type { SiteRow } from '../types/sites.types';

export interface TransportInit {
  method: 'GET' | 'POST' | 'PATCH';
  body?: unknown;
  idempotencyKey?: string;
}
export type SitesTransport = (path: string, init: TransportInit) => Promise<{ status: number; body: unknown }>;

/** Same site, cookies included, the console header on for a change; status 0 means the server was not reached. */
export const fetchTransport: SitesTransport = async (path, init) => {
  const headers: Record<string, string> = { Accept: 'application/json' };
  if (init.method !== 'GET') headers[CONSOLE_HEADER] = '1';
  if (init.body !== undefined) headers['Content-Type'] = 'application/json';
  if (init.idempotencyKey) headers['Idempotency-Key'] = init.idempotencyKey;
  try {
    const response = await fetch(path, { method: init.method, credentials: 'include', headers, body: init.body === undefined ? undefined : JSON.stringify(init.body), cache: 'no-store' });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const SITES_API = '/admin/v1/sites';
const SITE_ID = /^grp_[a-f0-9]{20}$/;
export const newKey = (): string => `site-${crypto.randomUUID()}`;

export type SitesListResult = { kind: 'ok'; items: SiteRow[] } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type SiteChangeResult =
  | { kind: 'done'; site: SiteRow }
  | { kind: 'invalid' }
  | { kind: 'duplicate' }
  | { kind: 'too_many' }
  | { kind: 'invalid_transition' }
  | { kind: 'forbidden' }
  | { kind: 'session_ended' }
  | { kind: 'failed' };

const hintOf = (body: unknown): string | undefined => {
  const error = typeof body === 'object' && body !== null ? (body as { error?: unknown }).error : undefined;
  const hint = typeof error === 'object' && error !== null ? (error as { hint?: unknown }).hint : undefined;
  return typeof hint === 'string' ? hint : undefined;
};

function readChange(answer: { status: number; body: unknown }): SiteChangeResult {
  switch (answer.status) {
    case 200:
    case 201: {
      const site = readSite(answer.body);
      return site ? { kind: 'done', site } : { kind: 'failed' };
    }
    case 400:
    case 422:
      return { kind: 'invalid' };
    case 401:
      return { kind: 'session_ended' };
    case 403:
      return { kind: 'forbidden' };
    case 409: {
      const hint = hintOf(answer.body);
      return hint === 'duplicate_name' ? { kind: 'duplicate' } : hint === 'too_many' ? { kind: 'too_many' } : hint === 'invalid_transition' ? { kind: 'invalid_transition' } : { kind: 'failed' };
    }
    default:
      return { kind: 'failed' };
  }
}

/**
 * @class SitesService
 * @story US-TEN04-006
 * @subtask ST-TEN04-006-FE-02
 * @contract C-TEN04-01
 * @owasp A01 A03 AC-SEC-TEN-11-01
 * In plain words: the server decides every call again; an id that is not a group id is never sent.
 */
export class SitesService {
  constructor(
    private readonly transport: SitesTransport = fetchTransport,
    private readonly makeKey: () => string = newKey,
  ) {}

  async list(): Promise<SitesListResult> {
    const answer = await this.transport(SITES_API, { method: 'GET' });
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    const items = answer.status === 200 ? readSites(answer.body) : null;
    return items ? { kind: 'ok', items } : { kind: 'failed' };
  }

  async add(name: string): Promise<SiteChangeResult> {
    return readChange(await this.transport(SITES_API, { method: 'POST', body: { name }, idempotencyKey: this.makeKey() }));
  }

  async rename(siteId: string, name: string): Promise<SiteChangeResult> {
    if (!SITE_ID.test(siteId)) return { kind: 'failed' };
    return readChange(await this.transport(`${SITES_API}/${siteId}`, { method: 'PATCH', body: { name } }));
  }

  async setState(siteId: string, state: 'active' | 'deactivated'): Promise<SiteChangeResult> {
    if (!SITE_ID.test(siteId)) return { kind: 'failed' };
    return readChange(await this.transport(`${SITES_API}/${siteId}`, { method: 'PATCH', body: { state } }));
  }
}

export const sitesService = new SitesService();

/**
 * @file     src/features/platform-models/services/models.service.ts
 * @module   Platform models and parameters
 * @description
 *   ModelsService: read.
 *   In plain words: gets the models and parameters of the platform, or says why it could not.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-02
 * @contract C-PLT05-01
 * @owasp    A01 A03
 */
import { readModelsView } from '../types/models.types';
import type { ModelsView } from '../types/models.types';

export interface ModelsTransport {
  (path: string): Promise<{ status: number; body: unknown }>;
}

/** Same site, cookies included; status 0 means the server was not reached. */
export const fetchTransport: ModelsTransport = async (path) => {
  try {
    const response = await fetch(path, { method: 'GET', credentials: 'include', headers: { Accept: 'application/json' }, cache: 'no-store' });
    return { status: response.status, body: await response.json().catch(() => undefined) };
  } catch {
    return { status: 0, body: undefined };
  }
};

export const MODELS_API = '/admin/v1/platform/models';
export type ModelsResult = { kind: 'ok'; view: ModelsView } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };

/**
 * @class ModelsService
 * @story US-PLT05-001
 * @subtask ST-PLT05-001-FE-02
 * @contract C-PLT05-01
 * @owasp A01
 * In plain words: `read()` gives the view or the reason it could not be read; a 401 is a session that ended, a 403 a role that may not read.
 */
export class ModelsService {
  constructor(private readonly transport: ModelsTransport = fetchTransport) {}

  async read(): Promise<ModelsResult> {
    const answer = await this.transport(MODELS_API);
    if (answer.status === 401) return { kind: 'session_ended' };
    if (answer.status === 403) return { kind: 'forbidden' };
    const view = answer.status === 200 ? readModelsView(answer.body) : null;
    return view ? { kind: 'ok', view } : { kind: 'failed' };
  }
}

export const modelsService = new ModelsService();

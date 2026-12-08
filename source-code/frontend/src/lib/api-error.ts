/**
 * @file     src/lib/api-error.ts
 * @module   Front-end shared pieces
 * @description
 *   ApiError: what a failed call to the admin API gives the screen, read from the standard failure body.
 *   In plain words: a failed call becomes one error with a status, a code, a message, a hint and a request id; the screen shows only the message and the hint.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/lib/api-error.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-SEC01-015
 * @subtask  ST-SEC01-015-FE-01
 */

const SHORT = 300;
const CODE_FORM = /^[A-Z][A-Z0-9_]{1,63}$/;

export interface FieldIssue {
  field: string;
  rule: string;
}

/**
 * @class ApiError
 * @story US-SEC01-015
 * @subtask ST-SEC01-015-FE-01
 * In plain words: `ApiError.from(status, body)` never throws and never trusts the body: every part is checked and cut to a short
 * text; a body that is not the standard one gives a plain message by status. A field issue carries the field and the rule, never a value.
 */
export class ApiError extends Error {
  readonly status: number;
  readonly code: string;
  readonly hint: string;
  readonly requestId: string;
  readonly fields: FieldIssue[];

  constructor(status: number, code: string, message: string, hint = '', requestId = '', fields: FieldIssue[] = []) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
    this.code = code;
    this.hint = hint;
    this.requestId = requestId;
    this.fields = fields;
  }

  static from(status: number, body: unknown): ApiError {
    const error = isRecord(body) && isRecord(body.error) ? body.error : {};
    const code = typeof error.code === 'string' && CODE_FORM.test(error.code) ? error.code : 'ERROR';
    const message = text(error.message) || (status >= 500 ? 'Something went wrong on our side.' : 'The request was not accepted.');
    const requestId = isRecord(body) ? text(body.request_id, 64) : '';
    return new ApiError(status, code, message, text(error.hint), requestId, issues(error.fields));
  }
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function text(value: unknown, max = SHORT): string {
  return typeof value === 'string' ? Array.from(value).slice(0, max).join('') : '';
}

function issues(value: unknown): FieldIssue[] {
  if (!Array.isArray(value)) return [];
  return value
    .filter(isRecord)
    .slice(0, 50)
    .map((item) => ({ field: text(item.field, 64), rule: text(item.rule, 64) }))
    .filter((item) => item.field !== '');
}

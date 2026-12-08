/**
 * @file     src/lib/api-client.ts
 * @module   Front-end shared pieces
 * @description
 *   credentials included, console header on unsafe methods, no token in script;  reads the standard failure body.
 *   In plain words: credentials included, console header on unsafe methods, no token in script;  reads the standard failure body. Bodies are TODO steps; /dev fills them in.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-SEC-01
 * @lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
 * @pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/src/lib/api-client.ts
 * @lld-synced v0.1
 * @status   pseudo
 * @story    US-SEC01-015
 * @subtask  ST-SEC01-015-FE-01
 */

/**
 * @class ApiClient
 * @story US-SEC01-015
 * @subtask ST-SEC01-015-FE-01
 * In plain words: credentials included, console header on unsafe methods, no token in script;  reads the standard failure body.
 */
export function request(path, init) {
  // TODO: step 1: `credentials: include`, no token read or stored; `X-FDAPI-Console` header on unsafe methods
  // TODO: step 2: Turn a non-2xx body into `ApiError` from the standard body; show only `error.message` and `hint`
  throw new Error("not built");
}

export function from(body) {
  // TODO: steps as the LLD says
  throw new Error("not built");
}


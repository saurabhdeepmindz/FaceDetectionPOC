/**
 * @file     src/features/auth/utils/linkTokenUtil.ts
 * @module   Sign-in
 * @description
 *   Takes the one-time link value out of the address.
 *   In plain words: `takeLinkToken` reads `?token=` once, removes it from the address bar and the history at once, and returns it only when it has the shape of a link value; it is never logged or stored.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @lld-file docs/modules/LGN/lld/EPIC-LGN-01/LLD-EPIC-LGN-01-admin-sign-in-and-recovery-v0.1.md
 * @pseudo-source docs/modules/LGN/lld/EPIC-LGN-01/pseudo-code/src/features/auth/utils/linkTokenUtil.ts
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-018
 * @subtask  ST-LGN01-018-FE-08
 * @contract C-LGN01-06
 * @owasp   A07 AC-SEC-LGN-01-07
 */

const TOKEN = /^[A-Za-z0-9_-]{43,200}$/;

export interface AddressWindow {
  location: { search: string; pathname: string; hash: string };
  history: { replaceState: (data: unknown, unused: string, url?: string | null) => void };
}

/**
 * @class linkTokenUtil
 * @story US-LGN01-018
 * @subtask ST-LGN01-018-FE-08
 * @owasp A07 AC-SEC-LGN-01-07
 * In plain words: the value is read from the address once; the address is rewritten without it (history entry replaced, so Back does not bring it back);
 * an odd or missing value gives `null` and the caller shows the invalid link without a call.
 */
export function takeLinkToken(win: AddressWindow = window): string | null {
  const params = new URLSearchParams(win.location.search);
  const raw = params.get('token');
  if (params.has('token')) win.history.replaceState(null, '', win.location.pathname + win.location.hash);
  return raw !== null && TOKEN.test(raw) ? raw : null;
}

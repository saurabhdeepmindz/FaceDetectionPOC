/**
 * @file     src/features/api-keys/components/KeysRoute/KeysRoute.tsx
 * @module   ApiKeys
 * @description
 *   The API keys route.
 *   In plain words: the page and the hook together; an ended session opens the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-05
 * @contract C-TEN05-01
 */
import { useEffect } from 'react';

import { useKeys } from '../../hooks/useKeys';
import type { KeysService } from '../../services/keys.service';
import { KeysPage } from '../KeysPage';

export interface KeysRouteProps {
  onSessionEnded: () => void;
  service?: Pick<KeysService, 'list' | 'create' | 'revoke'>;
}

/**
 * @class KeysRoute
 * @story US-TEN05-001
 * @subtask ST-TEN05-001-FE-05
 * @contract C-TEN05-01
 */
export function KeysRoute({ onSessionEnded, service }: KeysRouteProps) {
  const { state, createOutcome, created, revokes, create, revoke, closeSecret, reload } = useKeys(service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return <KeysPage state={state} createOutcome={createOutcome} created={created} revokes={revokes} onCreate={(l, s) => void create(l, s)} onRevoke={(id) => void revoke(id)} onCloseSecret={closeSecret} onRetry={() => void reload()} />;
}

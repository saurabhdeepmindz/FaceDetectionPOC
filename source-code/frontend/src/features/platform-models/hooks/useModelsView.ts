/**
 * @file     src/features/platform-models/hooks/useModelsView.ts
 * @module   Platform models and parameters
 * @description
 *   useModelsView: read.
 *   In plain words: loading, then the view, or the reason it could not be read; retry reads again.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-03
 * @contract C-PLT05-01
 * @owasp    A01 A03
 */
import { useCallback, useEffect, useState } from 'react';

import { modelsService } from '../services/models.service';
import type { ModelsService } from '../services/models.service';
import type { ModelsView } from '../types/models.types';

export type ModelsState = { kind: 'loading' } | { kind: 'ready'; view: ModelsView } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };

/**
 * @class useModelsView
 * @story US-PLT05-001
 * @subtask ST-PLT05-001-FE-03
 * @contract C-PLT05-01
 * @owasp A01
 * In plain words: `state` is loading, ready with the view, or the reason it could not be read; `retry` reads again.
 */
export function useModelsView(service: Pick<ModelsService, 'read'> = modelsService) {
  const [state, setState] = useState<ModelsState>({ kind: 'loading' });
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    service
      .read()
      .then((r) => {
        if (!live) return;
        setState(r.kind === 'ok' ? { kind: 'ready', view: r.view } : { kind: r.kind });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, attempt]);
  const retry = useCallback(() => setAttempt((n) => n + 1), []);
  return { state, retry };
}

/**
 * @file     src/features/platform-models/components/PlatformModelsRoute/PlatformModelsRoute.tsx
 * @module   Platform models and parameters
 * @description
 *   The Models and Parameters route.
 *   In plain words: the page and the hook together; an ended session opens the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-06
 * @contract C-PLT05-01
 * @owasp    A01 A03
 */
import { useEffect } from 'react';

import { useModelsView } from '../../hooks/useModelsView';
import type { ModelsService } from '../../services/models.service';
import { PlatformModelsPage } from '../PlatformModelsPage';

export interface PlatformModelsRouteProps {
  onSessionEnded: () => void;
  service?: Pick<ModelsService, 'read'>;
}

/**
 * @class PlatformModelsRoute
 * @story US-PLT05-001
 * @subtask ST-PLT05-001-FE-06
 * @contract C-PLT05-01
 */
export function PlatformModelsRoute({ onSessionEnded, service }: PlatformModelsRouteProps) {
  const { state, retry } = useModelsView(service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return <PlatformModelsPage state={state} onRetry={retry} />;
}

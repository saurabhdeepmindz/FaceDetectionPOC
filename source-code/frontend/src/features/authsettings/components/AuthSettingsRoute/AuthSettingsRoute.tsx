/**
 * @file     src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.tsx
 * @module   Sign-in settings
 * @description
 *   Connects the Sign-in Settings screen to its data.
 *   In plain words: reads through the hook and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-05
 * @contract C-LGN01-05
 */
import { useEffect } from 'react';

import { useAuthSettings } from '../../hooks/useAuthSettings';
import type { AuthSettingsService } from '../../services/authsettings.service';
import { AuthSettingsPage } from '../AuthSettingsPage';

export interface AuthSettingsRouteProps {
  onSessionEnded: () => void;
  service?: Pick<AuthSettingsService, 'read' | 'change'>;
}

/**
 * @class AuthSettingsRoute
 * @story US-LGN01-005
 * @subtask ST-LGN01-005-FE-05
 * @contract C-LGN01-05
 */
export function AuthSettingsRoute({ onSessionEnded, service }: AuthSettingsRouteProps) {
  const a = useAuthSettings(service);
  useEffect(() => {
    if (a.state.kind === 'session_ended') onSessionEnded();
  }, [a.state.kind, onSessionEnded]);
  return <AuthSettingsPage state={a.state} note={a.note} busy={a.busy} onSave={a.save} onRetry={a.retry} />;
}

/**
 * @file     src/features/devices/components/DevicesRoute/DevicesRoute.tsx
 * @module   Device registry
 * @description
 *   Connects the Devices screen to its data.
 *   In plain words: reads through the hook and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API10-003, US-API10-005
 * @subtask  ST-API10-003-FE-06
 * @contract C-API10-03
 */
import { useEffect } from 'react';

import { useDevices } from '../../hooks/useDevices';
import type { DevicesService } from '../../services/devices.service';
import { DevicesPage } from '../DevicesPage';

export interface DevicesRouteProps {
  onSessionEnded: () => void;
  service?: Pick<DevicesService, 'list' | 'register' | 'rename' | 'revoke' | 'newCode' | 'setLimit'>;
}

/**
 * @class DevicesRoute
 * @story US-API10-003
 * @subtask ST-API10-003-FE-06
 * @contract C-API10-03
 */
export function DevicesRoute({ onSessionEnded, service }: DevicesRouteProps) {
  const d = useDevices(service);
  useEffect(() => {
    if (d.state.kind === 'session_ended') onSessionEnded();
  }, [d.state.kind, onSessionEnded]);
  return <DevicesPage state={d.state} issued={d.issued} problem={d.problem} busy={d.busy} onAdd={d.add} onRename={d.rename} onRevoke={d.revoke} onNewCode={d.newCode} onSetLimit={d.setLimit} onDismiss={d.dismiss} onRetry={d.retry} />;
}

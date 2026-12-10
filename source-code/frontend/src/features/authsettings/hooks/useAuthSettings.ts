/**
 * @file     src/features/authsettings/hooks/useAuthSettings.ts
 * @module   Sign-in settings
 * @description
 *   The state of the Sign-in Settings page.
 *   In plain words: reads the settings, saves a change once at a time and keeps the answer.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-005
 * @subtask  ST-LGN01-005-FE-03
 * @contract C-LGN01-05
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { authSettingsService } from '../services/authsettings.service';
import type { AuthSettingsService } from '../services/authsettings.service';
import type { AuthSettingsAnswer } from '../types/authsettings.types';

export type SettingsState = { kind: 'loading' } | { kind: 'ready'; data: AuthSettingsAnswer } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'failed' };
export type SaveNote = { kind: 'none' } | { kind: 'saved'; changed: number } | { kind: 'error'; error: string };
type Service = Pick<AuthSettingsService, 'read' | 'change'>;

/**
 * @class useAuthSettings
 * @story US-LGN01-005
 * @subtask ST-LGN01-005-FE-03
 * @contract C-LGN01-05
 * @owasp A01
 * In plain words: `save` sends the numbers that differ and shows the answer; a second save at the same moment is ignored.
 */
export function useAuthSettings(service: Service = authSettingsService) {
  const [state, setState] = useState<SettingsState>({ kind: 'loading' });
  const [note, setNote] = useState<SaveNote>({ kind: 'none' });
  const [busy, setBusy] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const working = useRef(false);

  useEffect(() => {
    let live = true;
    service
      .read()
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') setState({ kind: 'ready', data: r.data });
        else setState({ kind: r.kind === 'forbidden' || r.kind === 'session_ended' ? r.kind : 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, attempt]);

  const retry = useCallback(() => {
    setState({ kind: 'loading' });
    setAttempt((n) => n + 1);
  }, []);

  const save = useCallback(
    async (values: Record<string, number>): Promise<boolean> => {
      if (working.current) return false;
      working.current = true;
      setBusy(true);
      setNote({ kind: 'none' });
      try {
        const r = await service.change(values);
        if (r.kind === 'ok') {
          setState({ kind: 'ready', data: r.data });
          setNote({ kind: 'saved', changed: r.data.changed.length });
          return true;
        }
        if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else setNote({ kind: 'error', error: r.kind });
        return false;
      } catch {
        setNote({ kind: 'error', error: 'failed' });
        return false;
      } finally {
        working.current = false;
        setBusy(false);
      }
    },
    [service],
  );

  return { state, note, busy, save, retry };
}

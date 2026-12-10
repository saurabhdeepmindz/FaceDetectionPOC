/**
 * @file     src/features/monitoring/hooks/useAuditLog.ts
 * @module   Audit log
 * @description
 *   useAuditLog: the filters, the rows shown, one check opened and the export.
 *   In plain words: reads the first page when the filters are applied, adds the next page on request, keeps the newest answer only and runs one export at a time.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-07
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask  ST-TEN07-002-FE-03
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 */
import { useCallback, useEffect, useRef, useState } from 'react';

import { auditLogService } from '../services/auditLog.service';
import type { AuditLogService } from '../services/auditLog.service';
import { EMPTY_FILTER } from '../types/auditLog.types';
import type { LogDetail, LogFilter, LogPage, LogRow } from '../types/auditLog.types';

export type LogState = { kind: 'loading' } | { kind: 'ready'; page: LogPage } | { kind: 'forbidden' } | { kind: 'session_ended' } | { kind: 'invalid' } | { kind: 'failed' };
export type DetailState = { kind: 'closed' } | { kind: 'loading'; id: string } | { kind: 'ready'; detail: LogDetail } | { kind: 'not_found' } | { kind: 'failed' };
export type LogExportNote = { kind: 'busy' } | { kind: 'ok' } | { kind: 'error'; error: string };

type Service = Pick<AuditLogService, 'page' | 'detail' | 'exportCsv'>;

/**
 * @class useAuditLog
 * @story US-TEN07-002, US-TEN07-003, US-TEN07-004
 * @subtask ST-TEN07-002-FE-03
 * @contract C-TEN07-01, C-TEN07-02, C-TEN07-03
 * @owasp A01
 * In plain words: `apply` reads again with the typed filters; `loadMore` adds the next rows; `open` shows one check; `exportLog` hands the CSV of the applied filters to `save`.
 */
export function useAuditLog(save: (text: string, filename: string) => void, service: Service = auditLogService) {
  const [draft, setDraft] = useState<LogFilter>(EMPTY_FILTER);
  const [applied, setApplied] = useState<LogFilter>(EMPTY_FILTER);
  const [state, setState] = useState<LogState>({ kind: 'loading' });
  const [rows, setRows] = useState<LogRow[]>([]);
  const [cursor, setCursor] = useState<string | null>(null);
  const [more, setMore] = useState<'idle' | 'loading' | 'failed'>('idle');
  const [detail, setDetail] = useState<DetailState>({ kind: 'closed' });
  const [note, setNote] = useState<LogExportNote | null>(null);
  const [attempt, setAttempt] = useState(0);
  const busy = useRef(false);
  const reading = useRef(false);
  const newest = useRef(0);

  useEffect(() => {
    let live = true;
    setState({ kind: 'loading' });
    setRows([]);
    setCursor(null);
    setMore('idle');
    setDetail({ kind: 'closed' });
    service
      .page(applied)
      .then((r) => {
        if (!live) return;
        if (r.kind === 'ok') {
          setRows(r.page.rows);
          setCursor(r.page.next_cursor);
          setState({ kind: 'ready', page: r.page });
        } else if (r.kind === 'forbidden' || r.kind === 'session_ended' || r.kind === 'invalid') setState({ kind: r.kind });
        else setState({ kind: 'failed' });
      })
      .catch(() => {
        if (live) setState({ kind: 'failed' });
      });
    return () => {
      live = false;
    };
  }, [service, applied, attempt]);

  const apply = useCallback(() => {
    setNote(null);
    setApplied({ ...draft });
    setAttempt((n) => n + 1);
  }, [draft]);
  const clear = useCallback(() => {
    setNote(null);
    setDraft(EMPTY_FILTER);
    setApplied(EMPTY_FILTER);
    setAttempt((n) => n + 1);
  }, []);
  const retry = useCallback(() => setAttempt((n) => n + 1), []);

  const loadMore = useCallback(async (): Promise<void> => {
    if (reading.current || cursor === null || state.kind !== 'ready') return;
    reading.current = true;
    setMore('loading');
    try {
      const r = await service.page(applied, cursor);
      if (r.kind === 'ok') {
        setRows((now) => [...now, ...r.page.rows]);
        setCursor(r.page.next_cursor);
        setMore('idle');
      } else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
      else setMore('failed');
    } catch {
      setMore('failed');
    } finally {
      reading.current = false;
    }
  }, [service, applied, cursor, state.kind]);

  const open = useCallback(
    async (id: string): Promise<void> => {
      const mine = ++newest.current;
      setDetail({ kind: 'loading', id });
      try {
        const r = await service.detail(id);
        if (mine !== newest.current) return;
        if (r.kind === 'ok') setDetail({ kind: 'ready', detail: r.detail });
        else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
        else setDetail({ kind: r.kind === 'not_found' ? 'not_found' : 'failed' });
      } catch {
        if (mine === newest.current) setDetail({ kind: 'failed' });
      }
    },
    [service],
  );
  const closeDetail = useCallback(() => {
    newest.current += 1;
    setDetail({ kind: 'closed' });
  }, []);

  const exportLog = useCallback(async (): Promise<void> => {
    if (busy.current || state.kind !== 'ready') return;
    busy.current = true;
    setNote({ kind: 'busy' });
    try {
      const r = await service.exportCsv(applied);
      if (r.kind === 'ok') {
        save(r.text, r.filename);
        setNote({ kind: 'ok' });
      } else if (r.kind === 'session_ended') setState({ kind: 'session_ended' });
      else setNote({ kind: 'error', error: r.kind });
    } catch {
      setNote({ kind: 'error', error: 'failed' });
    } finally {
      busy.current = false;
    }
  }, [service, applied, state.kind, save]);

  return { state, rows, hasMore: cursor !== null, more, detail, note, draft, setDraft, apply, clear, retry, loadMore, open, closeDetail, exportLog };
}

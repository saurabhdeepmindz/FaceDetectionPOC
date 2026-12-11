/**
 * @file     src/features/monitoring/components/AuditTrailPanel/AuditTrailPanel.tsx
 * @module   Tenant dashboard
 * @description
 *   The recent checks on the Tenant Dashboard, with the person and the match percentage.
 *   In plain words: a short list of the latest checks (time, who, how it ended, how close the match was, how long it took) with quick filters (All, Passed, Spoof, Roaming), a search box and a click-to-open row; the full Audit Log stays one click away.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-030, US-TEN01-031
 * @subtask  ST-TEN01-030-FE-01
 * @contract C-TEN01-30
 */
import { useCallback, useEffect, useState } from 'react';

import { Button } from '../../../../components/ui/Button';
import { auditLogService } from '../../services/auditLog.service';
import type { AuditLogService } from '../../services/auditLog.service';
import { EMPTY_FILTER } from '../../types/auditLog.types';
import type { LogRow } from '../../types/auditLog.types';

export const TRAIL_TEXT = {
  title: 'Recent checks',
  intro: 'The latest checks with the person and how close the match was. Names come from your own directory.',
  kinds: [['', 'All'], ['passed', 'Passed'], ['spoof', 'Spoof'], ['roaming', 'Roaming']] as const,
  search: 'Search by name, ID or request',
  searchGo: 'Search',
  loading: 'Loading recent checks\u2026',
  empty: 'No checks match.',
  failed: 'The recent checks could not be loaded.',
  retry: 'Try again',
  invalid: 'Use letters, numbers, spaces, dots, dashes or @ only.',
  full: 'Open the full Audit Log',
  unknown: 'Not recognised',
  head: ['Time (IST)', 'Person', 'Status', 'Detail', 'Response'],
  statuses: { matched: 'Verified', not_matched: 'No match', refused: 'Refused', spoof: 'Spoof blocked' } as Record<string, string>,
  detail: (r: LogRow): string => (r.match_percent != null ? `${r.match_percent}% match \u00b7 ${r.call}` : r.reason_code ?? r.call),
  ms: (v: number | null): string => (v === null ? '\u2014' : `${Math.round(v)} ms`),
  clock: (iso: string): string => {
    const at = new Date(iso);
    return Number.isNaN(at.getTime()) ? iso : new Date(at.getTime() + 5.5 * 3600 * 1000).toISOString().slice(5, 16).replace('T', ' ');
  },
} as const;

export interface AuditTrailPanelProps {
  service?: Pick<AuditLogService, 'page'>;
  onSessionEnded: () => void;
  onOpenFull?: () => void;
}

type View = { kind: 'loading' } | { kind: 'ready'; rows: LogRow[] } | { kind: 'failed' } | { kind: 'invalid' };

/**
 * @class AuditTrailPanel
 * @story US-TEN01-030
 * @subtask ST-TEN01-030-FE-01
 * @contract C-TEN01-30
 * @owasp A01 A03
 * In plain words: reads only; the person and name are shown as text; a search that is not plain words is refused before any call.
 */
export function AuditTrailPanel({ service = auditLogService, onSessionEnded, onOpenFull }: AuditTrailPanelProps) {
  const [kind, setKind] = useState('');
  const [draft, setDraft] = useState('');
  const [search, setSearch] = useState('');
  const [view, setView] = useState<View>({ kind: 'loading' });
  const [open, setOpen] = useState<string | null>(null);
  const [tick, setTick] = useState(0);

  const load = useCallback(async () => {
    setView({ kind: 'loading' });
    const answer = await service.page({ ...EMPTY_FILTER, kind, search }, null, 10);
    if (answer.kind === 'ok') setView({ kind: 'ready', rows: answer.page.rows });
    else if (answer.kind === 'session_ended') onSessionEnded();
    else setView({ kind: answer.kind === 'invalid' ? 'invalid' : 'failed' });
  }, [service, kind, search, onSessionEnded]);

  useEffect(() => {
    void load();
  }, [load, tick]);

  return (
    <div className="card" data-testid="audit-trail">
      <div className="card-body">
        <h2>{TRAIL_TEXT.title}</h2>
        <p className="help">{TRAIL_TEXT.intro}</p>
        <div role="group" aria-label={TRAIL_TEXT.title} style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          {TRAIL_TEXT.kinds.map(([value, label]) => (
            <Button key={label} small variant={kind === value ? 'primary' : 'outline'} onClick={() => setKind(value)}>{label}</Button>
          ))}
        </div>
        <form
          data-testid="audit-trail-search"
          onSubmit={(e) => {
            e.preventDefault();
            setSearch(draft.trim());
          }}
        >
          <label htmlFor="trail-search">{TRAIL_TEXT.search}</label>{' '}
          <input id="trail-search" value={draft} maxLength={60} onChange={(e) => setDraft(e.target.value)} />{' '}
          <Button type="submit" small variant="outline">{TRAIL_TEXT.searchGo}</Button>
        </form>
        {view.kind === 'loading' ? <p data-testid="trail-loading">{TRAIL_TEXT.loading}</p> : null}
        {view.kind === 'invalid' ? <p className="alert warning" data-testid="trail-invalid">{TRAIL_TEXT.invalid}</p> : null}
        {view.kind === 'failed' ? (
          <p className="alert danger" data-testid="trail-failed">{TRAIL_TEXT.failed} <Button variant="text" small onClick={() => setTick((t) => t + 1)}>{TRAIL_TEXT.retry}</Button></p>
        ) : null}
        {view.kind === 'ready' && view.rows.length === 0 ? <p className="help" data-testid="trail-empty">{TRAIL_TEXT.empty}</p> : null}
        {view.kind === 'ready' && view.rows.length > 0 ? (
          <table className="table">
            <thead>
              <tr>{TRAIL_TEXT.head.map((h) => <th key={h} scope="col">{h}</th>)}</tr>
            </thead>
            <tbody>
              {view.rows.map((r) => (
                <tr key={r.check_id} data-testid="trail-row" aria-expanded={open === r.check_id} onClick={() => setOpen(open === r.check_id ? null : r.check_id)} style={{ cursor: 'pointer' }}>
                  <td>{TRAIL_TEXT.clock(r.time)}</td>
                  <td>{r.person ? (r.person.name ?? r.person.id) : TRAIL_TEXT.unknown}{r.person?.name ? <span className="help"> ({r.person.id})</span> : null}</td>
                  <td>{TRAIL_TEXT.statuses[r.outcome] ?? r.outcome}</td>
                  <td>{TRAIL_TEXT.detail(r)}{open === r.check_id ? <span className="help" data-testid="trail-more"> · request {r.check_id} · {r.group} · {r.photos} photo(s){r.device ? ` · ${r.device}` : ''}</span> : null}</td>
                  <td>{TRAIL_TEXT.ms(r.total_ms)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : null}
        {onOpenFull ? <Button variant="text" small onClick={onOpenFull}>{TRAIL_TEXT.full}</Button> : null}
      </div>
    </div>
  );
}

/**
 * @file     src/features/monitoring/components/PanelCard/PanelCard.tsx
 * @module   Tenant dashboard
 * @description
 *   PanelCard: the frame of every dashboard panel.
 *   In plain words: a title, a switch between graph and table (the same figures, no second call), and Export CSV with its outcome in words.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-012, US-TEN01-013
 * @subtask  ST-TEN01-012-FE-01
 * @contract C-TEN01-04, C-TEN01-05
 */
import { useState } from 'react';
import type { ReactNode } from 'react';

import { Button } from '../../../../components/ui/Button';
import { DASHBOARD_TEXT as T } from '../../constants/dashboard.constants';
import type { PanelNote } from '../../hooks/useDashboard';
import type { PanelMetric } from '../../types/kpis.types';

export interface PanelCardProps {
  metric: PanelMetric;
  note: PanelNote | null;
  onExport: (metric: PanelMetric) => void;
  graph: ReactNode;
  table: ReactNode;
}

/**
 * @class PanelCard
 * @story US-TEN01-012, US-TEN01-013
 * @subtask ST-TEN01-012-FE-01
 * @contract C-TEN01-04, C-TEN01-05
 * @owasp A03
 * In plain words: only this panel's own note is shown; text from the server is drawn as text.
 */
export function PanelCard({ metric, note, onExport, graph, table }: PanelCardProps) {
  const [view, setView] = useState<'graph' | 'table'>('graph');
  const mine = note && note.metric === metric ? note : null;
  const busy = mine?.kind === 'busy';
  return (
    <div className="card" data-testid={`panel-${metric}`}>
      <div className="card-body">
        <h2>{T.panels[metric]}</h2>
        <div role="group" aria-label={`${T.panels[metric]} view`}>
          <Button variant={view === 'graph' ? 'primary' : 'outline'} small aria-pressed={view === 'graph'} onClick={() => setView('graph')}>{T.graph}</Button>{' '}
          <Button variant={view === 'table' ? 'primary' : 'outline'} small aria-pressed={view === 'table'} onClick={() => setView('table')}>{T.table}</Button>{' '}
          <Button variant="outline" small busy={busy} disabled={busy} aria-label={`${T.export}: ${T.panels[metric]}`} onClick={() => onExport(metric)}>{busy ? T.exporting : T.export}</Button>
        </div>
        {mine?.kind === 'ok' ? <div className="help" role="status" data-testid={`panel-note-${metric}`}>{T.exported}</div> : null}
        {mine?.kind === 'error' ? <div className="alert danger" role="alert" data-testid={`panel-note-${metric}`}>{T.exportErrors[mine.error] ?? T.exportErrors.failed}</div> : null}
        {view === 'graph' ? graph : table}
      </div>
    </div>
  );
}

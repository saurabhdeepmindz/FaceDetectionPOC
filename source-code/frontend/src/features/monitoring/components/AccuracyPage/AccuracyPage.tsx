/**
 * @file     src/features/monitoring/components/AccuracyPage/AccuracyPage.tsx
 * @module   Accuracy and speed dashboard
 * @description
 *   The Accuracy and Speed Dashboard screen.
 *   In plain words: the table of eight parameters against their targets, the two curves and the speed by step; each panel switches between graph and table and exports its own CSV.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-009, US-TEN10-010, US-TEN10-011, US-TEN10-012, US-TEN10-013, US-TEN10-014
 * @subtask  ST-TEN10-009-FE-05
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 */
import { useState } from 'react';
import type { ReactNode } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { ACCURACY_TEXT as T } from '../../constants/accuracy.constants';
import type { AccuracyNote, AccuracyState } from '../../hooks/useAccuracy';
import type { AccuracyPanel, ParameterRow } from '../../types/accuracy.types';
import { AccuracyChart } from '../AccuracyChart';

export interface AccuracyPageProps {
  state: AccuracyState;
  isViewer: boolean;
  note: AccuracyNote | null;
  onRefresh: () => void;
  onExport: (panel: AccuracyPanel) => void;
}

interface PanelProps {
  panel: AccuracyPanel;
  title: string;
  help: string;
  note: AccuracyNote | null;
  onExport: (p: AccuracyPanel) => void;
  graph: ReactNode;
  table: ReactNode;
}

function Panel({ panel, title, help, note, onExport, graph, table }: PanelProps) {
  const [view, setView] = useState<'graph' | 'table'>('graph');
  const mine = note && note.panel === panel ? note : null;
  const busy = mine?.kind === 'busy';
  return (
    <div className="card" data-testid={`accuracy-panel-${panel}`}>
      <div className="card-body">
        <h2>{title}</h2>
        {help ? <p className="help">{help}</p> : null}
        <div role="group" aria-label={`${title} view`}>
          <Button variant={view === 'graph' ? 'primary' : 'outline'} small aria-pressed={view === 'graph'} onClick={() => setView('graph')}>{T.graph}</Button>{' '}
          <Button variant={view === 'table' ? 'primary' : 'outline'} small aria-pressed={view === 'table'} onClick={() => setView('table')}>{T.table}</Button>{' '}
          <Button variant="outline" small busy={busy} disabled={busy} aria-label={`${T.export}: ${title}`} onClick={() => onExport(panel)}>{busy ? T.exporting : T.export}</Button>
        </div>
        {mine?.kind === 'ok' ? <div className="help" role="status" data-testid={`accuracy-note-${panel}`}>{T.exported}</div> : null}
        {mine?.kind === 'error' ? <div className="alert danger" role="alert" data-testid={`accuracy-note-${panel}`}>{T.exportErrors[mine.error] ?? T.exportErrors.failed}</div> : null}
        {view === 'graph' ? graph : table}
      </div>
    </div>
  );
}

function Rows({ head, rows, empty }: { head: readonly string[]; rows: (string | number)[][]; empty: string }) {
  if (rows.length === 0) return <p className="help">{empty}</p>;
  return (
    <table className="table">
      <thead>
        <tr>{head.map((h) => <th key={h} scope="col">{h}</th>)}</tr>
      </thead>
      <tbody>
        {rows.map((r) => (
          <tr key={String(r[0])} data-testid="accuracy-table-row">{r.map((c, i) => <td key={`${r[0]}-${head[i]}`}>{c}</td>)}</tr>
        ))}
      </tbody>
    </table>
  );
}

function ParameterTable({ rows }: { rows: ParameterRow[] }) {
  return (
    <table className="table" data-testid="accuracy-parameters">
      <thead>
        <tr>{T.parametersColumns.map((h) => <th key={h} scope="col">{h}</th>)}</tr>
      </thead>
      <tbody>
        {rows.map((r) => (
          <tr key={r.key} data-testid={`parameter-${r.key}`}>
            <td>{r.name}</td>
            <td>{T.value(r.value, r.unit)}</td>
            <td>{r.target}</td>
            <td data-testid={`status-${r.key}`}><span aria-hidden="true">{T.shape[r.status]}</span> {T.status[r.status]}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

function StepBars({ steps, total }: { steps: { step: string; avg_ms: number }[]; total: number }) {
  if (steps.length === 0) return <p className="help">{T.noSteps}</p>;
  const top = Math.max(1, total, ...steps.map((s) => s.avg_ms));
  const rows = [...steps.map((s) => ({ name: s.step, ms: s.avg_ms })), { name: T.stepsTotal, ms: total }];
  return (
    <ul style={{ listStyle: 'none', padding: 0 }}>
      {rows.map((s) => (
        <li key={s.name} data-testid="step-row">
          <span>{s.name}</span> <strong>{T.ms(s.ms)}</strong>
          <progress value={s.ms} max={top} aria-label={s.name} />
        </li>
      ))}
    </ul>
  );
}

/**
 * @class AccuracyPage
 * @story US-TEN10-009 to US-TEN10-014
 * @subtask ST-TEN10-009-FE-05
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 * @owasp A01 A03
 * In plain words: a status is a word and a shape, never colour alone; nothing on this page changes anything; text from the server is shown as text.
 */
export function AccuracyPage(p: AccuracyPageProps) {
  const ready = p.state.kind === 'ready' ? p.state : null;
  const run = ready?.parameters.source_line ?? null;
  const steps = ready?.steps;
  const stepRows = steps ? [...steps.steps.map((s) => [s.step, T.ms(s.avg_ms)]), ...(steps.steps.length ? [[T.stepsTotal, T.ms(steps.total_ms)]] : [])] : [];
  return (
    <section data-testid="accuracy-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      {p.isViewer ? <Alert kind="info" testId="accuracy-viewer">{T.viewer}</Alert> : null}
      {p.state.kind === 'loading' ? <p data-testid="accuracy-loading">{T.loading}</p> : null}
      {p.state.kind === 'forbidden' ? <Alert kind="danger" testId="accuracy-forbidden">{T.forbidden}</Alert> : null}
      {p.state.kind === 'failed' ? (
        <Alert kind="danger" testId="accuracy-failed">
          {T.loadFailed}{' '}
          <Button variant="text" small onClick={p.onRefresh}>{T.retry}</Button>
        </Alert>
      ) : null}
      {ready && steps ? (
        <>
          {run ? <p className="help" data-testid="accuracy-source">{T.source(run.run_date, run.dataset, run.model_version)}</p> : null}
          {!run ? (
            <div className="card" data-testid="accuracy-norun">
              <div className="card-body">
                <h2>{T.noRunTitle}</h2>
                <p className="help">{T.noRunHelp}</p>
              </div>
            </div>
          ) : null}
          {run && ready.parameters.older_than_90_days ? <Alert kind="warning" testId="accuracy-old">{T.oldRun(run.run_date)}</Alert> : null}
          <Panel panel="parameters" title={T.parametersTitle} help="" note={p.note} onExport={p.onExport} graph={<ParameterTable rows={ready.parameters.parameters} />} table={<ParameterTable rows={ready.parameters.parameters} />} />
          <Panel
            panel="threshold"
            title={T.thresholdTitle}
            help={T.thresholdHelp}
            note={p.note}
            onExport={p.onExport}
            graph={
              ready.evaluations.threshold_curve.length === 0 ? (
                <p className="help">{T.noCurve}</p>
              ) : (
                <AccuracyChart label={T.thresholdTitle} names={['FAR', 'FRR']} points={ready.evaluations.threshold_curve.map((c) => ({ x: c.x, a: c.far, b: c.frr }))} mark={{ x: ready.evaluations.chosen_threshold, text: T.thresholdChosen(ready.evaluations.chosen_threshold) }} />
              )
            }
            table={<Rows head={T.thresholdColumns} rows={ready.evaluations.threshold_curve.map((c) => [c.x, c.far, c.frr])} empty={T.noCurve} />}
          />
          <Panel
            panel="spoof"
            title={T.spoofTitle}
            help={T.spoofHelp}
            note={p.note}
            onExport={p.onExport}
            graph={ready.evaluations.spoof_curve.length === 0 ? <p className="help">{T.noCurve}</p> : <AccuracyChart label={T.spoofTitle} names={['APCER', 'BPCER']} points={ready.evaluations.spoof_curve.map((c) => ({ x: c.x, a: c.apcer, b: c.bpcer }))} />}
            table={<Rows head={T.spoofColumns} rows={ready.evaluations.spoof_curve.map((c) => [c.x, c.apcer, c.bpcer])} empty={T.noCurve} />}
          />
          <Panel panel="steps" title={T.stepsTitle} help={T.stepsHelp} note={p.note} onExport={p.onExport} graph={<StepBars steps={steps.steps} total={steps.total_ms} />} table={<Rows head={T.stepsColumns} rows={stepRows} empty={T.noSteps} />} />
        </>
      ) : null}
    </section>
  );
}

/**
 * @file     src/features/reports/components/ReportsRoute/ReportsRoute.tsx
 * @module   Reports
 * @description
 *   The Reports page and its route.
 *   In plain words: a tenant Administrator chooses a report and a period and saves the CSV on this computer; an ended session opens the Session ended page; nothing is kept.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API06-001
 * @subtask  ST-API06-001-FE-03
 * @contract C-API06-01
 */
import { useCallback, useEffect, useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { REPORTS_TEXT as T, REPORT_TYPES } from '../../constants/reports.constants';
import { ReportJobsPanel } from '../ReportJobsPanel';
import { reportsService } from '../../services/reports.service';
import type { ReportJobsService } from '../../services/reportJobs.service';
import type { Gate, ReportsService } from '../../services/reports.service';

type ReportJobsPanelService = Pick<ReportJobsService, 'request' | 'list' | 'fetchFile' | 'addSchedule' | 'schedules' | 'removeSchedule'>;

export interface ReportsRouteProps {
  onSessionEnded: () => void;
  service?: Pick<ReportsService, 'download' | 'gates'>;
  jobs?: ReportJobsPanelService;
  /** Hands the CSV to the browser; replaced in tests. */
  save?: (text: string, filename: string) => void;
}

/** Offers the text as a file to download; nothing is kept. */
export function downloadAsFile(text: string, filename: string): void {
  const url = URL.createObjectURL(new Blob([text], { type: 'text/csv;charset=utf-8' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

/**
 * @class ReportsRoute
 * @story US-API06-001
 * @subtask ST-API06-001-FE-03
 * @contract C-API06-01
 * @owasp A01
 * In plain words: one form and one button; every refusal is shown as plain text.
 */
export function ReportsRoute({ onSessionEnded, service = reportsService, jobs, save = downloadAsFile }: ReportsRouteProps) {
  const [type, setType] = useState<string>(REPORT_TYPES[0]);
  const [from, setFrom] = useState('');
  const [to, setTo] = useState('');
  const [gate, setGate] = useState('');
  const [gates, setGates] = useState<Gate[]>([]);
  const [busy, setBusy] = useState(false);
  const [note, setNote] = useState<{ ok: boolean; text: string } | null>(null);
  const [ended, setEnded] = useState(false);
  const endSession = useCallback(() => setEnded(true), []);
  useEffect(() => {
    if (ended) onSessionEnded();
  }, [ended, onSessionEnded]);
  useEffect(() => {
    let live = true;
    void service.gates().then((list) => {
      if (live) setGates(list);
    });
    return () => {
      live = false;
    };
  }, [service]);

  async function run() {
    setBusy(true);
    setNote(null);
    const result = await service.download(type, from, to, gate);
    setBusy(false);
    if (result.kind === 'ok') {
      save(result.text, result.filename);
      setNote({ ok: true, text: T.done });
    } else if (result.kind === 'session_ended') {
      setEnded(true);
    } else {
      setNote({ ok: false, text: T.errors[result.kind] ?? T.errors.failed });
    }
  }

  return (
    <section data-testid="reports-page">
      <h1>{T.title}</h1>
      <p className="help">{T.intro}</p>
      <div className="card">
        <div className="card-body">
          <p>
            <label htmlFor="reports-type">{T.typeLabel}</label>{' '}
            <select id="reports-type" value={type} onChange={(e) => setType(e.target.value)}>
              {REPORT_TYPES.map((t) => (
                <option key={t} value={t}>
                  {T.types[t]}
                </option>
              ))}
            </select>
          </p>
          <p>
            <label htmlFor="reports-from">{T.fromLabel}</label> <input id="reports-from" type="date" value={from} onChange={(e) => setFrom(e.target.value)} />{' '}
            <label htmlFor="reports-to">{T.toLabel}</label> <input id="reports-to" type="date" value={to} onChange={(e) => setTo(e.target.value)} />
          </p>
          <p>
            <label htmlFor="reports-gate">{T.gateLabel}</label>{' '}
            <select id="reports-gate" value={gate} onChange={(e) => setGate(e.target.value)}>
              <option value="">{T.allGates}</option>
              {gates.map((g) => (
                <option key={g.id} value={g.id}>
                  {g.name}
                </option>
              ))}
            </select>
          </p>
          <p className="help">{T.periodHelp}</p>
          <Button variant="outline" busy={busy} disabled={busy} onClick={() => void run()}>
            {busy ? T.downloading : T.download}
          </Button>
          {note?.ok ? <div className="help" role="status" data-testid="reports-note">{note.text}</div> : null}
          {note && !note.ok ? <Alert kind="danger" testId="reports-note">{note.text}</Alert> : null}
        </div>
      </div>
      <ReportJobsPanel choice={{ type, from, to, gate }} onSessionEnded={endSession} service={jobs} save={save} />
    </section>
  );
}

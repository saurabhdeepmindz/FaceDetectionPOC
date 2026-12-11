/**
 * @file     src/features/reports/components/ReportJobsPanel/ReportJobsPanel.tsx
 * @module   Reports
 * @description
 *   The "Reports made later" part of the Reports page.
 *   In plain words: ask for the chosen report to be made in the background, see each job's state, download a finished one, and keep up to five schedules; every refusal is plain text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-06
 * @pseudo-source none (R120)
 * @lld-synced v0.2
 * @status   built
 * @story    US-API06-013
 * @subtask  ST-API06-013-FE-02
 * @contract C-API06-02, C-API06-03
 */
import { useCallback, useEffect, useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { REPORTS_TEXT as T } from '../../constants/reports.constants';
import { reportJobsService } from '../../services/reportJobs.service';
import type { ReportJob, ReportJobsService, ReportSchedule } from '../../services/reportJobs.service';

export interface ReportJobsPanelProps {
  /** The report, period and gate chosen in the form above. */
  choice: { type: string; from: string; to: string; gate: string };
  onSessionEnded: () => void;
  service?: Pick<ReportJobsService, 'request' | 'list' | 'fetchFile' | 'addSchedule' | 'schedules' | 'removeSchedule'>;
  save: (text: string, filename: string) => void;
}

const REFUSAL: Record<string, string> = T.jobErrors;

export function ReportJobsPanel({ choice, onSessionEnded, service = reportJobsService, save }: ReportJobsPanelProps) {
  const [jobs, setJobs] = useState<ReportJob[]>([]);
  const [schedules, setSchedules] = useState<ReportSchedule[]>([]);
  const [every, setEvery] = useState('daily');
  const [days, setDays] = useState(7);
  const [note, setNote] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const refuse = useCallback(
    (kind: string) => {
      if (kind === 'session_ended') onSessionEnded();
      else setError(REFUSAL[kind] ?? REFUSAL.failed);
    },
    [onSessionEnded],
  );
  const load = useCallback(async () => {
    const [j, s] = await Promise.all([service.list(), service.schedules()]);
    if (j.kind === 'ok') setJobs(j.jobs);
    else if (j.kind === 'session_ended') onSessionEnded();
    if (s.kind === 'ok') setSchedules(s.schedules);
  }, [service, onSessionEnded]);
  useEffect(() => {
    void load();
  }, [load]);
  const waiting = jobs.some((j) => j.state === 'queued' || j.state === 'running');
  useEffect(() => {
    if (!waiting) return undefined;
    const timer = setInterval(() => void load(), 5000);
    return () => clearInterval(timer);
  }, [waiting, load]);

  async function act(run: () => Promise<{ kind: string }>, done?: string) {
    setBusy(true);
    setNote(null);
    setError(null);
    const result = await run();
    setBusy(false);
    if (result.kind === 'ok') {
      if (done) setNote(done);
      await load();
    } else refuse(result.kind);
  }
  async function fetchFile(id: string) {
    setBusy(true);
    setNote(null);
    setError(null);
    const result = await service.fetchFile(id);
    setBusy(false);
    if (result.kind === 'ok') save(result.text, result.filename);
    else if (result.kind === 'gone') {
      setError(T.jobErrors.gone);
      await load();
    } else refuse(result.kind);
  }

  return (
    <div className="card" data-testid="report-jobs">
      <div className="card-body">
        <h2>{T.jobsTitle}</h2>
        <p className="help">{T.jobsIntro}</p>
        <Button variant="outline" busy={busy} disabled={busy} onClick={() => void act(() => service.request(choice.type, choice.from, choice.to, choice.gate), T.jobAsked)}>
          {T.jobAsk}
        </Button>
        {note ? <div className="help" role="status" data-testid="report-jobs-note">{note}</div> : null}
        {jobs.length === 0 ? (
          <p className="help">{T.jobsNone}</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>{T.colReport}</th>
                <th>{T.colPeriod}</th>
                <th>{T.colState}</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {jobs.map((j) => (
                <tr key={j.id} data-testid="report-job-row">
                  <td>{T.types[j.type as keyof typeof T.types] ?? j.type}{j.scheduled ? ` (${T.scheduledTag})` : ''}</td>
                  <td>{j.from} to {j.to}</td>
                  <td>{T.states[j.state] ?? j.state}{j.state === 'failed' && j.failure ? `: ${j.failure}` : ''}</td>
                  <td>
                    {j.state === 'done' ? (
                      <Button variant="outline" disabled={busy} onClick={() => void fetchFile(j.id)}>
                        {T.jobDownload}
                      </Button>
                    ) : null}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
        <h2>{T.schedulesTitle}</h2>
        <p className="help">{T.schedulesIntro}</p>
        <p>
          <label htmlFor="schedule-every">{T.everyLabel}</label>{' '}
          <select id="schedule-every" value={every} onChange={(e) => setEvery(e.target.value)}>
            <option value="daily">{T.every.daily}</option>
            <option value="weekly">{T.every.weekly}</option>
            <option value="monthly">{T.every.monthly}</option>
          </select>{' '}
          <label htmlFor="schedule-days">{T.daysLabel}</label>{' '}
          <input id="schedule-days" type="number" min={1} max={31} value={days} onChange={(e) => setDays(Number(e.target.value))} />{' '}
          <Button variant="outline" disabled={busy} onClick={() => void act(() => service.addSchedule(choice.type, every, days, choice.gate), T.scheduleAdded)}>
            {T.scheduleAdd}
          </Button>
        </p>
        {schedules.length === 0 ? (
          <p className="help">{T.schedulesNone}</p>
        ) : (
          <ul>
            {schedules.map((s) => (
              <li key={s.id} data-testid="report-schedule-row">
                {T.types[s.type as keyof typeof T.types] ?? s.type}, {T.every[s.every]}, {s.days} {T.daysUnit}, {T.nextRun} {s.next_run.slice(0, 10)}{' '}
                <Button variant="outline" disabled={busy} onClick={() => void act(() => service.removeSchedule(s.id))}>
                  {T.scheduleRemove}
                </Button>
              </li>
            ))}
          </ul>
        )}
        {error ? <Alert kind="danger" testId="report-jobs-error">{error}</Alert> : null}
      </div>
    </div>
  );
}

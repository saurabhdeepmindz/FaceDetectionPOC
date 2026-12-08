/**
 * @file     src/features/photo-upload/components/BulkUploadPanel/BulkUploadPanel.tsx
 * @module   Photo upload
 * @description
 *   The Many employees tab: choose photos and a list, start one upload, follow it and read the report.
 *   In plain words: the page counts the photos and checks the limit for comfort; the server decides. While the job runs the counts are those the server sent; when it has finished, each row shows its result in words and the reason.
 *   Nothing here shows a photo or face data; every text from the server is shown as plain text.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-006, US-TEN03-007
 * @subtask  ST-TEN03-006-FE-04
 * @contract C-TEN03-03
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { BULK_TEXT as T, JOB_STATE_LABEL, MAX_BULK_PHOTOS, RESULT_LABEL } from '../../constants/photo-upload.constants';
import type { BulkInput, FollowState, StartOutcome } from '../../hooks/useBulkUpload';
import type { UploadJob } from '../../types/photo-upload.types';

export interface BulkUploadPanelProps {
  outcome: StartOutcome;
  job: UploadJob | null;
  follow: FollowState;
  onStart: (input: BulkInput) => void;
  onRetry: () => void;
  onNew: () => void;
}

function message(outcome: StartOutcome): string | null {
  switch (outcome.kind) {
    case 'no_photos':
      return T.noPhotos;
    case 'no_list':
      return T.noList;
    case 'too_many':
      return T.tooMany(outcome.count);
    case 'too_big':
      return T.tooBig;
    case 'not_photos':
      return T.notPhotos;
    case 'list_unreadable':
      return T.listUnreadable;
    case 'invalid':
    case 'too_large':
    case 'forbidden':
    case 'failed':
      return T.outcomes[outcome.kind];
    default:
      return null;
  }
}

function Choose({ outcome, onStart }: { outcome: StartOutcome; onStart: (input: BulkInput) => void }) {
  const [photos, setPhotos] = useState<File[]>([]);
  const [list, setList] = useState<File | null>(null);
  const busy = outcome.kind === 'starting';
  const shown = message(outcome);
  return (
    <form
      className="card"
      data-testid="bulk-form"
      onSubmit={(e) => {
        e.preventDefault();
        if (!busy) onStart({ photos, list });
      }}
    >
      <div className="card-body">
        <h2>{T.heading}</h2>
        <p className="help">{T.limits}</p>
        <p className="help">{T.rule}</p>
        <p className="help">{T.goLive}</p>
        <Input label={T.photos} type="file" multiple accept="image/jpeg,image/png" onChange={(e) => setPhotos(Array.from(e.target.files ?? []))} />
        <div className={photos.length > MAX_BULK_PHOTOS ? 'alert danger' : 'help'} data-testid="photo-count" role="status">
          {T.chosen(photos.length)}
        </div>
        <Input label={T.list} type="file" accept=".csv,text/csv" onChange={(e) => setList(e.target.files?.[0] ?? null)} />
        <Button type="submit" small busy={busy}>
          {busy ? T.starting : T.start}
        </Button>
        {shown ? (
          <div className="alert danger" role="alert" data-testid={`bulk-${outcome.kind}`}>
            {shown}
          </div>
        ) : null}
      </div>
    </form>
  );
}

function Progress({ job, follow, onRetry, onNew }: { job: UploadJob | null; follow: FollowState; onRetry: () => void; onNew: () => void }) {
  if (follow.kind === 'not_found') {
    return (
      <Alert kind="danger" testId="job-not-found">
        {T.notFound}{' '}
        <Button variant="text" small onClick={onNew}>
          {T.newUpload}
        </Button>
      </Alert>
    );
  }
  if (follow.kind === 'forbidden') {
    return (
      <Alert kind="danger" testId="job-forbidden">
        {T.outcomes.forbidden}
      </Alert>
    );
  }
  if (job === null) {
    return follow.kind === 'read_failed' ? (
      <Alert kind="danger" testId="job-read-failed">
        {T.retryNote}{' '}
        <Button variant="text" small onClick={onRetry}>
          {T.retry}
        </Button>
      </Alert>
    ) : (
      <p data-testid="loading">…</p>
    );
  }
  const running = job.state === 'queued' || job.state === 'running';
  return (
    <section className="card" data-testid="bulk-progress">
      <div className="card-body">
        <h2>{T.progressTitle(job.total)}</h2>
        <p data-testid="job-state">{JOB_STATE_LABEL[job.state] ?? ''}</p>
        <p data-testid="job-counts">{T.counts(job.processed, job.total, job.accepted, job.refused)}</p>
        {job.state === 'queued' ? <p className="help">{T.waiting}</p> : null}
        {job.state === 'failed' ? <p className="help">{T.stopped}</p> : null}
        {follow.kind === 'read_failed' ? (
          <Alert kind="danger" testId="job-read-failed">
            {T.retryNote}{' '}
            <Button variant="text" small onClick={onRetry}>
              {T.retry}
            </Button>
          </Alert>
        ) : null}
        {job.rows.length > 0 ? (
          <div className="table-wrap">
            <table className="tbl" data-testid="report">
              <thead>
                <tr>
                  {Object.values(T.columns).map((name) => (
                    <th key={name} scope="col">
                      {name}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {job.rows.map((r) => (
                  <tr key={r.row_no} data-testid="report-row">
                    <td>{r.row_no}</td>
                    <td>
                      <SafeText value={r.employee_id} max={64} />
                    </td>
                    <td>
                      <SafeText value={r.name} max={100} />
                    </td>
                    <td>{RESULT_LABEL[r.result] ?? ''}</td>
                    <td>
                      {r.reason_code ? (
                        <>
                          <code>
                            <SafeText value={r.reason_code} max={64} />
                          </code>{' '}
                          <SafeText value={r.hint ?? ''} max={200} />
                        </>
                      ) : null}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : null}
        {!running ? (
          <Button small variant="outline" onClick={onNew}>
            {T.newUpload}
          </Button>
        ) : null}
      </div>
    </section>
  );
}

/**
 * @class BulkUploadPanel
 * @story US-TEN03-006, US-TEN03-007
 * @subtask ST-TEN03-006-FE-04
 * @contract C-TEN03-03
 * @owasp A01 A03 AC-SEC-TEN-10-02
 * In plain words: with no job the panel shows the file choosers; with a job (just started, or opened again from its address) it shows the progress and the report.
 */
export function BulkUploadPanel({ outcome, job, follow, onStart, onRetry, onNew }: BulkUploadPanelProps) {
  if (follow.kind === 'none') return <Choose outcome={outcome} onStart={onStart} />;
  return <Progress job={job} follow={follow} onRetry={onRetry} onNew={onNew} />;
}

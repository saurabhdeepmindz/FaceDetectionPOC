/**
 * @file     src/features/photo-upload/components/PhotoUploadPage/PhotoUploadPage.tsx
 * @module   Photo upload
 * @description
 *   The Employee Photo Upload page: the One employee form.
 *   In plain words: an administrator fills the details and chooses a photo; a viewer reads a note and sees no form; a refused photo keeps the details so a new photo can be chosen.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005, US-TEN03-008
 * @subtask  ST-TEN03-005-FE-03
 * @contract C-TEN03-01
 */
import { useState } from 'react';

import { Alert } from '../../../../components/ui/Alert';
import { Button } from '../../../../components/ui/Button';
import { Input } from '../../../../components/ui/Input';
import { SafeText } from '../../../../components/ui/SafeText';
import { Select } from '../../../../components/ui/Select';
import { EMPLOYEE_LIST_PATH, PHOTO_TEXT as T } from '../../constants/photo-upload.constants';
import type { EnrolInput, EnrolOutcome, GroupsState } from '../../hooks/usePhotoUpload';
import { BulkUploadPanel } from '../BulkUploadPanel';
import type { BulkUploadPanelProps } from '../BulkUploadPanel';

export interface PhotoUploadPageProps {
  canChange: boolean;
  groups: GroupsState;
  outcome: EnrolOutcome;
  onEnrol: (input: EnrolInput) => void;
  onRetry: () => void;
  bulk: BulkUploadPanelProps;
  startOnMany?: boolean;
}

function Form({ groups, outcome, onEnrol }: { groups: { site_id: string; name: string }[]; outcome: EnrolOutcome; onEnrol: (input: EnrolInput) => void }) {
  const [employeeId, setEmployeeId] = useState('');
  const [name, setName] = useState('');
  const [groupId, setGroupId] = useState('');
  const [details, setDetails] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [fileKey, setFileKey] = useState(0);
  const busy = outcome.kind === 'working';
  const problem = outcome.kind === 'photo_problem' ? T.photoProblems[outcome.problem] : undefined;
  const shown = outcome.kind === 'idle' || outcome.kind === 'working' || outcome.kind === 'photo_problem' || outcome.kind === 'done' ? null : T.outcomes[outcome.kind];
  if (outcome.kind === 'done') {
    return (
      <div className="card" data-testid="enrolled">
        <div className="card-body">
          <h2>{T.done}</h2>
          <p>
            <SafeText value={outcome.employee.employee_id} max={64} /> — <SafeText value={outcome.employee.name} max={100} /> ({outcome.employee.group_name ?? ''})
          </p>
          <a className="btn btn-outline btn-sm" href={EMPLOYEE_LIST_PATH}>
            {T.toList}
          </a>
        </div>
      </div>
    );
  }
  return (
    <form
      className="card"
      data-testid="enrol-form"
      onSubmit={(e) => {
        e.preventDefault();
        if (!busy) {
          onEnrol({ employeeId: employeeId.trim(), name: name.trim(), groupId, details: details.trim(), file });
          if (outcome.kind !== 'idle') setFileKey((k) => k + 1);
        }
      }}
    >
      <div className="card-body">
        <Input label={T.employeeId} help={T.employeeIdHelp} autoComplete="off" maxLength={64} value={employeeId} onChange={(e) => setEmployeeId(e.target.value)} required />
        <Input label={T.name} autoComplete="off" maxLength={100} value={name} onChange={(e) => setName(e.target.value)} required />
        <Select label={T.group} value={groupId} onChange={setGroupId} options={[{ value: '', label: T.groupPlaceholder }, ...groups.map((g) => ({ value: g.site_id, label: g.name }))]} required />
        <Input label={T.details} help={T.detailsHelp} autoComplete="off" maxLength={500} value={details} onChange={(e) => setDetails(e.target.value)} />
        <Input
          key={fileKey}
          label={T.photo}
          help={T.photoHelp}
          type="file"
          accept="image/jpeg,image/png"
          error={problem}
          onChange={(e) => setFile(e.target.files?.[0] ?? null)}
        />
        <Button type="submit" small busy={busy}>
          {busy ? T.working : T.submit}
        </Button>
        {shown ? (
          <div className="alert danger" role="alert" data-testid={`enrol-${outcome.kind}`}>
            {shown}
            {outcome.kind === 'photo_refused' && outcome.code ? (
              <div className="help" data-testid="refusal-detail">
                <SafeText value={outcome.code} max={60} /> <SafeText value={outcome.hint} max={200} />
              </div>
            ) : null}
          </div>
        ) : null}
      </div>
    </form>
  );
}

/**
 * @class PhotoUploadPage
 * @story US-TEN03-005
 * @subtask ST-TEN03-005-FE-04
 * @contract C-TEN03-01
 * @owasp A01 A03 AC-SEC-TEN-10-01
 * In plain words: the server checks the role, the group and the photo again; the form is a convenience.
 */
export function PhotoUploadPage({ canChange, groups, outcome, onEnrol, onRetry, bulk, startOnMany = false }: PhotoUploadPageProps) {
  const [tab, setTab] = useState<'one' | 'many'>(startOnMany ? 'many' : 'one');
  return (
    <section data-testid="photo-upload">
      <div className="page-head">
        <h1>{T.title}</h1>
        <p className="sub">{canChange ? T.intro : T.introViewer}</p>
      </div>
      {canChange ? (
        <>
          <div role="tablist" className="tabs" data-testid="tabs">
            {(['one', 'many'] as const).map((id) => (
              <button key={id} type="button" role="tab" aria-selected={tab === id} className={tab === id ? 'tab active' : 'tab'} onClick={() => setTab(id)}>
                {id === 'one' ? T.tabOne : T.tabMany}
              </button>
            ))}
          </div>
          {tab === 'many' ? <BulkUploadPanel {...bulk} /> : null}
          {tab === 'one' && groups.kind === 'loading' ? <p data-testid="loading">…</p> : null}
          {tab === 'one' && (groups.kind === 'failed' || groups.kind === 'forbidden') ? (
            <Alert kind="danger" testId="load-failed">
              {T.loadFailed}{' '}
              <Button variant="text" small onClick={onRetry}>
                {T.retry}
              </Button>
            </Alert>
          ) : null}
          {tab === 'one' && groups.kind === 'ready' && groups.groups.length === 0 ? (
            <Alert kind="info" testId="no-groups">
              {T.noGroups}
            </Alert>
          ) : null}
          {tab === 'one' && groups.kind === 'ready' && groups.groups.length > 0 ? <Form groups={groups.groups} outcome={outcome} onEnrol={onEnrol} /> : null}
        </>
      ) : (
        <a className="btn btn-outline btn-sm" href={EMPLOYEE_LIST_PATH}>
          {T.toList}
        </a>
      )}
    </section>
  );
}

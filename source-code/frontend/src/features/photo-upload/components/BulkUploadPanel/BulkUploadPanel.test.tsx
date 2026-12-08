/**
 * @file     src/features/photo-upload/components/BulkUploadPanel/BulkUploadPanel.test.tsx
 * @module   Photo upload
 * @description
 *   Tests of the Many employees panel.
 *   In plain words: the texts of the page, the count and the limit, the progress with the server's counts, and the report with the result in words; server text is shown as text only.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-006, US-TEN03-007
 * @subtask  ST-TEN03-006-FE-06
 * @contract C-TEN03-03
 */
import { fireEvent, render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';

import { BulkUploadPanel } from './BulkUploadPanel';
import type { BulkUploadPanelProps } from './BulkUploadPanel';

const row = (over: Record<string, unknown> = {}) => ({ row_no: 1, employee_id: 'E-1', name: 'Asha', result: 'accepted', reason_code: null, hint: null, ...over });
const JOB = { job_id: '11111111-2222-4333-8444-555555555555', state: 'done', total: 3, processed: 3, accepted: 2, refused: 1, rows: [row(), row({ row_no: 2, employee_id: 'E-2', name: '<b>Bilal</b>', result: 'refused', reason_code: 'FACE_TOO_SMALL', hint: '<i>Move closer</i>' }), row({ row_no: 3, result: 'pending' })] };
function show(over: Partial<BulkUploadPanelProps> = {}) {
  const props: BulkUploadPanelProps = { outcome: { kind: 'idle' }, job: null, follow: { kind: 'none' }, onStart: vi.fn(), onRetry: vi.fn(), onNew: vi.fn(), ...over };
  render(<BulkUploadPanel {...props} />);
  return props;
}

describe('BulkUploadPanel (TC-TEN03-006-J21)', () => {
  it('shows the texts of the page and counts the chosen photos', async () => {
    show();
    expect(screen.getByText('Photos plus a list of employee ID, name and group')).toBeTruthy();
    expect(screen.getByText(/up to 500 photos in one upload \(T-D3\)/)).toBeTruthy();
    expect(screen.getByText(/about 200 employees' pictures/)).toBeTruthy();
    expect(screen.getByTestId('photo-count').textContent).toBe('0 photos chosen');
    await userEvent.setup().upload(screen.getByLabelText(/^Photos/), [new File(['a'], 'E1.jpg', { type: 'image/jpeg' })]);
    expect(screen.getByTestId('photo-count').textContent).toBe('1 photo chosen');
  });

  it('sends the chosen files', async () => {
    const props = show();
    const user = userEvent.setup();
    const photo = new File(['a'], 'E1.jpg', { type: 'image/jpeg' });
    const list = new File(['x'], 'list.csv', { type: 'text/csv' });
    await user.upload(screen.getByLabelText(/^Photos/), [photo]);
    await user.upload(screen.getByLabelText(/^List/), list);
    await user.click(screen.getByRole('button', { name: 'Start upload' }));
    expect(props.onStart).toHaveBeenCalledWith({ photos: [photo], list });
  });

  it('shows each start problem in plain words', () => {
    const cases: [Parameters<typeof show>[0], RegExp][] = [
      [{ outcome: { kind: 'too_many', count: 501 } }, /Too many photos for one upload: 501 chosen/],
      [{ outcome: { kind: 'too_big' } }, /too large for one upload/],
      [{ outcome: { kind: 'no_photos' } }, /Choose at least one photo/],
      [{ outcome: { kind: 'no_list' } }, /Choose the list file/],
      [{ outcome: { kind: 'not_photos' } }, /not JPEG or PNG/],
      [{ outcome: { kind: 'list_unreadable' } }, /could not be read/],
      [{ outcome: { kind: 'invalid' } }, /first line is employee_id,name,group/],
      [{ outcome: { kind: 'too_large' } }, /upload is too large/],
      [{ outcome: { kind: 'forbidden' } }, /Only a tenant administrator/],
      [{ outcome: { kind: 'failed' } }, /Nothing was started/],
    ];
    for (const [over, text] of cases) {
      const { unmount } = render(<BulkUploadPanel outcome={{ kind: 'idle' }} job={null} follow={{ kind: 'none' }} onStart={vi.fn()} onRetry={vi.fn()} onNew={vi.fn()} {...over} />);
      expect(screen.getByRole('alert').textContent).toMatch(text);
      unmount();
    }
  });

  it('does not start a second time while starting', async () => {
    const props = show({ outcome: { kind: 'starting' } });
    await userEvent.setup().click(screen.getByRole('button', { name: 'Starting…' }));
    expect(props.onStart).not.toHaveBeenCalled();
  });

  it('shows the progress with the counts the server sent and the state in words', () => {
    show({ job: { ...JOB, state: 'running', processed: 1, accepted: 1, refused: 0, rows: [] }, follow: { kind: 'ok' } });
    expect(screen.getByRole('heading', { name: 'Bulk upload - 3 photos' })).toBeTruthy();
    expect(screen.getByTestId('job-state').textContent).toBe('Running');
    expect(screen.getByTestId('job-counts').textContent).toBe('1 of 3 checked - 1 accepted - 0 refused');
    expect(screen.queryByRole('button', { name: 'Start another upload' })).toBeNull();
  });

  it('says the upload is waiting when it is queued', () => {
    show({ job: { ...JOB, state: 'queued', processed: 0, accepted: 0, refused: 0, rows: [] }, follow: { kind: 'ok' } });
    expect(screen.getByTestId('job-state').textContent).toBe('Waiting for the worker');
    expect(screen.getByText(/The upload is waiting/)).toBeTruthy();
  });

  it('shows the report with the result in words and the reason as text only', () => {
    const props = show({ job: JOB, follow: { kind: 'ok' } });
    expect(screen.getAllByTestId('report-row')).toHaveLength(3);
    expect(screen.getAllByTestId('report-row').map((r) => r.querySelectorAll('td')[3]?.textContent)).toEqual(['Accepted', 'Refused', 'Waiting']);
    const refused = screen.getAllByTestId('report-row')[1];
    expect(refused.textContent).toContain('FACE_TOO_SMALL');
    expect(refused.textContent).toContain('<i>Move closer</i>');
    expect(refused.querySelector('b, i')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Start another upload' }));
    expect(props.onNew).toHaveBeenCalled();
  });

  it('shows a stopped upload and a failed read with the last counts and a retry', () => {
    const props = show({ job: { ...JOB, state: 'failed' }, follow: { kind: 'read_failed' } });
    expect(screen.getByText(/The upload stopped/)).toBeTruthy();
    expect(screen.getByTestId('job-counts')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(props.onRetry).toHaveBeenCalled();
  });

  it('says not found, forbidden, loading and a failed first read', () => {
    const a = render(<BulkUploadPanel outcome={{ kind: 'idle' }} job={null} follow={{ kind: 'not_found' }} onStart={vi.fn()} onRetry={vi.fn()} onNew={vi.fn()} />);
    expect(screen.getByTestId('job-not-found').textContent).toContain('This upload was not found.');
    a.unmount();
    const b = render(<BulkUploadPanel outcome={{ kind: 'idle' }} job={null} follow={{ kind: 'forbidden' }} onStart={vi.fn()} onRetry={vi.fn()} onNew={vi.fn()} />);
    expect(screen.getByTestId('job-forbidden')).toBeTruthy();
    b.unmount();
    const c = render(<BulkUploadPanel outcome={{ kind: 'idle' }} job={null} follow={{ kind: 'loading' }} onStart={vi.fn()} onRetry={vi.fn()} onNew={vi.fn()} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    c.unmount();
    render(<BulkUploadPanel outcome={{ kind: 'idle' }} job={null} follow={{ kind: 'read_failed' }} onStart={vi.fn()} onRetry={vi.fn()} onNew={vi.fn()} />);
    expect(screen.getByTestId('job-read-failed')).toBeTruthy();
  });
});

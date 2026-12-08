/**
 * @file     src/features/photo-upload/components/PhotoUploadRoute/PhotoUploadRoute.test.tsx
 * @module   Photo upload
 * @description
 *   Tests of the route.
 *   In plain words: the route loads the groups, enrols, and tells the page file when the session ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005
 * @subtask  ST-TEN03-005-FE-07
 * @contract C-TEN03-01
 */
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';

import { PhotoUploadRoute } from './PhotoUploadRoute';

const GROUPS = { kind: 'ok', groups: [{ site_id: 'grp_a', name: 'Main gate' }] };
const job = vi.fn().mockResolvedValue({ kind: 'not_found' });
const startBulk = vi.fn();

describe('PhotoUploadRoute (TC-TEN03-005-J06)', () => {
  it('loads the groups and shows the form', async () => {
    render(<PhotoUploadRoute canChange onSessionEnded={vi.fn()} service={{ groups: vi.fn().mockResolvedValue(GROUPS), enrol: vi.fn(), job, startBulk } as never} />);
    expect(await screen.findByTestId('enrol-form')).toBeTruthy();
  });
  it('tells the page file when the session ended', async () => {
    const ended = vi.fn();
    render(<PhotoUploadRoute canChange onSessionEnded={ended} service={{ groups: vi.fn().mockResolvedValue({ kind: 'session_ended' }), enrol: vi.fn(), job, startBulk } as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
  it('enrols through the service and shows the result', async () => {
    const person = { id: '11111111-2222-4333-8444-555555555555', employee_id: 'E1', name: 'Asha', group_name: 'Main gate', has_face_data: true };
    const enrol = vi.fn().mockResolvedValue({ kind: 'done', employee: person });
    render(<PhotoUploadRoute canChange onSessionEnded={vi.fn()} service={{ groups: vi.fn().mockResolvedValue(GROUPS), enrol, job, startBulk } as never} />);
    const user = userEvent.setup();
    await user.type(await screen.findByLabelText(/^Employee ID/), 'E1');
    await user.type(screen.getByLabelText(/^Name/), 'Asha');
    await user.selectOptions(screen.getByLabelText(/^Group/), 'grp_a');
    await user.upload(screen.getByLabelText(/^Photo/), new File([new Uint8Array([0xff, 0xd8, 0xff, 0xe0])], 'a.jpg', { type: 'image/jpeg' }));
    await user.click(screen.getByRole('button', { name: 'Enrol employee' }));
    expect(await screen.findByTestId('enrolled')).toBeTruthy();
    expect(enrol).toHaveBeenCalledOnce();
  });
  it('shows the retry when the retry button reloads', async () => {
    const groups = vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue(GROUPS);
    render(<PhotoUploadRoute canChange onSessionEnded={vi.fn()} service={{ groups, enrol: vi.fn(), job, startBulk } as never} />);
    await userEvent.setup().click(await screen.findByRole('button', { name: 'Try again' }));
    expect(await screen.findByTestId('enrol-form')).toBeTruthy();
  });
});

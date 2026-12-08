/**
 * @file     src/features/photo-upload/components/PhotoUploadPage/PhotoUploadPage.test.tsx
 * @module   Photo upload
 * @description
 *   Tests of the page.
 *   In plain words: the form for an administrator, a note for a viewer, each outcome in plain words, the photo error and the details kept.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005, US-TEN03-008
 * @subtask  ST-TEN03-005-FE-07
 * @contract C-TEN03-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';

import { PhotoUploadPage } from './PhotoUploadPage';
import type { PhotoUploadPageProps } from './PhotoUploadPage';

const READY = { kind: 'ready' as const, groups: [{ site_id: 'grp_a', name: 'Main gate' }] };
const person = { id: '11111111-2222-4333-8444-555555555555', employee_id: 'E1', name: 'Asha', group_name: 'Main gate', has_face_data: true };
const BULK = { outcome: { kind: 'idle' as const }, job: null, follow: { kind: 'none' as const }, onStart: vi.fn(), onRetry: vi.fn(), onNew: vi.fn() };
function show(over: Partial<PhotoUploadPageProps> = {}) {
  const props: PhotoUploadPageProps = { canChange: true, groups: READY, outcome: { kind: 'idle' }, onEnrol: vi.fn(), onRetry: vi.fn(), bulk: BULK, ...over };
  render(<PhotoUploadPage {...props} />);
  return props;
}

describe('PhotoUploadPage (TC-TEN03-005-J05)', () => {
  it('sends the typed details and the chosen photo', async () => {
    const props = show();
    const user = userEvent.setup();
    await user.type(screen.getByLabelText(/^Employee ID/), ' E-1 ');
    await user.type(screen.getByLabelText(/^Name/), 'Asha Rao');
    await user.selectOptions(screen.getByLabelText(/^Group/), 'grp_a');
    await user.type(screen.getByLabelText(/^Custom details/), 'Day');
    const file = new File(['x'], 'a.jpg', { type: 'image/jpeg' });
    await user.upload(screen.getByLabelText(/^Photo/), file);
    await user.click(screen.getByRole('button', { name: 'Enrol employee' }));
    expect(props.onEnrol).toHaveBeenCalledWith({ employeeId: 'E-1', name: 'Asha Rao', groupId: 'grp_a', details: 'Day', file });
  });
  it('shows a viewer only a note and a link', () => {
    show({ canChange: false });
    expect(screen.getByText(/Only a tenant administrator can add people/)).toBeTruthy();
    expect(screen.queryByTestId('enrol-form')).toBeNull();
    expect(screen.getByRole('link', { name: 'Open the Employee List' }).getAttribute('href')).toBe('/employees');
  });
  it('says there is no group yet, and offers a retry when the groups failed', () => {
    show({ groups: { kind: 'ready', groups: [] } });
    expect(screen.getByTestId('no-groups')).toBeTruthy();
  });
  it('retries a failed load', () => {
    const props = show({ groups: { kind: 'failed' } });
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(props.onRetry).toHaveBeenCalled();
  });
  it('shows the loading mark, and the Many employees tab with the file choosers', async () => {
    show({ groups: { kind: 'loading' } });
    expect(screen.getByTestId('loading')).toBeTruthy();
    await userEvent.setup().click(screen.getByRole('tab', { name: 'Many employees' }));
    expect(screen.getByTestId('bulk-form')).toBeTruthy();
    expect(screen.queryByTestId('loading')).toBeNull();
    expect(screen.getByRole('tab', { name: 'Many employees' }).getAttribute('aria-selected')).toBe('true');
  });
  it('opens on the Many employees tab when an upload is opened again from its address', () => {
    show({ startOnMany: true });
    expect(screen.getByTestId('bulk-form')).toBeTruthy();
    expect(screen.queryByTestId('enrol-form')).toBeNull();
  });
  it('shows each refusal in plain words, and the code and hint of a refused photo as text', () => {
    show({ outcome: { kind: 'photo_refused', code: 'FACE_TOO_SMALL', hint: '<b>Take a new photo</b>' } });
    expect(screen.getByTestId('enrol-photo_refused').textContent).toMatch(/Nothing was saved/);
    expect(screen.getByTestId('refusal-detail').textContent).toContain('FACE_TOO_SMALL');
    expect(screen.getByTestId('refusal-detail').querySelector('b')).toBeNull();
  });
  it('shows the other outcomes', () => {
    for (const kind of ['duplicate', 'invalid', 'unavailable', 'forbidden', 'failed'] as const) {
      const { unmount } = render(<PhotoUploadPage canChange groups={READY} outcome={{ kind }} onEnrol={vi.fn()} onRetry={vi.fn()} bulk={BULK} />);
      expect(screen.getByTestId(`enrol-${kind}`)).toBeTruthy();
      unmount();
    }
  });
  it('shows the photo problem under the photo field', () => {
    show({ outcome: { kind: 'photo_problem', problem: 'not_a_photo' } });
    expect(screen.getByText('This file is not a JPEG or PNG picture.')).toBeTruthy();
  });
  it('shows the enrolled person with a link to the list, and no form', () => {
    show({ outcome: { kind: 'done', employee: person } });
    expect(screen.getByTestId('enrolled').textContent).toContain('Asha');
    expect(screen.queryByTestId('enrol-form')).toBeNull();
  });
  it('does not send a second time while working', async () => {
    const props = show({ outcome: { kind: 'working' } });
    await userEvent.setup().click(screen.getByRole('button', { name: 'Enrolling…' }));
    expect(props.onEnrol).not.toHaveBeenCalled();
  });
});

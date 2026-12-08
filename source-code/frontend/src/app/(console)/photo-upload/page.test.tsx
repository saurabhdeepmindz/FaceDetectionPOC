/**
 * @file     src/app/(console)/photo-upload/page.test.tsx
 * @module   Photo upload
 * @description
 *   Tests of the Employee Photo Upload page file.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN03-005, US-TEN03-008
 * @subtask  ST-TEN03-005-FE-06
 * @contract C-TEN03-01
 */
import { act, render } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../features/photo-upload', () => ({
  PHOTO_UPLOAD_PATH: '/photo-upload',
  PhotoUploadRoute: ({ canChange, onSessionEnded, jobId, onJobStarted }: { canChange: boolean; onSessionEnded: () => void; jobId: string | null; onJobStarted: (id: string) => void }) => (
    <>
      <button data-testid="route" data-can-change={String(canChange)} data-job={jobId ?? ''} onClick={onSessionEnded} />
      <button data-testid="started" onClick={() => onJobStarted('11111111-2222-4333-8444-555555555555')} />
    </>
  ),
}));

import { sessionStore } from '../../../store/sessionStore';
import PhotoUploadScreen from './page';

afterEach(() => act(() => sessionStore.clear()));

describe('Photo upload page file', () => {
  it('a tenant administrator may change, a viewer or nobody known may not (TC-TEN03-008-J21)', () => {
    act(() => sessionStore.set({ role: 'tenant_admin' }));
    const a = render(<PhotoUploadScreen />);
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('true');
    act(() => sessionStore.set({ role: 'tenant_viewer' }));
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('false');
    act(() => sessionStore.clear());
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('false');
  });

  it('an ended session returns to this page (TC-TEN03-005-E27)', () => {
    render(<PhotoUploadScreen />).getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=' + encodeURIComponent('/photo-upload'));
  });

  it('an upload is opened again from the job in the address, and a started upload is put in the address (TC-TEN03-007-J21)', () => {
    window.history.replaceState(null, '', '/photo-upload?job=11111111-2222-4333-8444-555555555555');
    const a = render(<PhotoUploadScreen />);
    expect(a.getByTestId('route').getAttribute('data-job')).toBe('11111111-2222-4333-8444-555555555555');
    a.unmount();
    window.history.replaceState(null, '', '/photo-upload?job=../../etc/passwd');
    const b = render(<PhotoUploadScreen />);
    expect(b.getByTestId('route').getAttribute('data-job')).toBe('');
    window.history.replaceState(null, '', '/photo-upload');
    b.getByTestId('started').click();
    expect(window.location.search).toBe('?job=11111111-2222-4333-8444-555555555555');
  });
});

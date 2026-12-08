/**
 * @file     src/app/(console)/sites/page.test.tsx
 * @module   Sites
 * @description
 *   Tests of the Sites and Groups page file.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-06
 * @contract C-TEN04-01
 */
import { act, render } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../features/sites', () => ({
  SITES_PATH: '/sites',
  SitesRoute: ({ canChange, onSessionEnded }: { canChange: boolean; onSessionEnded: () => void }) => <button data-testid="route" data-can-change={String(canChange)} onClick={onSessionEnded} />,
}));

import { sessionStore } from '../../../store/sessionStore';
import SitesScreen from './page';

afterEach(() => act(() => sessionStore.clear()));

describe('Sites page file', () => {
  it('a tenant administrator may change, a viewer or nobody known may not (TC-TEN04-010-J21)', () => {
    act(() => sessionStore.set({ role: 'tenant_admin' }));
    const a = render(<SitesScreen />);
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('true');
    act(() => sessionStore.set({ role: 'tenant_viewer' }));
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('false');
    act(() => sessionStore.clear());
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('false');
  });

  it('an ended session returns to this page (TC-TEN04-006-E25)', () => {
    render(<SitesScreen />).getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=' + encodeURIComponent('/sites'));
  });
});

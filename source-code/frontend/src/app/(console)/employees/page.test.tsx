/**
 * @file     src/app/(console)/employees/page.test.tsx
 * @module   Employees
 * @description
 *   Tests of the Employee List page file.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-06
 * @contract C-TEN02-01
 */
import { act, render } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace }) }));
vi.mock('../../../features/employees', () => ({
  EMPLOYEES_PATH: '/employees',
  EmployeesRoute: ({ canChange, onSessionEnded }: { canChange: boolean; onSessionEnded: () => void }) => <button data-testid="route" data-can-change={String(canChange)} onClick={onSessionEnded} />,
}));

import { sessionStore } from '../../../store/sessionStore';
import EmployeesScreen from './page';

afterEach(() => act(() => sessionStore.clear()));

describe('Employees page file', () => {
  it('a tenant administrator may change, a viewer or nobody known may not (TC-TEN02-009-J21)', () => {
    act(() => sessionStore.set({ role: 'tenant_admin' }));
    const a = render(<EmployeesScreen />);
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('true');
    act(() => sessionStore.set({ role: 'tenant_viewer' }));
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('false');
    act(() => sessionStore.clear());
    expect(a.getByTestId('route').getAttribute('data-can-change')).toBe('false');
  });

  it('an ended session returns to this page (TC-TEN02-005-E27)', () => {
    render(<EmployeesScreen />).getByTestId('route').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=' + encodeURIComponent('/employees'));
  });
});

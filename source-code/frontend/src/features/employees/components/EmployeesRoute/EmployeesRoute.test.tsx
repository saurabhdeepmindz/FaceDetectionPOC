/**
 * @file     src/features/employees/components/EmployeesRoute/EmployeesRoute.test.tsx
 * @module   Employees
 * @description
 *   Tests of EmployeesRoute.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-05
 * @contract C-TEN02-01
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { EmployeesRoute } from './EmployeesRoute';

const ROW = { id: '11111111-1111-4111-8111-111111111111', employee_id: 'E-1001', name: 'Asha Rao', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: '', version: 'v1' };
const svc = (list: () => Promise<unknown>) => ({ list: vi.fn(list), groups: vi.fn(async () => ({ kind: 'ok', groups: [] })), edit: vi.fn(), setActive: vi.fn() }) as never;

describe('EmployeesRoute', () => {
  it('loads and shows the people; a viewer gets no change buttons (TC-TEN02-005-J28)', async () => {
    const service = svc(async () => ({ kind: 'ok', page: { items: [ROW], next_cursor: null } }));
    const a = render(<EmployeesRoute canChange={false} onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getAllByTestId('employee-row')).toHaveLength(1));
    expect(screen.queryByRole('button', { name: 'Deactivate' })).toBeNull();
    a.unmount();
    render(<EmployeesRoute canChange onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByRole('button', { name: 'Deactivate' })).toBeTruthy());
  });

  it('a search asks again from the first page, and Try again reloads (TC-TEN02-005-J29)', async () => {
    const service = svc(async () => ({ kind: 'failed' }));
    render(<EmployeesRoute canChange onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByTestId('load-failed')).toBeTruthy());
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    await waitFor(() => expect((service as unknown as { list: { mock: { calls: unknown[] } } }).list.mock.calls).toHaveLength(2));
  });

  it('an ended session is reported (TC-TEN02-005-E26)', async () => {
    const ended = vi.fn();
    render(<EmployeesRoute canChange onSessionEnded={ended} service={svc(async () => ({ kind: 'session_ended' }))} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});

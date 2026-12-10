/**
 * @file     src/features/employees/components/EmployeesPage/EmployeesPage.test.tsx
 * @module   Employees
 * @description
 *   Tests of EmployeesPage.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-04
 * @contract C-TEN02-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { EmployeesPage } from './EmployeesPage';
import type { EmployeesPageProps } from './EmployeesPage';

const ID = '11111111-1111-4111-8111-111111111111';
const ID2 = '22222222-2222-4222-8222-222222222222';
const ROW = { id: ID, employee_id: 'E-1001', name: 'Asha <b>Rao</b>', group_id: 'grp_main', group_name: 'Main gate', active: true, has_face_data: true, custom_details: 'Night shift', version: 'v1' };
const OFF = { ...ROW, id: ID2, employee_id: 'E-1002', name: 'Bilal Khan', group_id: 'grp_old', group_name: null, active: false, has_face_data: false, custom_details: '' };
const GROUPS = [
  { site_id: 'grp_main', name: 'Main gate', state: 'active' },
  { site_id: 'grp_two', name: 'Back office', state: 'active' },
  { site_id: 'grp_off', name: 'Annex', state: 'deactivated' },
];
const START = { q: '', state: 'all', group: '', sort: 'employee_id', order: 'asc' };
const props = (over: Partial<EmployeesPageProps> = {}): EmployeesPageProps => ({ canChange: true, params: START, state: { kind: 'ready', items: [ROW, OFF], next: null, more: false }, groups: GROUPS, rows: {}, onSearch: vi.fn(), onMore: vi.fn(), onEdit: vi.fn(), onSetActive: vi.fn(), onErase: vi.fn(), onRetry: vi.fn(), ...over });

describe('EmployeesPage', () => {
  it('shows ID, name as text, group, face data and state (TC-TEN02-005-J25)', () => {
    render(<EmployeesPage {...props()} />);
    const first = screen.getAllByTestId('employee-row')[0];
    expect(first.textContent).toContain('E-1001');
    expect(first.textContent).toContain('Asha <b>Rao</b>');
    expect(first.querySelector('b')).toBeNull();
    expect(first.textContent).toContain('Main gate');
    expect(first.textContent).toContain('Night shift');
    expect(first.textContent).toContain('Yes');
    const second = screen.getAllByTestId('employee-row')[1];
    expect(second.textContent).toContain('Not in a listed group');
    expect(second.textContent).toContain('No');
    expect(second.querySelector('.badge')?.textContent).toBe('Deactivated');
    expect(screen.getAllByRole('columnheader')).toHaveLength(6);
  });

  it('a viewer sees the table with no Action column and no row buttons (TC-TEN02-009-J20)', () => {
    render(<EmployeesPage {...props({ canChange: false })} />);
    expect(screen.getAllByRole('columnheader')).toHaveLength(5);
    expect(screen.queryByRole('button', { name: 'Edit' })).toBeNull();
    expect(screen.queryByRole('button', { name: 'Deactivate' })).toBeNull();
    expect(screen.getByRole('button', { name: 'Search' })).toBeTruthy();
    expect(screen.getByText(/only a tenant administrator can change it/)).toBeTruthy();
  });

  it('sends the search text, state, group and sort together (TC-TEN02-005-J26)', () => {
    const p = props();
    render(<EmployeesPage {...p} />);
    fireEvent.change(screen.getByLabelText(/^Search/), { target: { value: 'asha' } });
    fireEvent.change(screen.getByLabelText('State'), { target: { value: 'active' } });
    fireEvent.change(screen.getByLabelText('Group'), { target: { value: 'grp_two' } });
    fireEvent.change(screen.getByLabelText('Sort'), { target: { value: 'name:desc' } });
    fireEvent.click(screen.getByRole('button', { name: 'Search' }));
    expect(p.onSearch).toHaveBeenCalledWith({ q: 'asha', state: 'active', group: 'grp_two', sort: 'name', order: 'desc' });
  });

  it('shows the empty message that fits: nobody yet, or nobody found (TC-TEN02-005-E24)', () => {
    const a = render(<EmployeesPage {...props({ state: { kind: 'ready', items: [], next: null, more: false } })} />);
    expect(screen.getByTestId('empty').textContent).toContain('No employees yet');
    a.unmount();
    render(<EmployeesPage {...props({ params: { ...START, q: 'zzz' }, state: { kind: 'ready', items: [], next: null, more: false } })} />);
    expect(screen.getByTestId('empty').textContent).toContain('No employees found');
  });

  it('shows loading, failed (with Try again), forbidden and invalid (TC-TEN02-005-E25)', () => {
    const a = render(<EmployeesPage {...props({ state: { kind: 'loading' } })} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    a.unmount();
    const p = props({ state: { kind: 'failed' } });
    const b = render(<EmployeesPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(p.onRetry).toHaveBeenCalled();
    b.unmount();
    const c = render(<EmployeesPage {...props({ state: { kind: 'forbidden' } })} />);
    expect(screen.getByTestId('employees-forbidden')).toBeTruthy();
    c.unmount();
    render(<EmployeesPage {...props({ state: { kind: 'invalid' } })} />);
    expect(screen.getByTestId('employees-invalid')).toBeTruthy();
  });

  it('shows Show more only when there is a next page and asks for it (TC-TEN02-005-J27)', () => {
    const a = render(<EmployeesPage {...props()} />);
    expect(screen.queryByRole('button', { name: 'Show more' })).toBeNull();
    a.unmount();
    const p = props({ state: { kind: 'ready', items: [ROW], next: 'CUR', more: false } });
    render(<EmployeesPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Show more' }));
    expect(p.onMore).toHaveBeenCalled();
  });

  it('edit opens a form with the current values, offers active groups and the current one, and Save sends the trimmed values (TC-TEN02-006-J24)', () => {
    const p = props();
    render(<EmployeesPage {...p} />);
    fireEvent.click(screen.getAllByRole('button', { name: 'Edit' })[0]);
    const group = screen.getByLabelText('Group', { selector: 'select#g-' + ID }) as HTMLSelectElement;
    expect([...group.options].map((o) => o.value)).toEqual(['grp_main', 'grp_two']);
    fireEvent.change(screen.getByLabelText(/^Name/), { target: { value: '  Asha R. Rao ' } });
    fireEvent.change(group, { target: { value: 'grp_two' } });
    fireEvent.change(screen.getByLabelText('Custom details'), { target: { value: ' Day shift ' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    expect(p.onEdit).toHaveBeenCalledWith(ROW, 'Asha R. Rao', 'grp_two', 'Day shift');
  });

  it('a person in a group that is not listed keeps it as the choice, and Cancel sends nothing (TC-TEN02-006-J25)', () => {
    const p = props();
    render(<EmployeesPage {...p} />);
    fireEvent.click(screen.getAllByRole('button', { name: 'Edit' })[1]);
    const group = screen.getByLabelText('Group', { selector: 'select#g-' + ID2 }) as HTMLSelectElement;
    expect(group.value).toBe('grp_old');
    expect(group.options[0].textContent).toBe('Not in a listed group');
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(p.onEdit).not.toHaveBeenCalled();
    expect(screen.queryByTestId('edit-form')).toBeNull();
  });

  it('an empty name is not sent (TC-TEN02-006-E23)', () => {
    const p = props();
    render(<EmployeesPage {...p} />);
    fireEvent.click(screen.getAllByRole('button', { name: 'Edit' })[0]);
    fireEvent.change(screen.getByLabelText(/^Name/), { target: { value: '   ' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    expect(p.onEdit).not.toHaveBeenCalled();
  });

  it('delete asks first, then erases only after the confirmation (TC-API07-002-J72)', () => {
    const p = props();
    render(<EmployeesPage {...p} />);
    fireEvent.click(screen.getAllByRole('button', { name: 'Delete data' })[0]);
    expect(p.onErase).not.toHaveBeenCalled();
    expect(screen.getByTestId('erase-ask')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(screen.queryByTestId('erase-ask')).toBeNull();
    fireEvent.click(screen.getAllByRole('button', { name: 'Delete data' })[0]);
    fireEvent.click(screen.getByRole('button', { name: 'Yes, delete for good' }));
    expect(p.onErase).toHaveBeenCalledWith(ID);
  });

  it('a viewer sees no delete button and an erased row shows its message only (TC-API07-002-S71)', () => {
    const { unmount } = render(<EmployeesPage {...props({ canChange: false })} />);
    expect(screen.queryByRole('button', { name: 'Delete data' })).toBeNull();
    unmount();
    render(<EmployeesPage {...props({ rows: { [ID]: { kind: 'erased' } } })} />);
    expect(screen.getByTestId('employee-change-erased').textContent).toContain('gone for good');
    expect(screen.getAllByRole('button', { name: 'Delete data' })).toHaveLength(1);
  });

  it('deactivates an active person and activates a deactivated one (TC-TEN02-007-J23)', () => {
    const p = props();
    render(<EmployeesPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Deactivate' }));
    expect(p.onSetActive).toHaveBeenCalledWith(ID, 'deactivated');
    fireEvent.click(screen.getByRole('button', { name: 'Activate' }));
    expect(p.onSetActive).toHaveBeenCalledWith(ID2, 'active');
  });

  it.each([['edited', 'employee-change-edited'], ['activated', 'employee-change-activated'], ['deactivated', 'employee-change-deactivated'], ['invalid', 'employee-change-invalid'], ['changed', 'employee-change-changed'], ['id_in_group', 'employee-change-id_in_group'], ['invalid_transition', 'employee-change-invalid_transition'], ['not_found', 'employee-change-not_found'], ['forbidden', 'employee-change-forbidden'], ['failed', 'employee-change-failed']] as const)('shows the row outcome %s (TC-TEN02-006-E24)', (kind, id) => {
    render(<EmployeesPage {...props({ rows: { [ID]: { kind } } })} />);
    expect(screen.getByTestId(id)).toBeTruthy();
  });
});

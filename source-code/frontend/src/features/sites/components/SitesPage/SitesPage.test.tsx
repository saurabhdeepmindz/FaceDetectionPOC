/**
 * @file     src/features/sites/components/SitesPage/SitesPage.test.tsx
 * @module   Sites
 * @description
 *   Tests of SitesPage.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-04
 * @contract C-TEN04-01
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SitesPage } from './SitesPage';
import type { SitesPageProps } from './SitesPage';

const ID = 'grp_0123456789abcdef0123';
const ID2 = 'grp_aaaaaaaaaaaaaaaaaaaa';
const ROW = { site_id: ID, name: 'Gate <b>1</b>', state: 'active', employee_count: 212 };
const OFF = { site_id: ID2, name: 'Annex', state: 'deactivated', employee_count: 4 };
const props = (over: Partial<SitesPageProps> = {}): SitesPageProps => ({ canChange: true, state: { kind: 'ready', items: [ROW, OFF] }, addOutcome: { kind: 'idle' }, rows: {}, onAdd: vi.fn(), onRename: vi.fn(), onSetState: vi.fn(), onRetry: vi.fn(), ...over });

describe('SitesPage', () => {
  it('shows name as text, the group id, the employee count and the state (TC-TEN04-006-J23)', () => {
    render(<SitesPage {...props()} />);
    const first = screen.getAllByTestId('site-row')[0];
    expect(first.textContent).toContain('Gate <b>1</b>');
    expect(first.querySelector('b')).toBeNull();
    expect(first.textContent).toContain(ID);
    expect(first.textContent).toContain('212');
    expect(screen.getByText('Deactivated')).toBeTruthy();
    expect(screen.getAllByRole('columnheader')).toHaveLength(5);
  });

  it('a viewer sees the table with no form, no Action column and no buttons (TC-TEN04-010-J20)', () => {
    render(<SitesPage {...props({ canChange: false })} />);
    expect(screen.queryByTestId('site-form')).toBeNull();
    expect(screen.getAllByRole('columnheader')).toHaveLength(4);
    expect(screen.queryByRole('button')).toBeNull();
    expect(screen.getByText(/only a tenant administrator can change it/)).toBeTruthy();
  });

  it('shows the empty (with its own words for a viewer), loading, failed and forbidden states (TC-TEN04-006-E23)', () => {
    const a = render(<SitesPage {...props({ state: { kind: 'ready', items: [] } })} />);
    expect(screen.getByTestId('empty').textContent).toContain('Add the first one');
    a.unmount();
    const v = render(<SitesPage {...props({ canChange: false, state: { kind: 'ready', items: [] } })} />);
    expect(screen.getByTestId('empty').textContent).toContain('has not added one');
    v.unmount();
    const b = render(<SitesPage {...props({ state: { kind: 'loading' } })} />);
    expect(screen.getByTestId('loading')).toBeTruthy();
    b.unmount();
    const p = props({ state: { kind: 'failed' } });
    const c = render(<SitesPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(p.onRetry).toHaveBeenCalled();
    c.unmount();
    render(<SitesPage {...props({ state: { kind: 'forbidden' } })} />);
    expect(screen.getByTestId('sites-forbidden')).toBeTruthy();
  });

  it('adds with the trimmed name and sends nothing for a blank one (TC-TEN04-007-J23)', () => {
    const p = props();
    render(<SitesPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Add' }));
    expect(p.onAdd).not.toHaveBeenCalled();
    fireEvent.change(screen.getByLabelText(/^Name/), { target: { value: '  North gate  ' } });
    fireEvent.click(screen.getByRole('button', { name: 'Add' }));
    expect(p.onAdd).toHaveBeenCalledWith('North gate');
  });

  it.each(['invalid', 'duplicate', 'too_many', 'forbidden', 'failed'] as const)('shows a refused add: %s (TC-TEN04-007-E24)', (kind) => {
    render(<SitesPage {...props({ addOutcome: { kind } })} />);
    expect(screen.getByTestId(`site-${kind}`)).toBeTruthy();
  });

  it('says an add was made (TC-TEN04-007-J24)', () => {
    render(<SitesPage {...props({ addOutcome: { kind: 'added' } })} />);
    expect(screen.getByTestId('site-added')).toBeTruthy();
  });

  it('renames: opens a field with the old name, Save sends the new one, Cancel sends nothing (TC-TEN04-008-J23)', () => {
    const p = props();
    render(<SitesPage {...p} />);
    fireEvent.click(screen.getAllByRole('button', { name: 'Rename' })[0]);
    fireEvent.click(screen.getByRole('button', { name: 'Cancel' }));
    expect(p.onRename).not.toHaveBeenCalled();
    fireEvent.click(screen.getAllByRole('button', { name: 'Rename' })[0]);
    fireEvent.change(screen.getByLabelText(/^New name of/), { target: { value: ' North gate ' } });
    fireEvent.click(screen.getByRole('button', { name: 'Save' }));
    expect(p.onRename).toHaveBeenCalledWith(ID, 'North gate');
  });

  it('deactivates an active entry and activates a deactivated one (TC-TEN04-009-J20)', () => {
    const p = props();
    render(<SitesPage {...p} />);
    fireEvent.click(screen.getByRole('button', { name: 'Deactivate' }));
    expect(p.onSetState).toHaveBeenCalledWith(ID, 'deactivated');
    fireEvent.click(screen.getByRole('button', { name: 'Activate' }));
    expect(p.onSetState).toHaveBeenCalledWith(ID2, 'active');
  });

  it('warns on the last active entry only (TC-TEN04-009-J21)', () => {
    const a = render(<SitesPage {...props()} />);
    expect(screen.getByText(/last active group/)).toBeTruthy();
    a.unmount();
    render(<SitesPage {...props({ state: { kind: 'ready', items: [ROW, { ...OFF, state: 'active' }] } })} />);
    expect(screen.queryByText(/last active group/)).toBeNull();
  });

  it.each([['renamed', 'site-change-renamed'], ['activated', 'site-change-activated'], ['deactivated', 'site-change-deactivated'], ['invalid', 'site-change-invalid'], ['duplicate', 'site-change-duplicate'], ['invalid_transition', 'site-change-invalid_transition'], ['forbidden', 'site-change-forbidden'], ['failed', 'site-change-failed']] as const)('shows the row outcome %s (TC-TEN04-008-E24)', (kind, id) => {
    render(<SitesPage {...props({ rows: { [ID]: { kind } } })} />);
    expect(screen.getByTestId(id)).toBeTruthy();
  });
});

/**
 * @file     src/features/employees/components/DirectoryPanel/DirectoryPanel.test.tsx
 * @module   Employees
 * @description
 *   Tests of the registered directory on the dashboard. @tc TC-TEN01-032-J01 TC-TEN01-032-S02
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-030, US-TEN01-031, US-TEN01-032
 * @subtask  ST-TEN01-030-FE-02
 * @contract C-TEN01-30
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { DirectoryPanel } from './DirectoryPanel';

const ROW = { id: '00000000-0000-4000-8000-000000000001', employee_id: 'E-1', name: 'Asha Rao', group_id: 'g', group_name: 'Gate A', active: true, has_face_data: true, custom_details: '', version: 'v' };
const list = () => vi.fn().mockResolvedValue({ kind: 'ok', page: { items: [ROW], next_cursor: null } });

describe('DirectoryPanel', () => {
  it('lists people and goes to the Employees page to add (TC-TEN01-032-J01)', async () => {
    const add = vi.fn();
    render(<DirectoryPanel canChange onSessionEnded={vi.fn()} onAdd={add} service={{ list: list(), erase: vi.fn() }} />);
    expect((await screen.findByTestId('directory-row')).textContent).toContain('Asha Rao');
    fireEvent.click(screen.getByText('Add person'));
    expect(add).toHaveBeenCalled();
  });

  it('asks before erasing, then erases and reloads (TC-TEN01-032-J02)', async () => {
    const erase = vi.fn().mockResolvedValue({ kind: 'erased' });
    const service = { list: list(), erase };
    render(<DirectoryPanel canChange onSessionEnded={vi.fn()} onAdd={vi.fn()} service={service} />);
    fireEvent.click(await screen.findByText('Delete Asha Rao'));
    expect(erase).not.toHaveBeenCalled();
    fireEvent.click(screen.getByText('Yes, erase'));
    await waitFor(() => expect(erase).toHaveBeenCalledWith(ROW.id));
    await waitFor(() => expect(service.list).toHaveBeenCalledTimes(2));
    expect(screen.getByTestId('directory-note').textContent).toContain('erased');
  });

  it('keeps the person when the owner says Keep, and hides Add and Delete from a Viewer (TC-TEN01-032-S02)', async () => {
    const erase = vi.fn();
    const { unmount } = render(<DirectoryPanel canChange onSessionEnded={vi.fn()} onAdd={vi.fn()} service={{ list: list(), erase }} />);
    fireEvent.click(await screen.findByText('Delete Asha Rao'));
    fireEvent.click(screen.getByText('Keep'));
    expect(erase).not.toHaveBeenCalled();
    unmount();
    render(<DirectoryPanel canChange={false} onSessionEnded={vi.fn()} onAdd={vi.fn()} service={{ list: list(), erase }} />);
    await screen.findByTestId('directory-row');
    expect(screen.queryByText('Add person')).toBeNull();
    expect(screen.queryByText('Delete Asha Rao')).toBeNull();
  });

  it('ends the session on 401', async () => {
    const ended = vi.fn();
    render(<DirectoryPanel canChange onSessionEnded={ended} onAdd={vi.fn()} service={{ list: vi.fn().mockResolvedValue({ kind: 'session_ended' }), erase: vi.fn() }} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});

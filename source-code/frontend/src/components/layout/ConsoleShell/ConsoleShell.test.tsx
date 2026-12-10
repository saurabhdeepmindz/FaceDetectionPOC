/**
 * @file     src/components/layout/ConsoleShell/ConsoleShell.test.tsx
 * @module   Layout
 * @description
 *   Tests of the console frame.
 *   In plain words: menu per role, the open page marked, Sign out, the menu button.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-021
 * @subtask  ST-LGN01-021-FE-11
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { ConsoleShell } from './ConsoleShell';

describe('ConsoleShell', () => {
  it('shows the brand, the workspace and the items of the role (TC-LGN01-021-J01)', () => {
    render(<ConsoleShell role="platform_support" path="/platform/overview" onSignOut={vi.fn()}><p>page</p></ConsoleShell>);
    expect(screen.getByText('FaceDetectAPI')).toBeTruthy();
    expect(screen.getByTestId('console-workspace').textContent).toContain('Platform Support');
    expect(screen.getAllByRole('link').map((l) => l.textContent)).toEqual(['FDFaceDetectAPIAdministration console', 'Platform Overview', 'Tenant List and Status', 'Platform Usage Report', 'Models and Parameters', 'Parameter Approvals', 'Parameter History', 'Change a Parameter Directly', 'Platform Administrator Users', 'Action Log', 'Sign-in Settings']);
    expect(screen.getByText('page')).toBeTruthy();
  });

  it('marks the open page (TC-LGN01-021-J01)', () => {
    render(<ConsoleShell role="tenant_admin" path="/api-keys" onSignOut={vi.fn()}>x</ConsoleShell>);
    const current = screen.getByRole('link', { current: 'page' });
    expect(current.textContent).toBe('API Keys');
    expect(current.className).toContain('active');
  });

  it('shows no item while the role is not known and keeps Sign out (TC-LGN01-021-E01)', () => {
    render(<ConsoleShell role={null} path="/dashboard" onSignOut={vi.fn()}>x</ConsoleShell>);
    expect(screen.queryByRole('link', { name: 'Dashboard' })).toBeNull();
    expect(screen.getByRole('button', { name: 'Sign out' })).toBeTruthy();
  });

  it('Sign out calls the handler once per click (TC-LGN01-021-J01)', () => {
    const out = vi.fn();
    render(<ConsoleShell role="tenant_viewer" path="/dashboard" onSignOut={out}>x</ConsoleShell>);
    fireEvent.click(screen.getByRole('button', { name: 'Sign out' }));
    expect(out).toHaveBeenCalledTimes(1);
  });

  it('the menu button opens and closes the side menu (TC-LGN01-021-J01)', () => {
    render(<ConsoleShell role="tenant_viewer" path="/dashboard" onSignOut={vi.fn()}>x</ConsoleShell>);
    const button = screen.getByRole('button', { name: 'Open menu' });
    fireEvent.click(button);
    expect(screen.getByTestId('console-side').className).toContain('open');
    expect(button.getAttribute('aria-expanded')).toBe('true');
    fireEvent.click(button);
    expect(screen.getByTestId('console-side').className).not.toContain('open');
  });
});

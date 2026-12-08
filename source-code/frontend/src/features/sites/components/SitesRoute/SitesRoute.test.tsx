/**
 * @file     src/features/sites/components/SitesRoute/SitesRoute.test.tsx
 * @module   Sites
 * @description
 *   Tests of SitesRoute.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010
 * @subtask  ST-TEN04-006-FE-05
 * @contract C-TEN04-01
 */
import { render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { SitesRoute } from './SitesRoute';

const ROW = { site_id: 'grp_0123456789abcdef0123', name: 'Main gate', state: 'active', employee_count: 0 };

describe('SitesRoute', () => {
  it('loads and shows the entries; a viewer gets no change buttons (TC-TEN04-006-J24)', async () => {
    const service = { list: vi.fn(async () => ({ kind: 'ok' as const, items: [ROW] })), add: vi.fn(), rename: vi.fn(), setState: vi.fn() };
    const a = render(<SitesRoute canChange={false} onSessionEnded={vi.fn()} service={service as never} />);
    await waitFor(() => expect(screen.getAllByTestId('site-row')).toHaveLength(1));
    expect(screen.queryByRole('button', { name: 'Deactivate' })).toBeNull();
    a.unmount();
    render(<SitesRoute canChange onSessionEnded={vi.fn()} service={service as never} />);
    await waitFor(() => expect(screen.getByRole('button', { name: 'Deactivate' })).toBeTruthy());
  });

  it('an ended session is reported (TC-TEN04-006-E24)', async () => {
    const service = { list: vi.fn(async () => ({ kind: 'session_ended' as const })), add: vi.fn(), rename: vi.fn(), setState: vi.fn() };
    const ended = vi.fn();
    render(<SitesRoute canChange onSessionEnded={ended} service={service as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});

/**
 * @file     src/features/approvals/components/ResetRequestsRoute/ResetRequestsRoute.test.tsx
 * @module   Approvals
 * @description
 *   Tests of the reset requests route.
 *   In plain words: the list loads, a click approves, an ended session is passed on.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-LGN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-LGN01-011
 * @subtask  ST-LGN01-011-FE-07
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import type { OpenRequest } from '../../types/resetRequests.types';
import { ResetRequestsRoute } from './ResetRequestsRoute';

const ID = '11111111-1111-4111-8111-111111111111';
const ITEM = { id: ID, username: 'v@a.example', role: 'tenant_viewer', kind: 'password', requestedAt: '2026-12-08T09:00:00+00:00', expiresAt: '2026-12-15T09:00:00+00:00', locked: false } as OpenRequest;

describe('ResetRequestsRoute', () => {
  it('loads the list and approves on a click (TC-LGN01-011-J01)', async () => {
    const service = { list: vi.fn(async () => ({ kind: 'ok' as const, items: [ITEM] })), approve: vi.fn(async () => ({ kind: 'approved' as const })), unlock: vi.fn() };
    render(<ResetRequestsRoute onSessionEnded={vi.fn()} service={service} />);
    await waitFor(() => expect(screen.getByTestId('request-row')).toBeTruthy());
    fireEvent.click(screen.getByRole('button', { name: 'Approve' }));
    await waitFor(() => expect(screen.getByTestId('row-approved')).toBeTruthy());
    expect(service.approve).toHaveBeenCalledWith(ID, expect.stringMatching(/^approve-/));
  });

  it('passes an ended session on (TC-LGN01-011-E03)', async () => {
    const onSessionEnded = vi.fn();
    const service = { list: vi.fn(async () => ({ kind: 'session_ended' as const })), approve: vi.fn(), unlock: vi.fn() };
    render(<ResetRequestsRoute onSessionEnded={onSessionEnded} service={service} />);
    await waitFor(() => expect(onSessionEnded).toHaveBeenCalled());
  });
});

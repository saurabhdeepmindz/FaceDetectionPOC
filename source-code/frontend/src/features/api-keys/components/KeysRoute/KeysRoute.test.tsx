/**
 * @file     src/features/api-keys/components/KeysRoute/KeysRoute.test.tsx
 * @module   ApiKeys
 * @description
 *   Tests of KeysRoute.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN05-001, US-TEN05-002, US-TEN05-003
 * @subtask  ST-TEN05-001-FE-05
 * @contract C-TEN05-01
 */
import { render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { KeysRoute } from './KeysRoute';

const ROW = { key_id: 'fdk_abcdefgh1234', label: 'Gate', scopes: ['enroll'], status: 'active', created_at: '2026-12-08T10:00:00Z', last_used_at: null, revoked_at: null };

describe('KeysRoute', () => {
  it('loads and shows the keys (TC-TEN05-001-J24)', async () => {
    const service = { list: vi.fn(async () => ({ kind: 'ok' as const, items: [ROW] })), create: vi.fn(), revoke: vi.fn() };
    render(<KeysRoute onSessionEnded={vi.fn()} service={service as never} />);
    await waitFor(() => expect(screen.getAllByTestId('key-row')).toHaveLength(1));
  });

  it('an ended session is reported (TC-TEN05-001-E24)', async () => {
    const service = { list: vi.fn(async () => ({ kind: 'session_ended' as const })), create: vi.fn(), revoke: vi.fn() };
    const ended = vi.fn();
    render(<KeysRoute onSessionEnded={ended} service={service as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});

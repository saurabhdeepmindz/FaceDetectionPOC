/**
 * @file     src/features/monitoring/components/AuditTrailPanel/AuditTrailPanel.test.tsx
 * @module   Tenant dashboard
 * @description
 *   Tests of the recent checks panel and of the new dashboard fields. @tc TC-TEN01-030-J01 TC-TEN01-030-F02 TC-TEN01-031-P03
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

import { AuditLogService } from '../../services/auditLog.service';
import { readKpiSummary } from '../../types/kpis.types';
import { readLogPage } from '../../types/auditLog.types';
import { AuditTrailPanel } from './AuditTrailPanel';

const ROW = { check_id: 'req-1', time: '2026-12-11T04:00:00Z', key_prefix: 'k', group: 'Gate A', call: 'identify', outcome: 'matched', reason_code: null, total_ms: 120, photos: 1, device: null, person: { id: 'E-1', name: 'Asha Rao' }, match_percent: 93 };
const OTHER = { ...ROW, check_id: 'req-2', outcome: 'refused', reason_code: 'ROAMING_TOO_FAR', person: null, match_percent: null };
const page = (rows: unknown[]) => ({ kind: 'ok', page: { rows, next_cursor: null, from: '2026-12-05', to: '2026-12-11', retention_days: 92, empty: rows.length === 0 } });

describe('AuditTrailPanel', () => {
  it('shows the person, the status and the match percent (TC-TEN01-030-J01)', async () => {
    const service = { page: vi.fn().mockResolvedValue(page([ROW, OTHER])) };
    render(<AuditTrailPanel service={service} onSessionEnded={vi.fn()} />);
    const rows = await screen.findAllByTestId('trail-row');
    expect(rows).toHaveLength(2);
    expect(rows[0]!.textContent).toContain('Asha Rao');
    expect(rows[0]!.textContent).toContain('93% match');
    expect(rows[1]!.textContent).toContain('Not recognised');
    expect(rows[1]!.textContent).toContain('ROAMING_TOO_FAR');
    fireEvent.click(rows[0]!);
    expect(screen.getByTestId('trail-more').textContent).toContain('req-1');
  });

  it('asks the server for the chosen kind and the search text (TC-TEN01-030-J02)', async () => {
    const service = { page: vi.fn().mockResolvedValue(page([])) };
    render(<AuditTrailPanel service={service} onSessionEnded={vi.fn()} />);
    await screen.findByTestId('trail-empty');
    fireEvent.click(screen.getByText('Roaming'));
    await waitFor(() => expect(service.page).toHaveBeenLastCalledWith(expect.objectContaining({ kind: 'roaming' }), null, 10));
    fireEvent.change(screen.getByLabelText('Search by name, ID or request'), { target: { value: 'Asha' } });
    fireEvent.submit(screen.getByTestId('audit-trail-search'));
    await waitFor(() => expect(service.page).toHaveBeenLastCalledWith(expect.objectContaining({ kind: 'roaming', search: 'Asha' }), null, 10));
  });

  it('ends the session on 401 and shows a retry on failure (TC-TEN01-030-F02)', async () => {
    const ended = vi.fn();
    const { unmount } = render(<AuditTrailPanel service={{ page: vi.fn().mockResolvedValue({ kind: 'session_ended' }) }} onSessionEnded={ended} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
    unmount();
    render(<AuditTrailPanel service={{ page: vi.fn().mockResolvedValue({ kind: 'failed' }) }} onSessionEnded={ended} />);
    expect(await screen.findByTestId('trail-failed')).not.toBeNull();
  });
});

describe('the readers and the service (TC-TEN01-031-P03)', () => {
  it('reads the person and match percent, and old answers without them', () => {
    const body = { rows: [ROW, { ...ROW, check_id: 'old', person: undefined, match_percent: undefined }], next_cursor: null, from: '2026-12-05', to: '2026-12-11', retention_days: 92, empty: false };
    const got = readLogPage(body);
    expect(got?.rows[0]?.person).toEqual({ id: 'E-1', name: 'Asha Rao' });
    expect(got?.rows[0]?.match_percent).toBe(93);
    expect(got?.rows[1]?.person).toBeNull();
  });

  it('refuses a search that is not plain words before any call', async () => {
    const transport = vi.fn().mockResolvedValue({ status: 200, body: {} });
    const svc = new AuditLogService(transport);
    const bad = await svc.page({ from: '', to: '', outcome: '', call: '', group: '', key: '', check: '', search: "x'; drop" });
    expect(bad.kind).toBe('invalid');
    expect(transport).not.toHaveBeenCalled();
    await svc.page({ from: '', to: '', outcome: '', call: '', group: '', key: '', check: '', kind: 'spoof', search: 'Asha Rao' });
    expect(transport.mock.calls[0]![0]).toContain('kind=spoof');
    expect(transport.mock.calls[0]![0]).toContain('search=Asha+Rao');
  });

  it('reads the new tiles and decision mix, and defaults them for an older server', () => {
    const base = { from: '2026-12-05', to: '2026-12-11', gate: null, tiles: { checks: 5, spoofs_blocked: 0, refused: 1, refused_percent: 20, latency_p95_ms: 10, latency_avg_ms: 8, target_ms: 250 }, outcome_mix: [{ outcome: 'matched', count: 4, share_percent: 80 }], reasons: [], allowance: { limit: 0, used: 0, percent: 0 }, has_data: true, tenant_status: 'active', gates: [], data_to: '2026-12-11T04:00:00Z' };
    const old = readKpiSummary(base);
    expect(old?.tiles.enrolled_profiles).toBe(0);
    expect(old?.decision_mix).toEqual(old?.outcome_mix);
    const next = readKpiSummary({ ...base, tiles: { ...base.tiles, roaming_filtered: 2, enrolled_profiles: 42 }, decision_mix: [{ outcome: 'roaming', count: 2, share_percent: 40 }] });
    expect(next?.tiles.roaming_filtered).toBe(2);
    expect(next?.tiles.enrolled_profiles).toBe(42);
    expect(next?.decision_mix[0]?.outcome).toBe('roaming');
  });
});

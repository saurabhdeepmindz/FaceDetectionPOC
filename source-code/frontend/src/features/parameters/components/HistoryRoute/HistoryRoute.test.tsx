/**
 * @file     src/features/parameters/components/HistoryRoute/HistoryRoute.test.tsx
 * @module   Tenant parameters
 * @description
 *   Tests of the Parameter History route and page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-008, US-PLT05-009
 * @subtask  ST-PLT05-003-FE-07
 * @contract C-PLT05-03, C-PLT05-04, C-PLT05-05, C-PLT05-07
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { HistoryRoute } from './HistoryRoute';

const REQ = { id: 5, key: 'dashboard_default_days', old_value: 7, new_value: 14, reason: 'Longer view', state: 'waiting', origin: 'tenant', requested_by: 'ab***@x.com', requested_at: '2026-12-08T10:00:00+00:00', decided_by: null, decided_at: null, decision_note: null };
const ITEM = { key: 'dashboard_default_days', name: 'Days shown by the Dashboard at first', unit: 'days', default: 7, min: 1, max: 92, safe: null, value: 7, source: 'default', waiting: null, last_decision: null };
const SAFE = { key: 'export_row_limit', name: 'Rows in one CSV export', unit: 'rows', default: 100000, min: 1000, max: 100000, safe: 'down', value: 100000, source: 'default', waiting: null, last_decision: null };
const STRICT = { key: 'min_face_px', name: 'Smallest face (pixels)', unit: 'pixels', default: 80, min: 40, max: 300, safe: null, value: 80, source: 'default', waiting: null, last_decision: null };

const ROW = { ...REQ, state: 'approved', decided_by: 'Platform administrator', decided_at: '2026-12-08T12:00:00+00:00', decision_note: 'fine', tenant: 'Alpha Co' };
const page = (items: unknown[], next: number | null = null) => ({ kind: 'ok', data: { items, next_before: next, read_only: false } });
const make = (items: unknown[] = [ROW], next: number | null = null) => ({
  history: vi.fn().mockResolvedValue(page(items, next)),
  exportHistory: vi.fn().mockResolvedValue({ kind: 'ok', text: 'a', filename: 'parameter-history.csv' }),
});

describe('HistoryRoute (TC-PLT05-008-J01)', () => {
  it('shows who asked, who decided, the old and new value and the reason as text', async () => {
    render(<HistoryRoute platform={false} onSessionEnded={vi.fn()} service={make([{ ...ROW, reason: '<i>Longer</i>' }]) as never} />);
    const row = await screen.findByTestId('history-row');
    expect(row.textContent).toContain('ab***@x.com');
    expect(row.textContent).toContain('Platform administrator');
    expect(row.textContent).toContain('<i>Longer</i>');
    expect(row.querySelector('i')).toBeNull();
    expect(screen.queryByText('Alpha Co')).toBeNull();
    expect(screen.queryByTestId('h-tenant')).toBeNull();
  });
  it('shows the tenant column and the tenant filter for the platform', async () => {
    render(<HistoryRoute platform onSessionEnded={vi.fn()} service={make() as never} />);
    expect((await screen.findByTestId('history-row')).textContent).toContain('Alpha Co');
    expect(screen.getByTestId('h-tenant')).toBeTruthy();
  });
  it('applies a filter, refuses a badly typed tenant and says so', async () => {
    const service = make();
    render(<HistoryRoute platform onSessionEnded={vi.fn()} service={service as never} />);
    await screen.findByTestId('history-row');
    fireEvent.change(screen.getByTestId('h-from'), { target: { value: '2026-12-01' } });
    fireEvent.change(screen.getByTestId('h-key'), { target: { value: 'export_row_limit' } });
    fireEvent.click(screen.getByRole('button', { name: 'Show' }));
    await waitFor(() => expect(service.history).toHaveBeenCalledWith({ from: '2026-12-01', to: '', key: 'export_row_limit', tenant: '' }));
    fireEvent.change(screen.getByTestId('h-tenant'), { target: { value: 'nope' } });
    fireEvent.click(screen.getByRole('button', { name: 'Show' }));
    expect(await screen.findByTestId('history-bad-filter')).toBeTruthy();
  });
  it('exports the CSV through save and reports a refusal', async () => {
    const save = vi.fn();
    const service = make();
    render(<HistoryRoute platform={false} onSessionEnded={vi.fn()} service={service as never} save={save} />);
    await screen.findByTestId('history-row');
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    await waitFor(() => expect(save).toHaveBeenCalledWith('a', 'parameter-history.csv'));
    expect((await screen.findByTestId('history-export-note')).textContent).toContain('saved');
    service.exportHistory.mockResolvedValue({ kind: 'rate_limited' });
    fireEvent.click(screen.getByRole('button', { name: 'Export CSV' }));
    await waitFor(() => expect(screen.getByTestId('history-export-note').textContent).toContain('Too many exports'));
  });
  it('shows more rows on request and an empty period in words', async () => {
    const service = make([ROW], 4);
    render(<HistoryRoute platform={false} onSessionEnded={vi.fn()} service={service as never} />);
    await screen.findByTestId('history-row');
    service.history.mockResolvedValue(page([{ ...ROW, id: 4 }]));
    fireEvent.click(screen.getByRole('button', { name: 'Show more' }));
    await waitFor(() => expect(screen.getAllByTestId('history-row')).toHaveLength(2));
    service.history.mockResolvedValue(page([]));
    fireEvent.click(screen.getByRole('button', { name: 'Show' }));
    expect(await screen.findByTestId('history-empty')).toBeTruthy();
  });
  it('shows each way the read can end and tells the page when the session has ended', async () => {
    for (const [kind, id] of [['forbidden', 'history-forbidden'], ['failed', 'history-failed']] as const) {
      const { unmount } = render(<HistoryRoute platform={false} onSessionEnded={vi.fn()} service={{ ...make(), history: vi.fn().mockResolvedValue({ kind }) } as never} />);
      expect(await screen.findByTestId(id)).toBeTruthy();
      unmount();
    }
    const ended = vi.fn();
    render(<HistoryRoute platform={false} onSessionEnded={ended} service={{ ...make(), history: vi.fn().mockResolvedValue({ kind: 'session_ended' }) } as never} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });

  it('lets the platform choose a tenant by name instead of typing an id (TC-PLT05-009-J12)', async () => {
    const service = make();
    const tenants = { listTenants: vi.fn().mockResolvedValue({ kind: 'ok', page: { items: [{ id: '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11', name: 'Alpha Co', short_code: 'ALPHA' }], total: 1 } }) };
    render(<HistoryRoute platform onSessionEnded={vi.fn()} service={service as never} tenants={tenants as never} />);
    await screen.findByTestId('history-row');
    const picker = await screen.findByRole('combobox', { name: 'Tenant' });
    expect(Array.from((picker as HTMLSelectElement).options).map((o) => o.text)).toEqual(['All tenants', 'Alpha Co (ALPHA)']);
    fireEvent.change(picker, { target: { value: '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11' } });
    fireEvent.click(screen.getByRole('button', { name: 'Show' }));
    await waitFor(() => expect(service.history).toHaveBeenCalledWith({ from: '', to: '', key: '', tenant: '0b9f6d0e-3c1e-4f0a-9d0b-1f0a5c2f7a11' }));
  });
  it('falls back to a typed id when the tenants cannot be read (TC-PLT05-009-J13)', async () => {
    render(<HistoryRoute platform onSessionEnded={vi.fn()} service={make() as never} tenants={{ listTenants: vi.fn().mockResolvedValue({ kind: 'failed' }) } as never} />);
    await screen.findByTestId('history-row');
    expect(screen.getByTestId('h-tenant').tagName).toBe('INPUT');
  });
});


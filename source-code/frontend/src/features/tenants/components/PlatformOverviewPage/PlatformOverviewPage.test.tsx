/**
 * @file     src/features/tenants/components/PlatformOverviewPage/PlatformOverviewPage.test.tsx
 * @module   Platform overview
 * @description
 *   Tests of the platform overview reader, service, hook, page and route.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-005, US-PLT03-006, US-PLT03-007, US-PLT03-008
 * @subtask  ST-PLT03-006-FE-13
 * @contract C-PLT03-03
 */
import { fireEvent, render, renderHook, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

import { PlatformOverviewPage } from './PlatformOverviewPage';
import { PlatformOverviewRoute } from '../PlatformOverviewRoute';
import { usePlatformOverview } from '../../hooks/usePlatformOverview';
import { OverviewService } from '../../services/overview.service';
import { readPlatformOverview } from '../../types/overview.types';

const OVERVIEW = { month: '2026-12', counts: { active: 3, suspended: 1, offboarded: 1 }, total_tenants: 5, checks_this_month: 1000, empty: false,
  busiest: [{ tenant_id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha <b>Industries</b>', code: 'ALPHA', checks: 600, share_percent: 60 }],
  near_allowance: [{ tenant_id: 'a1b2c3d4-0000-4000-8000-000000000001', name: 'Alpha <b>Industries</b>', code: 'ALPHA', used: 850, allowance: 1000, percent: 85 }] };
const ready = (o = OVERVIEW) => ({ kind: 'ready' as const, overview: o });
function show(over: Record<string, unknown> = {}) {
  const props = { state: ready(), canCreate: true, onGo: vi.fn(), onRetry: vi.fn(), ...over } as never as Parameters<typeof PlatformOverviewPage>[0];
  render(<PlatformOverviewPage {...props} />);
  return props;
}

describe('readPlatformOverview (TC-PLT03-005-F01)', () => {
  it('reads a good answer and refuses a missing or mistyped figure', () => {
    expect(readPlatformOverview(OVERVIEW)?.busiest).toHaveLength(1);
    for (const bad of [{ ...OVERVIEW, month: 'x' }, { ...OVERVIEW, counts: { active: -1, suspended: 0, offboarded: 0 } }, { ...OVERVIEW, busiest: [{ tenant_id: 'a' }] }, { ...OVERVIEW, near_allowance: 'x' }, { ...OVERVIEW, empty: 1 }, null, []]) expect(readPlatformOverview(bad)).toBeNull();
  });
});

describe('OverviewService (TC-PLT03-005-F02)', () => {
  const svc = (status: number, body: unknown) => new OverviewService(vi.fn().mockResolvedValue({ status, body }));
  it('turns each status into its own kind', async () => {
    expect((await svc(200, OVERVIEW).read()).kind).toBe('ok');
    expect((await svc(401, undefined).read()).kind).toBe('session_ended');
    expect((await svc(403, undefined).read()).kind).toBe('forbidden');
    expect((await svc(500, undefined).read()).kind).toBe('failed');
    expect((await svc(200, { x: 1 }).read()).kind).toBe('failed');
  });
});

describe('usePlatformOverview (TC-PLT03-006-H01)', () => {
  it('reads, follows a failure and reads again on retry', async () => {
    const service = { read: vi.fn().mockResolvedValueOnce({ kind: 'failed' }).mockResolvedValue({ kind: 'ok', overview: OVERVIEW }) };
    const { result } = renderHook(() => usePlatformOverview(service));
    await waitFor(() => expect(result.current.state.kind).toBe('failed'));
    result.current.retry();
    await waitFor(() => expect(result.current.state.kind).toBe('ready'));
    const throwing = { read: vi.fn().mockRejectedValue(new Error('x')) };
    const thrown = renderHook(() => usePlatformOverview(throwing));
    await waitFor(() => expect(thrown.result.current.state.kind).toBe('failed'));
  });
});

describe('PlatformOverviewPage (TC-PLT03-006-J21)', () => {
  it('shows the four tiles, the busiest tenants and those near their allowance; names are plain text', () => {
    show();
    expect(screen.getByTestId('tile-active').textContent).toContain('3');
    expect(screen.getByTestId('tile-checks').textContent).toContain('1,000');
    expect(screen.getByTestId('busiest-row').textContent).toContain('Alpha <b>Industries</b> (ALPHA)');
    expect(screen.getByTestId('busiest-row').querySelector('b')).toBeNull();
    expect(screen.getByTestId('near-row').textContent).toContain('850 of 1,000 (85%)');
    expect(screen.queryByTestId('overview-view-only')).toBeNull();
  });
  it('sends the tiles, the usage report button and the Limits button to their pages', () => {
    const props = show();
    fireEvent.click(screen.getByTestId('tile-suspended'));
    expect(props.onGo).toHaveBeenLastCalledWith('/platform/tenants');
    fireEvent.click(screen.getByTestId('tile-checks'));
    expect(props.onGo).toHaveBeenLastCalledWith('/platform/usage');
    fireEvent.click(screen.getByRole('button', { name: 'Usage report' }));
    expect(props.onGo).toHaveBeenLastCalledWith('/platform/usage');
    fireEvent.click(screen.getByRole('button', { name: 'Limits' }));
    expect(props.onGo).toHaveBeenLastCalledWith('/platform/tenants/a1b2c3d4-0000-4000-8000-000000000001');
  });
  it('says nothing is near the allowance and that no checks were made', () => {
    show({ state: ready({ ...OVERVIEW, busiest: [], near_allowance: [] }) });
    expect(screen.getByTestId('busiest-none')).toBeTruthy();
    expect(screen.getByTestId('near-none')).toBeTruthy();
  });
  it('shows No tenants yet with Create tenant for a super administrator', () => {
    const props = show({ state: ready({ ...OVERVIEW, empty: true, total_tenants: 0, counts: { active: 0, suspended: 0, offboarded: 0 }, checks_this_month: 0, busiest: [], near_allowance: [] }) });
    expect(screen.getByText('No tenants yet')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Create tenant' }));
    expect(props.onGo).toHaveBeenCalledWith('/tenants/createtenant');
  });
  it('tells support it is read-only and hides Create tenant', () => {
    show({ canCreate: false, state: ready({ ...OVERVIEW, empty: true, busiest: [], near_allowance: [] }) });
    expect(screen.getByTestId('overview-view-only').textContent).toContain('View-only Support');
    expect(screen.queryByRole('button', { name: 'Create tenant' })).toBeNull();
  });
  it('shows loading, forbidden and a failed read with a retry', () => {
    for (const [state, id] of [[{ kind: 'loading' }, 'overview-loading'], [{ kind: 'forbidden' }, 'overview-forbidden']] as const) {
      const r = render(<PlatformOverviewPage state={state} canCreate onGo={vi.fn()} onRetry={vi.fn()} />);
      expect(screen.getByTestId(id)).toBeTruthy();
      r.unmount();
    }
    const props = show({ state: { kind: 'failed' } });
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(props.onRetry).toHaveBeenCalled();
  });
});

describe('PlatformOverviewRoute (TC-PLT03-006-J22)', () => {
  it('shows the page and tells when the session has ended', async () => {
    const a = render(<PlatformOverviewRoute canCreate onGo={vi.fn()} onSessionEnded={vi.fn()} service={{ read: vi.fn().mockResolvedValue({ kind: 'ok', overview: OVERVIEW }) }} />);
    await screen.findByTestId('overview-tiles');
    a.unmount();
    const ended = vi.fn();
    render(<PlatformOverviewRoute canCreate onGo={vi.fn()} onSessionEnded={ended} service={{ read: vi.fn().mockResolvedValue({ kind: 'session_ended' }) }} />);
    await waitFor(() => expect(ended).toHaveBeenCalled());
  });
});

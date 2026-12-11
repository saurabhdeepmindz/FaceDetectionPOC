/**
 * @module   Match policy
 * @description  Tests of the group limits service.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-API-04
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-API04-003, US-API04-004
 * @subtask  ST-API04-004-FE-04
 */
import { describe, expect, it, vi } from 'vitest';

import { GroupLimitsService } from './groupLimits.service';

const STANDARD = { min_height_pct: 18, min_height_px: 80, max_centre_offset_pct: 32, max_yaw: 22, max_pitch: 22, max_roll: 20, dominance_ratio: 1.8, min_confidence: 0.72 };
const RANGES = Object.fromEntries(Object.keys(STANDARD).map((k) => [k, { min: 1, max: 100 }]));
const VIEW = { groups: [{ group_id: 'gate-a', limits: { max_yaw: 30 }, updated_by: 'u1', updated_at: '2026-12-11T10:00:00+00:00' }], standard: STANDARD, ranges: RANGES };
const svc = (status: number, body: unknown) => {
  const t = vi.fn().mockResolvedValue({ status, body });
  return { service: new GroupLimitsService(t), t };
};

describe('GroupLimitsService (TC-API04-003-F10)', () => {
  it('reads the groups, the standard values and the ranges, and sends no tenant', async () => {
    const { service, t } = svc(200, VIEW);
    const r = await service.read();
    expect(t).toHaveBeenCalledWith('/admin/v1/policy/groups', { method: 'GET' });
    expect(r.kind === 'ok' && r.view.groups[0].limits).toEqual({ max_yaw: 30 });
  });
  it('keeps only the groups with a plain name and number limits', async () => {
    const r = await svc(200, { ...VIEW, groups: [...VIEW.groups, { group_id: '../x', limits: {} }, { group_id: 'g2', limits: { max_yaw: 'x' } }] }).service.read();
    expect(r.kind === 'ok' && r.view.groups.map((g) => g.group_id)).toEqual(['gate-a']);
  });
  it('refuses an answer with a missing limit or range', async () => {
    expect((await svc(200, { ...VIEW, standard: { max_yaw: 22 } }).service.read()).kind).toBe('failed');
    expect((await svc(200, { nonsense: true }).service.read()).kind).toBe('failed');
  });
  it('saves with PUT and only the limits, resets with DELETE', async () => {
    const { service, t } = svc(200, {});
    expect(await service.save('gate-a', { max_yaw: 30 })).toEqual({ kind: 'ok' });
    expect(t).toHaveBeenCalledWith('/admin/v1/policy/groups/gate-a', { method: 'PUT', body: { limits: { max_yaw: 30 } } });
    const d = svc(204, undefined);
    expect(await d.service.reset('gate-a')).toEqual({ kind: 'ok' });
    expect(d.t).toHaveBeenCalledWith('/admin/v1/policy/groups/gate-a', { method: 'DELETE' });
  });
  it('refuses a bad group name, no limits, an unknown limit or a value that is not a finite number without a call', async () => {
    const { service, t } = svc(200, {});
    expect(await service.save('../x', { max_yaw: 30 })).toEqual({ kind: 'invalid' });
    expect(await service.save('g', {})).toEqual({ kind: 'invalid' });
    expect(await service.save('g', { max_yaw: NaN })).toEqual({ kind: 'invalid' });
    expect(await service.save('g', { nope: 1 } as never)).toEqual({ kind: 'invalid' });
    expect(await service.reset('a b')).toEqual({ kind: 'invalid' });
    expect(t).not.toHaveBeenCalled();
  });
  it('turns each status into its own kind', async () => {
    for (const [status, kind] of [[400, 'invalid'], [422, 'invalid'], [401, 'session_ended'], [403, 'forbidden'], [404, 'unknown'], [500, 'failed'], [0, 'failed']] as const) {
      expect((await svc(status, undefined).service.save('g', { max_yaw: 30 })).kind).toBe(kind);
    }
  });
});

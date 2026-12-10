/**
 * @file     src/features/monitoring/components/SeriesChart/SeriesChart.tsx
 * @module   Tenant dashboard
 * @description
 *   SeriesChart: checks over time as bars and response time as two lines with the target line.
 *   In plain words: a small drawing made of the points the server sent; the same points are in the table view.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN01-010, US-TEN01-011
 * @subtask  ST-TEN01-010-FE-01
 * @contract C-TEN01-04
 */
import type { SeriesPoint } from '../../types/kpis.types';

export interface SeriesChartProps {
  kind: 'checks' | 'latency';
  points: SeriesPoint[];
  target: number;
  label: string;
}

const W = 600;
const H = 180;
const PAD = 28;

/**
 * @class SeriesChart
 * @story US-TEN01-010, US-TEN01-011
 * @subtask ST-TEN01-010-FE-01
 * @contract C-TEN01-04
 * In plain words: bars for checks; lines for the average and the 95th percentile with a dashed line at the target.
 */
export function SeriesChart({ kind, points, target, label }: SeriesChartProps) {
  const x = (i: number): number => PAD + (points.length <= 1 ? (W - 2 * PAD) / 2 : (i * (W - 2 * PAD)) / (points.length - 1));
  const values = kind === 'checks' ? points.map((p) => p.checks) : points.flatMap((p) => [p.avg_ms, p.p95_ms]).filter((v): v is number => v !== null);
  const top = Math.max(1, ...values, kind === 'latency' ? target : 0);
  const y = (v: number): number => H - PAD - (v / top) * (H - 2 * PAD);
  const line = (pick: (p: SeriesPoint) => number | null): string =>
    points
      .map((p, i) => ({ i, v: pick(p) }))
      .filter((d): d is { i: number; v: number } => d.v !== null)
      .map((d) => `${x(d.i)},${y(d.v)}`)
      .join(' ');
  const bar = Math.max(2, Math.min(24, (W - 2 * PAD) / Math.max(1, points.length) - 2));
  return (
    <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={label} width="100%" data-testid={`chart-${kind}`}>
      <line x1={PAD} y1={H - PAD} x2={W - PAD} y2={H - PAD} stroke="currentColor" opacity={0.4} />
      {kind === 'checks'
        ? points.map((p, i) => <rect key={p.at} x={x(i) - bar / 2} y={y(p.checks)} width={bar} height={H - PAD - y(p.checks)} fill="currentColor" opacity={0.75} />)
        : (
          <>
            <line x1={PAD} y1={y(target)} x2={W - PAD} y2={y(target)} stroke="currentColor" strokeDasharray="4 4" data-testid="chart-target" />
            <polyline points={line((p) => p.avg_ms)} fill="none" stroke="currentColor" strokeWidth={2} />
            <polyline points={line((p) => p.p95_ms)} fill="none" stroke="currentColor" strokeWidth={2} strokeDasharray="1 3" />
          </>
        )}
      <text x={PAD} y={12} fontSize={11} fill="currentColor">{top.toLocaleString('en-US', { maximumFractionDigits: 0 })}</text>
    </svg>
  );
}

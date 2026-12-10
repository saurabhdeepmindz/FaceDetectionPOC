/**
 * @file     src/features/monitoring/components/AccuracyChart/AccuracyChart.tsx
 * @module   Accuracy and speed dashboard
 * @description
 *   A two-line chart of one curve. In plain words: two lines against one scale, drawn with different dashes, and an optional vertical line with its words.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-10
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN10-010, US-TEN10-011
 * @subtask  ST-TEN10-010-FE-01
 * @contract C-TEN10-01, C-TEN10-02, C-TEN10-03, C-TEN10-04
 */
export interface AccuracyChartProps {
  label: string;
  points: { x: number; a: number; b: number }[];
  names: [string, string];
  mark?: { x: number; text: string };
}

const W = 600;
const H = 200;
const PAD = 30;

/**
 * @class AccuracyChart
 * @story US-TEN10-010, US-TEN10-011
 * @subtask ST-TEN10-010-FE-01
 * @contract C-TEN10-02, C-TEN10-03
 * In plain words: the first line is solid and the second dotted, so the two differ without colour; the marked value carries its own words.
 */
export function AccuracyChart({ label, points, names, mark }: AccuracyChartProps) {
  const xs = points.map((p) => p.x);
  const lo = Math.min(...xs);
  const hi = Math.max(...xs);
  const top = Math.max(1e-9, ...points.flatMap((p) => [p.a, p.b]));
  const x = (v: number): number => PAD + (hi === lo ? (W - 2 * PAD) / 2 : ((v - lo) / (hi - lo)) * (W - 2 * PAD));
  const y = (v: number): number => H - PAD - (v / top) * (H - 2 * PAD);
  const line = (pick: (p: { a: number; b: number }) => number): string => points.map((p) => `${x(p.x)},${y(pick(p))}`).join(' ');
  return (
    <figure style={{ margin: 0 }}>
      <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label={label} width="100%" data-testid="accuracy-chart">
        <line x1={PAD} y1={H - PAD} x2={W - PAD} y2={H - PAD} stroke="currentColor" opacity={0.4} />
        <polyline points={line((p) => p.a)} fill="none" stroke="currentColor" strokeWidth={2} />
        <polyline points={line((p) => p.b)} fill="none" stroke="currentColor" strokeWidth={2} strokeDasharray="2 4" />
        {mark ? (
          <>
            <line x1={x(mark.x)} y1={PAD / 2} x2={x(mark.x)} y2={H - PAD} stroke="currentColor" strokeDasharray="6 3" data-testid="accuracy-mark" />
            <text x={x(mark.x) + 4} y={PAD / 2 + 8} fontSize={11} fill="currentColor">{mark.text}</text>
          </>
        ) : null}
        <text x={PAD} y={12} fontSize={11} fill="currentColor">{top.toLocaleString('en-US', { maximumFractionDigits: 2 })}%</text>
        <text x={PAD} y={H - 8} fontSize={11} fill="currentColor">{lo}</text>
        <text x={W - PAD} y={H - 8} fontSize={11} fill="currentColor" textAnchor="end">{hi}</text>
      </svg>
      <figcaption className="help">
        <span aria-hidden="true">{'\u2500\u2500'}</span> {names[0]} {'\u00A0'} <span aria-hidden="true">{'\u00B7 \u00B7 \u00B7'}</span> {names[1]}
      </figcaption>
    </figure>
  );
}

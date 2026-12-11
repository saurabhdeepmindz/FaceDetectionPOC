/**
 * @file     src/features/monitoring/components/OutcomeDonut/OutcomeDonut.tsx
 * @module   Platform dashboard
 * @description
 *   A donut graph of how checks ended.
 *   In plain words: one coloured arc for each outcome, sized by its count, with the total in the middle and a legend that also gives each count in words.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-020, US-PLT03-021
 * @subtask  ST-PLT03-020-FE-02
 * @contract C-PLT03-20
 */
export interface DonutSlice {
  key: string;
  label: string;
  count: number;
}

export interface OutcomeDonutProps {
  slices: DonutSlice[];
  label: string;
}

const COLOURS: Record<string, string> = { matched: '#10b981', not_matched: '#6366f1', refused: '#ef4444', roaming: '#f59e0b', spoof: '#dc2626' };
const R = 52;
const C = 2 * Math.PI * R;

/**
 * @class OutcomeDonut
 * @story US-PLT03-020
 * @subtask ST-PLT03-020-FE-03
 * @contract C-PLT03-20
 * In plain words: draws the ring from the counts; with no calls it draws an empty ring; the legend carries the same numbers so colour is not the only signal.
 */
export function OutcomeDonut({ slices, label }: OutcomeDonutProps) {
  const total = slices.reduce((sum, s) => sum + s.count, 0);
  let offset = 0;
  return (
    <div data-testid="outcome-donut">
      <svg viewBox="0 0 140 140" role="img" aria-label={label} width="180" height="180">
        <circle cx="70" cy="70" r={R} fill="none" stroke="currentColor" opacity={0.12} strokeWidth="18" />
        {total > 0 &&
          slices.filter((s) => s.count > 0).map((s) => {
            const length = (s.count / total) * C;
            const arc = <circle key={s.key} data-testid={`donut-arc-${s.key}`} cx="70" cy="70" r={R} fill="none" stroke={COLOURS[s.key] ?? '#64748b'} strokeWidth="18" strokeDasharray={`${length} ${C - length}`} strokeDashoffset={-offset} transform="rotate(-90 70 70)" />;
            offset += length;
            return arc;
          })}
        <text x="70" y="76" textAnchor="middle" fontSize="20" fontWeight="700" fill="currentColor">{total.toLocaleString('en-US')}</text>
      </svg>
      <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
        {slices.map((s) => (
          <li key={s.key} data-testid={`donut-legend-${s.key}`}>
            <span aria-hidden="true" style={{ display: 'inline-block', width: 10, height: 10, borderRadius: 5, marginRight: 6, background: COLOURS[s.key] ?? '#64748b' }} />
            {s.label}: <strong>{s.count.toLocaleString('en-US')}</strong>
          </li>
        ))}
      </ul>
    </div>
  );
}

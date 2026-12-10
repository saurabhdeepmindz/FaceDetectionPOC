/**
 * @file     src/features/platform-models/types/models.types.ts
 * @module   Platform models and parameters
 * @description
 *   Types of the models and parameters answer and its reader.
 *   In plain words: the shape the page draws; anything that is not this shape is refused, so the page never draws a surprise.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-001
 * @subtask  ST-PLT05-001-FE-01
 * @contract C-PLT05-01
 * @owasp    A01 A03
 */
export interface ModelRow {
  role: string;
  name: string;
  file: string;
  version: string;
  licence: string;
  source: string;
  sha256: string;
}
export interface ParameterRow {
  name: string;
  value: string | number;
  meaning: string;
}
export interface ParameterGroup {
  title: string;
  items: ParameterRow[];
}
export interface ModelsView {
  mode: 'real' | 'stand_in';
  models: ModelRow[];
  groups: ParameterGroup[];
  note: string;
}

const bag = (v: unknown): Record<string, unknown> => (typeof v === 'object' && v !== null ? (v as Record<string, unknown>) : {});
const text = (v: unknown): string | null => (typeof v === 'string' && v.length <= 400 ? v : null);

/** Reads the server answer; returns null when any part is not the expected shape. */
export function readModelsView(body: unknown): ModelsView | null {
  const b = bag(body);
  if ((b.mode !== 'real' && b.mode !== 'stand_in') || !Array.isArray(b.models) || !Array.isArray(b.groups)) return null;
  const models: ModelRow[] = [];
  for (const raw of b.models) {
    const m = bag(raw);
    const row = { role: text(m.role), name: text(m.name), file: text(m.file), version: text(m.version), licence: text(m.licence), source: text(m.source), sha256: text(m.sha256) };
    if (Object.values(row).some((v) => v === null)) return null;
    models.push(row as ModelRow);
  }
  const groups: ParameterGroup[] = [];
  for (const raw of b.groups) {
    const g = bag(raw);
    const title = text(g.title);
    if (title === null || !Array.isArray(g.items)) return null;
    const items: ParameterRow[] = [];
    for (const it of g.items) {
      const i = bag(it);
      const name = text(i.name);
      const meaning = text(i.meaning);
      const value = typeof i.value === 'number' || typeof i.value === 'string' ? i.value : null;
      if (name === null || meaning === null || value === null) return null;
      items.push({ name, value, meaning });
    }
    groups.push({ title, items });
  }
  const note = text(b.note);
  return note === null ? null : { mode: b.mode, models, groups, note };
}

/**
 * @file     src/features/employees/types/employees.types.ts
 * @module   Employees
 * @description
 *   The shape of an employee row and of a group choice.
 *   In plain words: readEmployee and readPage accept only complete, well-typed answers; there is no field for a face template, image or vector.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-01
 * @contract C-TEN02-01
 */

export interface EmployeeRow {
  id: string;
  employee_id: string;
  name: string;
  group_id: string;
  group_name: string | null;
  active: boolean;
  has_face_data: boolean;
  custom_details: string;
  version: string;
}

export interface GroupChoice {
  site_id: string;
  name: string;
  state: string;
}

export interface EmployeePage {
  items: EmployeeRow[];
  next_cursor: string | null;
}

const ID = /^[0-9a-fA-F-]{36}$/;
const isBag = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v);

/** One employee, or null when the answer is not the employee shape. */
export function readEmployee(v: unknown): EmployeeRow | null {
  if (!isBag(v)) return null;
  const { id, employee_id, name, group_id, group_name, active, has_face_data, custom_details, version } = v;
  if (typeof id !== 'string' || !ID.test(id) || typeof employee_id !== 'string' || typeof name !== 'string' || typeof group_id !== 'string') return null;
  if (!(group_name === null || typeof group_name === 'string') || typeof active !== 'boolean' || typeof has_face_data !== 'boolean' || typeof custom_details !== 'string' || typeof version !== 'string') return null;
  return { id, employee_id, name, group_id, group_name, active, has_face_data, custom_details, version };
}

/** A page of the list, or null when the answer is not the page shape. */
export function readPage(body: unknown): EmployeePage | null {
  if (!isBag(body) || !Array.isArray(body.items)) return null;
  const next = body.next_cursor;
  if (!(next === null || typeof next === 'string')) return null;
  const rows = body.items.map(readEmployee);
  return rows.every((r) => r !== null) ? { items: rows as EmployeeRow[], next_cursor: next } : null;
}

/** The group choices from the sites list answer, or null. */
export function readGroups(body: unknown): GroupChoice[] | null {
  if (!isBag(body) || !Array.isArray(body.items)) return null;
  const groups: GroupChoice[] = [];
  for (const g of body.items) {
    if (!isBag(g) || typeof g.site_id !== 'string' || typeof g.name !== 'string' || typeof g.state !== 'string') return null;
    groups.push({ site_id: g.site_id, name: g.name, state: g.state });
  }
  return groups;
}

/**
 * @file     src/features/employees/index.ts
 * @module   Employees
 * @description
 *   Public exports of the employees feature.
 *   In plain words: the only file other features and pages may import from.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-02
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009
 * @subtask  ST-TEN02-005-FE-05
 * @contract C-TEN02-01
 */
export { EmployeesRoute } from './components/EmployeesRoute';
export type { EmployeesRouteProps } from './components/EmployeesRoute';
export { EMPLOYEES_PATH } from './constants/employees.constants';
export { DirectoryPanel } from './components/DirectoryPanel';
export type { DirectoryPanelProps } from './components/DirectoryPanel';

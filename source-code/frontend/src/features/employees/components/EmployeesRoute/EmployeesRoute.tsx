/**
 * @file     src/features/employees/components/EmployeesRoute/EmployeesRoute.tsx
 * @module   Employees
 * @description
 *   The Employee List route.
 *   In plain words: the page and the hook together; an ended session opens the Session ended page.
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
import { useEffect } from 'react';

import { START, useEmployees } from '../../hooks/useEmployees';
import type { EmployeesService } from '../../services/employees.service';
import { EmployeesPage } from '../EmployeesPage';

export interface EmployeesRouteProps {
  canChange: boolean;
  onSessionEnded: () => void;
  service?: Pick<EmployeesService, 'list' | 'groups' | 'edit' | 'setActive' | 'erase'>;
}

/**
 * @class EmployeesRoute
 * @story US-TEN02-005
 * @subtask ST-TEN02-005-FE-05
 * @contract C-TEN02-01
 */
export function EmployeesRoute({ canChange, onSessionEnded, service }: EmployeesRouteProps) {
  const { params, state, groups, rows, search, showMore, edit, setActive, erase } = useEmployees(service);
  useEffect(() => {
    if (state.kind === 'session_ended') onSessionEnded();
  }, [state.kind, onSessionEnded]);
  return (
    <EmployeesPage canChange={canChange} params={params} state={state} groups={groups} rows={rows} onSearch={(p) => void search(p)} onMore={() => void showMore()} onEdit={(r, n, g, d) => void edit(r, n, g, d)} onSetActive={(id, s) => void setActive(id, s)} onErase={(id) => void erase(id)} onRetry={() => void search(START)} />
  );
}

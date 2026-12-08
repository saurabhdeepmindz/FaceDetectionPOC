/**
 * @file     src/app/(console)/platform/tenants/page.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of the tenant list page file.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-18
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
const push = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace, push }) }));
vi.mock('../../../../features/tenants', () => ({
  TenantListRoute: ({ onCreate, onSessionEnded }: { onCreate: () => void; onSessionEnded: () => void }) => (
    <>
      <button data-testid="create" onClick={onCreate} />
      <button data-testid="ended" onClick={onSessionEnded} />
    </>
  ),
}));

import TenantListScreen from './page';

describe('tenant list page file', () => {
  it('Create opens the create page (TC-PLT01-007-J17)', () => {
    render(<TenantListScreen />).getByTestId('create').click();
    expect(push).toHaveBeenCalledWith('/tenants/createtenant');
  });

  it('an ended session opens Session ended with this page to return to (TC-PLT01-007-E16)', () => {
    render(<TenantListScreen />).getByTestId('ended').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=%2Fplatform%2Ftenants');
  });
});

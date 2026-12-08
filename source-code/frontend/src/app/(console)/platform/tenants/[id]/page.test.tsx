/**
 * @file     src/app/(console)/platform/tenants/[id]/page.test.tsx
 * @module   Tenant administration
 * @description
 *   Tests of the tenant detail page file.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-06
 */
import { render } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';

const replace = vi.fn();
const push = vi.fn();
vi.mock('next/navigation', () => ({ useRouter: () => ({ replace, push }), useParams: () => ({ id: 'aaaaaaaa-1111-4111-8111-111111111111' }) }));
vi.mock('../../../../../features/tenants', () => ({
  TenantDetailRoute: ({ tenantId, onBack, onSessionEnded }: { tenantId: string; onBack: () => void; onSessionEnded: () => void }) => (
    <>
      <span data-testid="id">{tenantId}</span>
      <button data-testid="back" onClick={onBack} />
      <button data-testid="ended" onClick={onSessionEnded} />
    </>
  ),
}));

import TenantDetailScreen from './page';

describe('tenant detail page file', () => {
  it('passes the id of the address and Back opens the list (TC-PLT01-004-J20)', () => {
    const r = render(<TenantDetailScreen />);
    expect(r.getByTestId('id').textContent).toBe('aaaaaaaa-1111-4111-8111-111111111111');
    r.getByTestId('back').click();
    expect(push).toHaveBeenCalledWith('/platform/tenants');
  });

  it('an ended session returns to this page (TC-PLT01-004-E22)', () => {
    render(<TenantDetailScreen />).getByTestId('ended').click();
    expect(replace).toHaveBeenCalledWith('/session-ended?return_to=%2Fplatform%2Ftenants%2Faaaaaaaa-1111-4111-8111-111111111111');
  });
});

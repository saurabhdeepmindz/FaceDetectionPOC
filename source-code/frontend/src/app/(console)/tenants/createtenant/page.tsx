/**
 * @file     src/app/(platform)/tenants/createtenant/page.tsx
 * @module   Tenant administration
 * @description
 *   page: default export renders CreateTenantRoute.
 *   In plain words: the page file of the Create Tenant screen; it only joins the route component to the router.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @lld-file docs/modules/PLT/lld/EPIC-PLT-01/LLD-EPIC-PLT-01-tenant-onboarding-and-lifecycle-v0.1.md
 * @pseudo-source docs/modules/PLT/lld/EPIC-PLT-01/pseudo-code/src/app/(platform)/tenants/createtenant/page.tsx
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-010
 * @subtask  ST-PLT01-010-FE-01
 * @contract C-PLT01-02
 */
'use client';

import { useRouter } from 'next/navigation';

import { ROUTES } from '../../../../constants/addressMap';
import { CreateTenantRoute } from '../../../../features/tenants';
import { TENANT_LIST_PATH } from '../../../../features/tenants/constants/tenant.constants';

const HERE = '/tenants/createtenant';

/**
 * @class page
 * @story US-PLT01-010
 * @subtask ST-PLT01-010-FE-01
 * In plain words: the default export renders `CreateTenantRoute`; Cancel and Back go to the tenant list; an ended session opens the Session ended page with this page as the one to return to.
 */
export default function CreateTenantScreen() {
  const router = useRouter();
  const toList = () => router.push(TENANT_LIST_PATH);
  const toEnded = () => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(HERE)}`);
  return (
    <div style={{ maxWidth: 1100, margin: '0 auto' }}>
      <CreateTenantRoute onCancel={toList} onBackToList={toList} onSessionEnded={toEnded} />
    </div>
  );
}

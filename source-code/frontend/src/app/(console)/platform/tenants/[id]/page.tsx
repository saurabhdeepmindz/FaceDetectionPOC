/**
 * @file     src/app/(console)/platform/tenants/[id]/page.tsx
 * @module   Tenant administration
 * @description
 *   The tenant detail page of the console.
 *   In plain words: the default export shows `TenantDetailRoute` for the tenant in the address; Back opens the tenant list; an ended session opens the Session ended page with this page to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-004
 * @subtask  ST-PLT01-004-FE-06
 * @contract C-PLT01-04
 */
'use client';

import { useParams, useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../../../constants/addressMap';
import { TenantDetailRoute } from '../../../../../features/tenants';
import { TENANT_LIST_PATH } from '../../../../../features/tenants/constants/tenant.constants';

/**
 * @class page
 * @story US-PLT01-004
 * @subtask ST-PLT01-004-FE-06
 * In plain words: the page behind a tenant row of the list.
 */
export default function TenantDetailScreen() {
  const router = useRouter();
  const params = useParams<{ id: string }>();
  const id = typeof params?.id === 'string' ? params.id : '';
  const toList = useCallback(() => router.push(TENANT_LIST_PATH), [router]);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(`${TENANT_LIST_PATH}/${id}`)}`), [router, id]);
  return <TenantDetailRoute tenantId={id} onBack={toList} onSessionEnded={toEnded} />;
}

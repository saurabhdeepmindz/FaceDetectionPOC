/**
 * @file     src/app/(console)/platform/tenants/page.tsx
 * @module   Tenant administration
 * @description
 *   The tenant list page of the console.
 *   In plain words: the default export shows `TenantListRoute`; Create tenant opens the create page; an ended session opens the Session ended page.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-01
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT01-007
 * @subtask  ST-PLT01-007-FE-18
 * @contract C-PLT01-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { TenantListRoute } from '../../../../features/tenants';
import { TENANT_LIST_PATH } from '../../../../features/tenants/constants/tenant.constants';

/**
 * @class page
 * @story US-PLT01-007
 * @subtask ST-PLT01-007-FE-18
 * In plain words: the page behind the Tenant List and Status menu item.
 */
export default function TenantListScreen() {
  const router = useRouter();
  const toCreate = useCallback(() => router.push('/tenants/createtenant'), [router]);
  const toOpen = useCallback((id: string) => router.push(`${TENANT_LIST_PATH}/${id}`), [router]);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(TENANT_LIST_PATH)}`), [router]);
  return <TenantListRoute onCreate={toCreate} onOpen={toOpen} onSessionEnded={toEnded} />;
}

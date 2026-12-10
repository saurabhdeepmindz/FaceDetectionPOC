/**
 * @file     src/app/(console)/platform/usage/page.tsx
 * @module   Platform usage
 * @description
 *   The Platform Usage Report page of the console.
 *   In plain words: the default export shows `PlatformUsageRoute`; the period and tenant are kept in the address; an ended session opens the Session ended page with this page as the one to return to.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-03
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT03-009
 * @subtask  ST-PLT03-009-FE-01
 * @contract C-PLT03-01
 */
'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useEffect, useState } from 'react';

import { ROUTES } from '../../../../constants/addressMap';
import { PLATFORM_USAGE_PATH, PlatformUsageRoute } from '../../../../features/usage';

const MONTH = /^\d{4}-(0[1-9]|1[0-2])$/;
const TENANT = /^[A-Za-z0-9-]{8,64}$/;

/**
 * @class page
 * @story US-PLT03-009
 * @subtask ST-PLT03-009-FE-01
 * In plain words: the page behind the Platform Usage Report menu item.
 */
export default function PlatformUsageScreen() {
  const router = useRouter();
  const [initial, setInitial] = useState<{ from?: string; to?: string; tenant?: string } | null>(null);
  useEffect(() => {
    const q = new URLSearchParams(window.location.search);
    const from = q.get('from');
    const to = q.get('to');
    const tenant = q.get('tenant');
    setInitial({ from: from !== null && MONTH.test(from) ? from : undefined, to: to !== null && MONTH.test(to) ? to : undefined, tenant: tenant !== null && TENANT.test(tenant) ? tenant : undefined });
  }, []);
  const toEnded = useCallback(() => router.replace(`${ROUTES.sessionEnded}?return_to=${encodeURIComponent(PLATFORM_USAGE_PATH)}`), [router]);
  const inAddress = useCallback((f: { from?: string; to?: string; tenant?: string }) => {
    const q = new URLSearchParams();
    if (f.from) q.set('from', f.from);
    if (f.to) q.set('to', f.to);
    if (f.tenant) q.set('tenant', f.tenant);
    window.history.replaceState(null, '', q.toString() ? `${PLATFORM_USAGE_PATH}?${q.toString()}` : PLATFORM_USAGE_PATH);
  }, []);
  return initial === null ? null : <PlatformUsageRoute onSessionEnded={toEnded} initial={initial} onFilter={inAddress} />;
}

/**
 * @file     src/features/parameters/components/HistoryRoute/HistoryRoute.tsx
 * @module   Tenant parameters
 * @description
 *   Connects the Parameter History screen to its data.
 *   In plain words: reads and exports through the hook, hands the CSV to the browser and tells the page when the session has ended.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-PLT-05
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-PLT05-008
 * @subtask  ST-PLT05-008-FE-03
 * @contract C-PLT05-07
 */
import { useCallback, useEffect, useState } from 'react';

import { tenantsService } from '../../../tenants/services/tenants.service';
import { downloadAsFile } from '../../../usage/components/UsageRoute';
import { useParameterHistory } from '../../hooks/useParameterHistory';
import type { ParametersService } from '../../services/parameters.service';
import type { TenantLister } from '../../hooks/useDirectChange';
import { HistoryPage } from '../HistoryPage';

export interface HistoryRouteProps {
  platform: boolean;
  onSessionEnded: () => void;
  service?: Pick<ParametersService, 'history' | 'exportHistory'>;
  /** Hands the CSV to the browser; replaced in tests. */
  save?: (text: string, filename: string) => void;
  /** Where the platform picker reads the tenants; replaced in tests. */
  tenants?: TenantLister;
}

/**
 * @class HistoryRoute
 * @story US-PLT05-008
 * @subtask ST-PLT05-008-FE-03
 * @contract C-PLT05-07
 */
export function HistoryRoute({ platform, onSessionEnded, service, save = downloadAsFile, tenants = tenantsService }: HistoryRouteProps) {
  const [options, setOptions] = useState<{ id: string; label: string }[] | null>(null);
  useEffect(() => {
    if (!platform) return;
    let live = true;
    tenants
      .listTenants({ limit: 100 })
      .then((r) => {
        if (live && r.kind === 'ok' && r.page) setOptions(r.page.items.map((t) => ({ id: t.id, label: `${t.name} (${t.short_code})` })));
      })
      .catch(() => undefined);
    return () => {
      live = false;
    };
  }, [platform, tenants]);
  const keep = useCallback((text: string, filename: string) => save(text, filename), [save]);
  const h = useParameterHistory(keep, service);
  useEffect(() => {
    if (h.state.kind === 'session_ended') onSessionEnded();
  }, [h.state.kind, onSessionEnded]);
  return <HistoryPage platform={platform} tenantOptions={options} state={h.state} note={h.note} onApply={h.apply} onMore={() => void h.more()} onExport={() => void h.exportCsv()} onRetry={h.retry} />;
}

/**
 * @file     src/features/policy/components/MatchPolicyRoute/MatchPolicyRoute.tsx
 * @module   Match policy
 * @description
 *   MatchPolicyRoute: joins the hook to the page.
 *   In plain words: an ended session is handed to the console.
 * @author   Project team
 * @version  0.1.0
 * @lld      EPIC-TEN-06
 * @pseudo-source none
 * @lld-synced v0.1
 * @status   built
 * @story    US-TEN06-005
 * @subtask  ST-TEN06-005-FE-05
 * @contract C-TEN06-01
 */
import { useEffect } from 'react';

import { usePolicy } from '../../hooks/usePolicy';
import type { GroupLimitsService } from '../../services/groupLimits.service';
import type { PolicyService } from '../../services/policy.service';
import { GroupLimitsPanel } from '../GroupLimitsPanel';
import { MatchPolicyPage } from '../MatchPolicyPage';

export interface MatchPolicyRouteProps {
  onSessionEnded: () => void;
  service?: Pick<PolicyService, 'read' | 'request'>;
  groupLimits?: Pick<GroupLimitsService, 'read' | 'save' | 'reset'>;
}

/**
 * @class MatchPolicyRoute
 * @story US-TEN06-005
 * @subtask ST-TEN06-005-FE-05
 * @contract C-TEN06-01
 */
export function MatchPolicyRoute({ onSessionEnded, service, groupLimits }: MatchPolicyRouteProps) {
  const p = usePolicy(service);
  useEffect(() => {
    if (p.state.kind === 'session_ended') onSessionEnded();
  }, [p.state.kind, onSessionEnded]);
  return (
    <>
      <MatchPolicyPage state={p.state} draft={p.draft} errors={p.errors} changed={p.changed} valid={p.valid} note={p.note} reason={p.reason} onReason={p.setReason} onEdit={p.edit} onPreset={p.preset} onSave={() => void p.save()} onCancel={p.cancel} onRetry={p.retry} />
      {p.state.kind === 'ready' ? <GroupLimitsPanel onSessionEnded={onSessionEnded} service={groupLimits} /> : null}
    </>
  );
}
